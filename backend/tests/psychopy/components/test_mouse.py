"""
Tests for MouseComponent.

Verifies that the Mouse component correctly validates properties and generates
valid PsychoPy code for mouse response collection.
"""

import pytest
from app.psychopy.components.input.mouse import MouseComponent


class TestMouseComponent:
    """Test suite for MouseComponent."""

    def setup_method(self):
        """Create a MouseComponent instance for each test."""
        self.component = MouseComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "mouse"
        assert self.component.CATEGORY == "input"
        assert len(self.component.PARAMETERS) == 12

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        # Check that defaults are applied
        # clickableStimuli is optional, so not in dict when empty
        assert validated.get("clickableStimuli", "") == ""
        assert validated["saveMouseState"] is True
        assert validated["forceEndRoutine"] is True
        assert validated["newClicksOnly"] is True
        assert validated["store"] == "last click"
        assert validated["validButtons"] == "'left','middle','right'"

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "clickableStimuli": "stim1,stim2",
            "saveMouseState": True,
            "forceEndRoutine": False,
            "newClicksOnly": False,
            "startTime": 0.5,
            "duration": 3.0,
            "validButtons": "'left'",
            "store": "all clicks",
        }
        validated = self.component.validate_props(props)

        assert validated["clickableStimuli"] == "stim1,stim2"
        assert validated["forceEndRoutine"] is False
        assert validated["newClicksOnly"] is False
        assert validated["startTime"] == 0.5
        assert validated["duration"] == 3.0
        assert validated["validButtons"] == "'left'"
        assert validated["store"] == "all clicks"

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "saveMouseState": "true",  # String should convert to bool
            "forceEndRoutine": "false",  # String should convert to bool
            "startTime": "1.0",  # String should convert to float
            "duration": "5.0",  # String should convert to float
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["saveMouseState"], bool)
        assert validated["saveMouseState"] is True
        assert isinstance(validated["forceEndRoutine"], bool)
        assert validated["forceEndRoutine"] is False
        assert isinstance(validated["startTime"], float)
        assert validated["startTime"] == 1.0
        assert isinstance(validated["duration"], float)
        assert validated["duration"] == 5.0

    def test_validate_props_select_validation(self):
        """Test that select type validates against options."""
        # Valid option for store
        props = {"store": "first click"}
        validated = self.component.validate_props(props)
        assert validated["store"] == "first click"

        # Invalid option for store
        with pytest.raises(ValueError, match="must be one of"):
            self.component.validate_props({"store": "invalid"})

        # Valid option for timeRelativeTo
        props = {"timeRelativeTo": "experiment"}
        validated = self.component.validate_props(props)
        assert validated["timeRelativeTo"] == "experiment"

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {"id": "mouse_1", "label": "mouse_resp"}
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        # Check for event.Mouse creation
        assert "mouse_resp = event.Mouse(" in code

        # Check for timing variables
        assert "mouse_resp_start_time = 0.0" in code
        assert "mouse_resp_duration = -1.0" in code
        assert "mouse_resp_started = False" in code
        assert "mouse_resp_finished = False" in code

        # Check for mouse settings
        assert "mouse_resp_save_state = True" in code
        assert "mouse_resp_force_end = True" in code
        assert "mouse_resp_new_clicks_only = True" in code
        assert "mouse_resp_valid_buttons = ['left','middle','right']" in code

    def test_generate_code_with_custom_values(self):
        """Test code generation with custom properties."""
        node_data = {"id": "mouse_2", "label": "click_resp"}
        props = {
            "clickableStimuli": "image1,image2,target",
            "saveMouseState": True,
            "forceEndRoutine": True,
            "newClicksOnly": False,
            "startTime": 1.0,
            "duration": 5.0,
            "validButtons": "'left','right'",
            "store": "first click",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for custom values in code
        assert "click_resp = event.Mouse(" in code
        assert "click_resp_clickable = [image1,image2,target]" in code
        assert "click_resp_start_time = 1.0" in code
        assert "click_resp_duration = 5.0" in code
        assert "click_resp_valid_buttons = ['left','right']" in code
        assert "click_resp_store_mode = 'first click'" in code

    def test_generate_code_with_clickable_stimuli(self):
        """Test code generation with clickable stimuli."""
        node_data = {"id": "mouse_3", "label": "target_click"}
        props = {"clickableStimuli": "target1,target2"}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "target_click = event.Mouse(" in code
        assert "target_click_clickable = [target1,target2]" in code

    def test_generate_code_with_no_clickable_stimuli(self):
        """Test code generation without clickable stimuli."""
        node_data = {"id": "mouse_4", "label": "any_click"}
        props = {"clickableStimuli": ""}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "any_click = event.Mouse(" in code
        assert "any_click_clickable = []" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "timing" in groups
        assert "advanced" in groups

        # Check basic group contains expected parameters
        basic_params = [p.name for p in groups["basic"]]
        assert "clickableStimuli" in basic_params
        assert "saveMouseState" in basic_params
        assert "forceEndRoutine" in basic_params
        assert "newClicksOnly" in basic_params

        # Check timing group
        timing_params = [p.name for p in groups["timing"]]
        assert "startTime" in timing_params
        assert "duration" in timing_params

        # Check advanced group
        advanced_params = [p.name for p in groups["advanced"]]
        assert "validButtons" in advanced_params
        assert "store" in advanced_params
        assert "timeRelativeTo" in advanced_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "mouse"
        assert component_dict["category"] == "input"
        assert len(component_dict["parameters"]) == 12

        # Check that a parameter was serialized correctly
        clickable_param = next(
            p for p in component_dict["parameters"] if p["name"] == "clickableStimuli"
        )
        assert clickable_param["type"] == "str"
        assert clickable_param["default"] == ""
        assert clickable_param["group"] == "basic"

    def test_valid_buttons_format(self):
        """Test different formats for valid buttons."""
        # Single button
        props = {"validButtons": "'left'"}
        validated = self.component.validate_props(props)
        assert validated["validButtons"] == "'left'"

        # Two buttons
        props = {"validButtons": "'left','right'"}
        validated = self.component.validate_props(props)
        assert validated["validButtons"] == "'left','right'"

        # All buttons
        props = {"validButtons": "'left','middle','right'"}
        validated = self.component.validate_props(props)
        assert validated["validButtons"] == "'left','middle','right'"
