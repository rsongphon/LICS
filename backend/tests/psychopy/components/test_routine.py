"""
Tests for RoutineComponent.

Verifies that the Routine component correctly validates properties and generates
valid PsychoPy code for routine grouping and flow control.
"""

import pytest
from app.psychopy.components.control.routine import RoutineComponent


class TestRoutineComponent:
    """Test suite for RoutineComponent."""

    def setup_method(self):
        """Create a RoutineComponent instance for each test."""
        self.component = RoutineComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "routine"
        assert self.component.CATEGORY == "control"
        assert len(self.component.PARAMETERS) == 10

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        # Check that defaults are applied
        assert validated["routineName"] == "routine"
        assert validated.get("skipIf", "") == ""
        assert validated["forceEnded"] is True
        assert validated.get("components", "") == ""
        assert validated["startTime"] == 0.0
        assert validated["duration"] == -1.0
        assert validated["maxDuration"] == -1.0
        assert validated.get("backgroundImage", "") == ""
        assert validated["backgroundColor"] == "$[0, 0, 0]"
        assert validated["saveData"] is True

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "routineName": "trial",
            "skipIf": "block_num < 3",
            "forceEnded": False,
            "components": "text_1,image_1,key_resp",
            "startTime": 1.0,
            "duration": 10.0,
            "maxDuration": 15.0,
            "backgroundImage": "background.png",
            "backgroundColor": "$[0.5, 0.5, 0.5]",
            "saveData": False,
        }
        validated = self.component.validate_props(props)

        assert validated["routineName"] == "trial"
        assert validated["skipIf"] == "block_num < 3"
        assert validated["forceEnded"] is False
        assert validated["components"] == "text_1,image_1,key_resp"
        assert validated["startTime"] == 1.0
        assert validated["duration"] == 10.0
        assert validated["maxDuration"] == 15.0
        assert validated["backgroundImage"] == "background.png"
        assert validated["backgroundColor"] == "$[0.5, 0.5, 0.5]"
        assert validated["saveData"] is False

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "forceEnded": "false",  # String should convert to bool
            "saveData": "true",  # String should convert to bool
            "startTime": "2.5",  # String should convert to float
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["forceEnded"], bool)
        assert validated["forceEnded"] is False
        assert isinstance(validated["saveData"], bool)
        assert validated["saveData"] is True
        assert isinstance(validated["startTime"], float)
        assert validated["startTime"] == 2.5

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {"id": "routine_1", "label": "trial"}
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        # Check for routine initialization
        assert "trial_clock = core.Clock()" in code
        assert "continueRoutine = True" in code
        assert "trial_started = False" in code
        assert "trial_finished = False" in code

        # Check for timing variables
        assert "trial_start_time = 0.0" in code
        assert "trial_duration = -1.0" in code
        assert "trial_max_duration = -1.0" in code

        # Check for routine loop
        assert "while continueRoutine:" in code
        assert "t = trial_clock.getTime()" in code
        assert "frameN = frameN + 1" in code

        # Check for data saving
        assert "trial_save_data = True" in code

    def test_generate_code_with_skip_condition(self):
        """Test code generation with skip condition."""
        node_data = {"id": "routine_2", "label": "optional_trial"}
        props = {
            "routineName": "optional",
            "skipIf": "accuracy < 0.7",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for skip condition
        assert "optional_trial_skip = accuracy < 0.7" in code
        assert "if optional_trial_skip:" in code
        assert "continueRoutine = False" in code

    def test_generate_code_with_background_image(self):
        """Test code generation with background image."""
        node_data = {"id": "routine_3", "label": "image_trial"}
        props = {
            "backgroundImage": "background.jpg",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for background image setup
        assert "image_trial_background = visual.ImageStim(" in code
        assert "image='background.jpg'" in code
        assert "image_trial_background.setAutoDraw(True)" in code
        assert "image_trial_background.setAutoDraw(False)" in code

    def test_generate_code_with_background_color(self):
        """Test code generation with background color."""
        node_data = {"id": "routine_4", "label": "colored_trial"}
        props = {
            "backgroundColor": "$[0.5, 0.5, 0.5]",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for background color
        assert "win.setColor($[0.5, 0.5, 0.5])" in code
        assert "win.setColor([0, 0, 0])" in code  # Reset

    def test_generate_code_with_max_duration(self):
        """Test code generation with maximum duration."""
        node_data = {"id": "routine_5", "label": "timed_trial"}
        props = {
            "maxDuration": 10.0,
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for timeout logic
        assert "timed_trial_max_duration = 10.0" in code
        assert "if timed_trial_max_duration > 0:" in code
        assert "if t >= timed_trial_max_duration:" in code
        assert "continueRoutine = False" in code
        assert "timed_trial_finished = True" in code

    def test_generate_code_with_components_list(self):
        """Test code generation with component list."""
        node_data = {"id": "routine_6", "label": "multi_comp"}
        props = {
            "components": "text_1,image_1,sound_1",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for component list handling
        assert "multi_comp_component_ids = 'text_1,image_1,sound_1'.split(',')" in code
        assert "multi_comp_components = []" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "timing" in groups
        assert "advanced" in groups

        # Check basic group contains expected parameters
        basic_params = [p.name for p in groups["basic"]]
        assert "routineName" in basic_params
        assert "skipIf" in basic_params
        assert "forceEnded" in basic_params

        # Check timing group
        timing_params = [p.name for p in groups["timing"]]
        assert "startTime" in timing_params
        assert "duration" in timing_params
        assert "maxDuration" in timing_params

        # Check advanced group
        advanced_params = [p.name for p in groups["advanced"]]
        assert "backgroundImage" in advanced_params
        assert "backgroundColor" in advanced_params
        assert "saveData" in advanced_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "routine"
        assert component_dict["category"] == "control"
        assert len(component_dict["parameters"]) == 10

        # Check that a parameter was serialized correctly
        routine_name_param = next(
            p for p in component_dict["parameters"] if p["name"] == "routineName"
        )
        assert routine_name_param["type"] == "str"
        assert routine_name_param["default"] == "routine"
        assert routine_name_param["group"] == "basic"
