"""
Tests for RectComponent.

Verifies that the Rect component correctly validates properties and generates
valid PsychoPy code.
"""

import pytest
from app.psychopy.components.visual.rect import RectComponent


class TestRectComponent:
    """Test suite for RectComponent."""

    def setup_method(self):
        """Create a RectComponent instance for each test."""
        self.component = RectComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "rect"
        assert self.component.CATEGORY == "visual"
        assert len(self.component.PARAMETERS) > 0

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        # Check that defaults are applied
        assert validated["width"] == 0.5
        assert validated["height"] == 0.5
        assert validated["pos"] == (0.0, 0.0)
        assert validated["fillColor"] == "white"
        assert validated["opacity"] == 1.0

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "width": 0.8,
            "height": 0.6,
            "pos": (0.2, -0.3),
            "fillColor": "red",
            "opacity": 0.75
        }
        validated = self.component.validate_props(props)

        assert validated["width"] == 0.8
        assert validated["height"] == 0.6
        assert validated["pos"] == (0.2, -0.3)
        assert validated["fillColor"] == "red"
        assert validated["opacity"] == 0.75

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "width": "0.5",  # String should convert to float
            "opacity": "0.8",  # String should convert to float
            "draggable": "true"  # String should convert to bool
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["width"], float)
        assert validated["width"] == 0.5
        assert isinstance(validated["opacity"], float)
        assert validated["opacity"] == 0.8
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

    def test_validate_props_select_validation(self):
        """Test that select type validates against options."""
        # Valid option
        props = {"units": "height"}
        validated = self.component.validate_props(props)
        assert validated["units"] == "height"

        # Invalid option
        with pytest.raises(ValueError, match="must be one of"):
            self.component.validate_props({"units": "invalid"})

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {
            "id": "rect_1",
            "label": "my_rect"
        }
        props = self.component.validate_props({})

        code = self.component.generate_code(node_data, props)

        # Check that generated code contains expected elements
        assert "my_rect = visual.Rect(" in code
        assert "win=win" in code
        assert "width=0.5" in code
        assert "height=0.5" in code
        assert "fillColor='white'" in code
        assert "opacity=1.0" in code

    def test_generate_code_with_custom_values(self):
        """Test code generation with custom properties."""
        node_data = {
            "id": "rect_2",
            "label": "custom_rect"
        }
        props = self.component.validate_props({
            "width": 0.8,
            "height": 0.6,
            "fillColor": "#FF0000",
            "lineColor": "blue",
            "opacity": 0.5,
            "ori": 45.0
        })

        code = self.component.generate_code(node_data, props)

        assert "custom_rect = visual.Rect(" in code
        assert "width=0.8" in code
        assert "height=0.6" in code
        assert "fillColor='#FF0000'" in code
        assert "lineColor='blue'" in code
        assert "opacity=0.5" in code
        assert "ori=45.0" in code

    def test_generate_code_with_rgb_tuple(self):
        """Test code generation with RGB tuple color."""
        node_data = {"id": "rect_3", "label": "rgb_rect"}
        props = self.component.validate_props({
            "fillColor": (1.0, 0.5, 0.0)
        })

        code = self.component.generate_code(node_data, props)

        # RGB tuple should be rendered as Python tuple
        assert "fillColor=(1.0, 0.5, 0.0)" in code

    def test_parameter_groups(self):
        """Test that parameters are organized into groups."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "appearance" in groups
        assert "timing" in groups
        assert "advanced" in groups

        # Check that basic group has expected parameters
        basic_params = [p.name for p in groups["basic"]]
        assert "width" in basic_params
        assert "height" in basic_params
        assert "pos" in basic_params
        assert "fillColor" in basic_params

    def test_to_dict(self):
        """Test conversion to dictionary format for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "rect"
        assert component_dict["category"] == "visual"
        assert "parameters" in component_dict
        assert "parameterGroups" in component_dict

        # Check that parameter groups are properly structured
        assert "basic" in component_dict["parameterGroups"]
        assert "appearance" in component_dict["parameterGroups"]

    def test_python_value_filter(self):
        """Test the python_val Jinja2 filter."""
        # String values
        assert self.component._python_value_filter("test") == "'test'"
        assert self.component._python_value_filter("test'quote") == "'test\\'quote'"

        # Boolean values
        assert self.component._python_value_filter(True) == "True"
        assert self.component._python_value_filter(False) == "False"

        # Numeric values
        assert self.component._python_value_filter(42) == "42"
        assert self.component._python_value_filter(3.14) == "3.14"

        # Tuple values
        assert self.component._python_value_filter((0, 0)) == "(0, 0)"
        assert self.component._python_value_filter((1.0, 0.5, 0.0)) == "(1.0, 0.5, 0.0)"

        # List values
        assert self.component._python_value_filter([1, 2, 3]) == "[1, 2, 3]"

        # None
        assert self.component._python_value_filter(None) == "None"
