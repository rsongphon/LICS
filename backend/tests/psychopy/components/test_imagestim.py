"""
Tests for ImageStimComponent.

Verifies that the ImageStim component correctly validates properties and generates
valid PsychoPy code.
"""

import pytest
from app.psychopy.components.visual.imagestim import ImageStimComponent


class TestImageStimComponent:
    """Test suite for ImageStimComponent."""

    def setup_method(self):
        """Create an ImageStimComponent instance for each test."""
        self.component = ImageStimComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "imagestim"
        assert self.component.CATEGORY == "visual"
        assert len(self.component.PARAMETERS) == 18

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        # Check that defaults are applied
        assert validated["image"] == ""
        assert validated["pos"] == (0.0, 0.0)
        assert validated["color"] == "white"
        assert validated["opacity"] == 1.0
        assert validated["contrast"] == 1.0
        assert validated["interpolate"] is True

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "image": "stimuli/face.png",
            "pos": (0.2, 0.3),
            "size": (0.8, 0.6),
            "color": "white",
            "opacity": 0.8,
            "ori": 45.0
        }
        validated = self.component.validate_props(props)

        assert validated["image"] == "stimuli/face.png"
        assert validated["pos"] == (0.2, 0.3)
        assert validated["size"] == (0.8, 0.6)
        assert validated["color"] == "white"
        assert validated["opacity"] == 0.8
        assert validated["ori"] == 45.0

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "opacity": "0.7",  # String should convert to float
            "ori": "30",  # String should convert to float
            "interpolate": "true"  # String should convert to bool
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["opacity"], float)
        assert validated["opacity"] == 0.7
        assert isinstance(validated["ori"], float)
        assert validated["ori"] == 30.0
        assert isinstance(validated["interpolate"], bool)
        assert validated["interpolate"] is True

    def test_validate_props_range_validation(self):
        """Test that range validation works."""
        # Opacity must be 0.0-1.0
        with pytest.raises(ValueError, match="must be <= 1.0"):
            self.component.validate_props({"opacity": 1.5})

        with pytest.raises(ValueError, match="must be >= 0.0"):
            self.component.validate_props({"opacity": -0.1})

        # contrast must be -1.0 to 1.0
        with pytest.raises(ValueError, match="must be >= -1.0"):
            self.component.validate_props({"contrast": -1.5})

        with pytest.raises(ValueError, match="must be <= 1.0"):
            self.component.validate_props({"contrast": 1.5})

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
            "id": "image_1",
            "label": "my_image"
        }
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        # Check for visual.ImageStim creation
        assert "my_image = visual.ImageStim(" in code
        assert "image=''" in code
        assert "pos=(0.0, 0.0)" in code
        assert "color='white'" in code

        # Check for timing variables
        assert "my_image_start_time = 0.0" in code
        assert "my_image_duration = 1.0" in code

    def test_generate_code_with_custom_values(self):
        """Test code generation with custom properties."""
        node_data = {
            "id": "image_2",
            "label": "face_stim"
        }
        props = {
            "image": "images/face.jpg",
            "pos": (0.5, -0.3),
            "size": (0.8, 0.6),
            "color": "white",
            "opacity": 0.9,
            "ori": 30.0,
            "startTime": 1.5,
            "duration": 2.0
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for custom values in code
        assert "face_stim = visual.ImageStim(" in code
        assert "image='images/face.jpg'" in code
        assert "pos=(0.5, -0.3)" in code
        assert "size=(0.8, 0.6)" in code
        assert "opacity=0.9" in code
        assert "ori=30.0" in code

        # Check timing variables
        assert "face_stim_start_time = 1.5" in code
        assert "face_stim_duration = 2.0" in code

    def test_generate_code_with_mask(self):
        """Test code generation with mask."""
        node_data = {"id": "image_3", "label": "masked_image"}
        props = {"image": "stim.png", "mask": "circle"}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "masked_image = visual.ImageStim(" in code
        assert "mask='circle'" in code

    def test_generate_code_with_flip(self):
        """Test code generation with horizontal/vertical flip."""
        node_data = {"id": "image_4", "label": "flipped_image"}
        props = {"image": "stim.png", "flipHoriz": True, "flipVert": True}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "flipped_image = visual.ImageStim(" in code
        assert "flipHoriz=True" in code
        assert "flipVert=True" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "appearance" in groups
        assert "timing" in groups
        assert "advanced" in groups

        # Check basic group contains expected parameters
        basic_params = [p.name for p in groups["basic"]]
        assert "image" in basic_params
        assert "pos" in basic_params
        assert "size" in basic_params
        assert "mask" in basic_params

        # Check appearance group
        appearance_params = [p.name for p in groups["appearance"]]
        assert "color" in appearance_params
        assert "opacity" in appearance_params
        assert "contrast" in appearance_params
        assert "ori" in appearance_params

        # Check advanced group
        advanced_params = [p.name for p in groups["advanced"]]
        assert "flipHoriz" in advanced_params
        assert "flipVert" in advanced_params
        assert "interpolate" in advanced_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "imagestim"
        assert component_dict["category"] == "visual"
        assert len(component_dict["parameters"]) == 18

        # Check that a parameter was serialized correctly
        image_param = next(p for p in component_dict["parameters"] if p["name"] == "image")
        assert image_param["type"] == "file"
        assert image_param["default"] == ""
        assert image_param["group"] == "basic"
