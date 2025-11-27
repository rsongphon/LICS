"""
Tests for TextStimComponent.

Verifies that the TextStim component correctly validates properties and generates
valid PsychoPy code.
"""

import pytest
from app.psychopy.components.visual.textstim import TextStimComponent


class TestTextStimComponent:
    """Test suite for TextStimComponent."""

    def setup_method(self):
        """Create a TextStimComponent instance for each test."""
        self.component = TextStimComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "textstim"
        assert self.component.CATEGORY == "visual"
        assert len(self.component.PARAMETERS) == 22

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        # Check that defaults are applied
        assert validated["text"] == "Hello World"
        assert validated["font"] == "Arial"
        assert validated["pos"] == (0.0, 0.0)
        assert validated["height"] == 0.1
        assert validated["color"] == "white"
        assert validated["opacity"] == 1.0
        assert validated["bold"] is False
        assert validated["italic"] is False

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "text": "Custom Text",
            "font": "Times New Roman",
            "height": 0.15,
            "pos": (0.2, 0.3),
            "color": "blue",
            "opacity": 0.8,
            "bold": True,
            "italic": True
        }
        validated = self.component.validate_props(props)

        assert validated["text"] == "Custom Text"
        assert validated["font"] == "Times New Roman"
        assert validated["height"] == 0.15
        assert validated["pos"] == (0.2, 0.3)
        assert validated["color"] == "blue"
        assert validated["opacity"] == 0.8
        assert validated["bold"] is True
        assert validated["italic"] is True

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "height": "0.2",  # String should convert to float
            "opacity": "0.7",  # String should convert to float
            "bold": "true",  # String should convert to bool
            "italic": "false"  # String should convert to bool
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["height"], float)
        assert validated["height"] == 0.2
        assert isinstance(validated["opacity"], float)
        assert validated["opacity"] == 0.7
        assert isinstance(validated["bold"], bool)
        assert validated["bold"] is True
        assert isinstance(validated["italic"], bool)
        assert validated["italic"] is False

    def test_validate_props_range_validation(self):
        """Test that range validation works."""
        # Opacity must be 0.0-1.0
        with pytest.raises(ValueError, match="must be <= 1.0"):
            self.component.validate_props({"opacity": 1.5})

        with pytest.raises(ValueError, match="must be >= 0.0"):
            self.component.validate_props({"opacity": -0.1})

        # height must be >= 0
        with pytest.raises(ValueError, match="must be >= 0"):
            self.component.validate_props({"height": -0.1})

        # contrast must be -1.0 to 1.0
        with pytest.raises(ValueError, match="must be >= -1.0"):
            self.component.validate_props({"contrast": -1.5})

        with pytest.raises(ValueError, match="must be <= 1.0"):
            self.component.validate_props({"contrast": 1.5})

    def test_validate_props_select_validation(self):
        """Test that select type validates against options."""
        # Valid option
        props = {"alignText": "left"}
        validated = self.component.validate_props(props)
        assert validated["alignText"] == "left"

        # Invalid option
        with pytest.raises(ValueError, match="must be one of"):
            self.component.validate_props({"alignText": "invalid"})

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {
            "id": "text_1",
            "label": "my_text"
        }
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        # Check for visual.TextStim creation
        assert "my_text = visual.TextStim(" in code
        assert "text='Hello World'" in code
        assert "font='Arial'" in code
        assert "pos=(0.0, 0.0)" in code
        assert "height=0.1" in code
        assert "color='white'" in code

        # Check for timing variables
        assert "my_text_start_time = 0.0" in code
        assert "my_text_duration = 1.0" in code

    def test_generate_code_with_custom_values(self):
        """Test code generation with custom properties."""
        node_data = {
            "id": "text_2",
            "label": "custom_text"
        }
        props = {
            "text": "Test Message",
            "font": "Courier",
            "height": 0.2,
            "pos": (0.5, -0.3),
            "color": "#FF0000",
            "opacity": 0.6,
            "bold": True,
            "italic": True,
            "alignText": "left",
            "startTime": 2.0,
            "duration": 3.5
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for custom values in code
        assert "custom_text = visual.TextStim(" in code
        assert "text='Test Message'" in code
        assert "font='Courier'" in code
        assert "height=0.2" in code
        assert "pos=(0.5, -0.3)" in code
        assert "color='#FF0000'" in code
        assert "opacity=0.6" in code
        assert "bold=True" in code
        assert "italic=True" in code
        assert "alignText='left'" in code

        # Check timing variables
        assert "custom_text_start_time = 2.0" in code
        assert "custom_text_duration = 3.5" in code

    def test_generate_code_with_wrap_width(self):
        """Test code generation with text wrapping."""
        node_data = {"id": "text_3", "label": "wrapped_text"}
        props = {"text": "Long text that needs wrapping", "wrapWidth": 0.8}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "wrapped_text = visual.TextStim(" in code
        assert "wrapWidth=0.8" in code

    def test_generate_code_with_language_style(self):
        """Test code generation with different language styles."""
        node_data = {"id": "text_4", "label": "rtl_text"}
        props = {"text": "مرحبا", "languageStyle": "Arabic"}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "rtl_text = visual.TextStim(" in code
        assert "languageStyle='Arabic'" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "appearance" in groups
        assert "timing" in groups
        assert "advanced" in groups

        # Check basic group contains expected parameters
        basic_params = [p.name for p in groups["basic"]]
        assert "text" in basic_params
        assert "font" in basic_params
        assert "height" in basic_params
        assert "pos" in basic_params
        assert "color" in basic_params

        # Check appearance group contains text styling
        appearance_params = [p.name for p in groups["appearance"]]
        assert "bold" in appearance_params
        assert "italic" in appearance_params
        assert "opacity" in appearance_params

        # Check advanced group
        advanced_params = [p.name for p in groups["advanced"]]
        assert "alignText" in advanced_params
        assert "wrapWidth" in advanced_params
        assert "languageStyle" in advanced_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "textstim"
        assert component_dict["category"] == "visual"
        assert len(component_dict["parameters"]) == 22

        # Check that a parameter was serialized correctly
        text_param = next(p for p in component_dict["parameters"] if p["name"] == "text")
        assert text_param["type"] == "str"
        assert text_param["default"] == "Hello World"
        assert text_param["group"] == "basic"
