"""
Tests for CircleComponent.

Verifies that the Circle component correctly validates properties and generates
valid PsychoPy code.
"""

import pytest
from app.psychopy.components.visual.circle import CircleComponent


class TestCircleComponent:
    """Test suite for CircleComponent."""

    def setup_method(self):
        """Create a CircleComponent instance for each test."""
        self.component = CircleComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "circle"
        assert self.component.CATEGORY == "visual"
        assert len(self.component.PARAMETERS) == 15

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        # Check that defaults are applied
        assert validated["radius"] == 0.2
        assert validated["pos"] == (0.0, 0.0)
        assert validated["fillColor"] == "white"
        assert validated["opacity"] == 1.0
        assert validated["edges"] == 100

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "radius": 0.3,
            "pos": (0.1, -0.2),
            "fillColor": "blue",
            "opacity": 0.8,
            "edges": 50
        }
        validated = self.component.validate_props(props)

        assert validated["radius"] == 0.3
        assert validated["pos"] == (0.1, -0.2)
        assert validated["fillColor"] == "blue"
        assert validated["opacity"] == 0.8
        assert validated["edges"] == 50

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "radius": "0.5",  # String should convert to float
            "opacity": "0.7",  # String should convert to float
            "edges": "80",  # String should convert to int
            "draggable": "true"  # String should convert to bool
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["radius"], float)
        assert validated["radius"] == 0.5
        assert isinstance(validated["opacity"], float)
        assert validated["opacity"] == 0.7
        assert isinstance(validated["edges"], int)
        assert validated["edges"] == 80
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
        props = {"units": "pix"}
        validated = self.component.validate_props(props)
        assert validated["units"] == "pix"

        # Invalid option
        with pytest.raises(ValueError, match="must be one of"):
            self.component.validate_props({"units": "invalid"})

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {
            "id": "circle_1",
            "label": "my_circle"
        }
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        # Check for visual.Circle creation
        assert "my_circle = visual.Circle(" in code
        assert "radius=0.2" in code
        assert "pos=(0.0, 0.0)" in code
        assert "fillColor='white'" in code
        assert "edges=100" in code

        # Check for timing variables
        assert "my_circle_start_time = 0.0" in code
        assert "my_circle_duration = 1.0" in code

    def test_generate_code_with_custom_values(self):
        """Test code generation with custom properties."""
        node_data = {
            "id": "circle_2",
            "label": "custom_circle"
        }
        props = {
            "radius": 0.4,
            "pos": (0.5, -0.3),
            "fillColor": "#FF0000",
            "lineColor": "green",
            "opacity": 0.6,
            "startTime": 2.0,
            "duration": 3.5,
            "edges": 60
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for custom values in code
        assert "custom_circle = visual.Circle(" in code
        assert "radius=0.4" in code
        assert "pos=(0.5, -0.3)" in code
        assert "fillColor='#FF0000'" in code
        assert "lineColor='green'" in code
        assert "opacity=0.6" in code
        assert "edges=60" in code

        # Check timing variables
        assert "custom_circle_start_time = 2.0" in code
        assert "custom_circle_duration = 3.5" in code

    def test_generate_code_with_rgb_tuple(self):
        """Test code generation with RGB tuple color."""
        node_data = {"id": "circle_3", "label": "rgb_circle"}
        props = {"fillColor": (1.0, 0.5, 0.0)}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "fillColor=(1.0, 0.5, 0.0)" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "appearance" in groups
        assert "timing" in groups
        assert "advanced" in groups

        # Check basic group contains expected parameters
        basic_params = [p.name for p in groups["basic"]]
        assert "radius" in basic_params
        assert "pos" in basic_params
        assert "fillColor" in basic_params

        # Check advanced group contains edges
        advanced_params = [p.name for p in groups["advanced"]]
        assert "edges" in advanced_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "circle"
        assert component_dict["category"] == "visual"
        assert len(component_dict["parameters"]) == 15

        # Check that a parameter was serialized correctly
        radius_param = next(p for p in component_dict["parameters"] if p["name"] == "radius")
        assert radius_param["type"] == "float"
        assert radius_param["default"] == 0.2
        assert radius_param["group"] == "basic"

    def test_python_value_filter(self):
        """Test the Jinja2 python_val filter."""
        # Test string values
        assert self.component._python_value_filter("test") == "'test'"
        assert self.component._python_value_filter("#FF0000") == "'#FF0000'"

        # Test numeric values
        assert self.component._python_value_filter(42) == "42"
        assert self.component._python_value_filter(3.14) == "3.14"

        # Test boolean values
        assert self.component._python_value_filter(True) == "True"
        assert self.component._python_value_filter(False) == "False"

        # Test tuple values
        assert self.component._python_value_filter((1, 2, 3)) == "(1, 2, 3)"
        assert self.component._python_value_filter((0.5, -0.3)) == "(0.5, -0.3)"
