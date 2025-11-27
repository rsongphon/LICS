"""
Tests for PolygonComponent.

Verifies that the Polygon component correctly validates properties and generates
valid PsychoPy code.
"""

import pytest
from app.psychopy.components.visual.polygon import PolygonComponent


class TestPolygonComponent:
    """Test suite for PolygonComponent."""

    def setup_method(self):
        """Create a PolygonComponent instance for each test."""
        self.component = PolygonComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "polygon"
        assert self.component.CATEGORY == "visual"
        assert len(self.component.PARAMETERS) == 17

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        # Check that defaults are applied
        assert validated["edges"] == 5
        assert validated["radius"] == 0.2
        assert validated["pos"] == (0.0, 0.0)
        assert validated["fillColor"] == "white"
        assert validated["opacity"] == 1.0
        assert validated["closeShape"] is True

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "edges": 6,  # Hexagon
            "radius": 0.3,
            "pos": (0.1, -0.2),
            "fillColor": "blue",
            "opacity": 0.8,
            "ori": 30.0
        }
        validated = self.component.validate_props(props)

        assert validated["edges"] == 6
        assert validated["radius"] == 0.3
        assert validated["pos"] == (0.1, -0.2)
        assert validated["fillColor"] == "blue"
        assert validated["opacity"] == 0.8
        assert validated["ori"] == 30.0

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "edges": "8",  # String should convert to int
            "radius": "0.5",  # String should convert to float
            "opacity": "0.7",  # String should convert to float
            "draggable": "true"  # String should convert to bool
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["edges"], int)
        assert validated["edges"] == 8
        assert isinstance(validated["radius"], float)
        assert validated["radius"] == 0.5
        assert isinstance(validated["opacity"], float)
        assert validated["opacity"] == 0.7
        assert isinstance(validated["draggable"], bool)
        assert validated["draggable"] is True

    def test_validate_props_range_validation(self):
        """Test that range validation works."""
        # Opacity must be 0.0-1.0
        with pytest.raises(ValueError, match="must be <= 1.0"):
            self.component.validate_props({"opacity": 1.5})

        with pytest.raises(ValueError, match="must be >= 0.0"):
            self.component.validate_props({"opacity": -0.1})

        # lineWidth must be >= 0
        with pytest.raises(ValueError, match="must be >= 0"):
            self.component.validate_props({"lineWidth": -1})

        # edges must be >= 3
        with pytest.raises(ValueError, match="must be >= 3"):
            self.component.validate_props({"edges": 2})

    def test_validate_props_select_validation(self):
        """Test that select type validates against options."""
        # Valid option
        props = {"units": "deg"}
        validated = self.component.validate_props(props)
        assert validated["units"] == "deg"

        # Invalid option
        with pytest.raises(ValueError, match="must be one of"):
            self.component.validate_props({"units": "invalid"})

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {
            "id": "polygon_1",
            "label": "my_polygon"
        }
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        # Check for visual.Polygon creation
        assert "my_polygon = visual.Polygon(" in code
        assert "edges=5" in code
        assert "radius=0.2" in code
        assert "pos=(0.0, 0.0)" in code
        assert "fillColor='white'" in code
        assert "closeShape=True" in code

        # Check for timing variables
        assert "my_polygon_start_time = 0.0" in code
        assert "my_polygon_duration = 1.0" in code

    def test_generate_code_with_custom_values(self):
        """Test code generation with custom properties."""
        node_data = {
            "id": "polygon_2",
            "label": "hexagon"
        }
        props = {
            "edges": 6,
            "radius": 0.4,
            "pos": (0.5, -0.3),
            "fillColor": "#FF0000",
            "lineColor": "green",
            "opacity": 0.6,
            "ori": 45.0,
            "startTime": 2.0,
            "duration": 3.5,
            "closeShape": False
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for custom values in code
        assert "hexagon = visual.Polygon(" in code
        assert "edges=6" in code
        assert "radius=0.4" in code
        assert "pos=(0.5, -0.3)" in code
        assert "fillColor='#FF0000'" in code
        assert "lineColor='green'" in code
        assert "opacity=0.6" in code
        assert "ori=45.0" in code
        assert "closeShape=False" in code

        # Check timing variables
        assert "hexagon_start_time = 2.0" in code
        assert "hexagon_duration = 3.5" in code

    def test_generate_code_triangle(self):
        """Test code generation for triangle (3 edges)."""
        node_data = {"id": "polygon_3", "label": "triangle"}
        props = {"edges": 3, "fillColor": "yellow"}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "triangle = visual.Polygon(" in code
        assert "edges=3" in code
        assert "fillColor='yellow'" in code

    def test_generate_code_octagon(self):
        """Test code generation for octagon (8 edges)."""
        node_data = {"id": "polygon_4", "label": "octagon"}
        props = {"edges": 8, "radius": 0.5}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "octagon = visual.Polygon(" in code
        assert "edges=8" in code
        assert "radius=0.5" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "appearance" in groups
        assert "timing" in groups
        assert "advanced" in groups

        # Check basic group contains expected parameters
        basic_params = [p.name for p in groups["basic"]]
        assert "edges" in basic_params
        assert "radius" in basic_params
        assert "pos" in basic_params
        assert "fillColor" in basic_params

        # Check advanced group contains closeShape
        advanced_params = [p.name for p in groups["advanced"]]
        assert "closeShape" in advanced_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "polygon"
        assert component_dict["category"] == "visual"
        assert len(component_dict["parameters"]) == 17

        # Check that a parameter was serialized correctly
        edges_param = next(p for p in component_dict["parameters"] if p["name"] == "edges")
        assert edges_param["type"] == "int"
        assert edges_param["default"] == 5
        assert edges_param["group"] == "basic"
