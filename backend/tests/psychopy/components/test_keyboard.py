"""
Tests for KeyboardComponent.

Verifies that the Keyboard component correctly validates properties and generates
valid PsychoPy code for keyboard response collection.
"""

import pytest
from app.psychopy.components.input.keyboard import KeyboardComponent


class TestKeyboardComponent:
    """Test suite for KeyboardComponent."""

    def setup_method(self):
        """Create a KeyboardComponent instance for each test."""
        self.component = KeyboardComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "keyboard"
        assert self.component.CATEGORY == "input"
        assert len(self.component.PARAMETERS) == 12

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        # Check that defaults are applied
        assert validated["allowedKeys"] == "'space','left','right'"
        assert validated["storeResponse"] is True
        assert validated["forceEndRoutine"] is True
        assert validated["store"] == "last key"
        assert validated["syncScreenRefresh"] is True

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "allowedKeys": "'a','b','c'",
            "storeResponse": True,
            "forceEndRoutine": False,
            "correctAns": "'a'",
            "startTime": 0.5,
            "duration": 2.0,
            "store": "first key",
        }
        validated = self.component.validate_props(props)

        assert validated["allowedKeys"] == "'a','b','c'"
        assert validated["forceEndRoutine"] is False
        assert validated["correctAns"] == "'a'"
        assert validated["startTime"] == 0.5
        assert validated["duration"] == 2.0
        assert validated["store"] == "first key"

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "storeResponse": "true",  # String should convert to bool
            "forceEndRoutine": "false",  # String should convert to bool
            "startTime": "1.0",  # String should convert to float
            "duration": "3.0",  # String should convert to float
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["storeResponse"], bool)
        assert validated["storeResponse"] is True
        assert isinstance(validated["forceEndRoutine"], bool)
        assert validated["forceEndRoutine"] is False
        assert isinstance(validated["startTime"], float)
        assert validated["startTime"] == 1.0
        assert isinstance(validated["duration"], float)
        assert validated["duration"] == 3.0

    def test_validate_props_select_validation(self):
        """Test that select type validates against options."""
        # Valid option
        props = {"store": "all keys"}
        validated = self.component.validate_props(props)
        assert validated["store"] == "all keys"

        # Invalid option
        with pytest.raises(ValueError, match="must be one of"):
            self.component.validate_props({"store": "invalid"})

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {"id": "kb_1", "label": "resp"}
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        # Check for keyboard.Keyboard creation
        assert "resp = keyboard.Keyboard(" in code

        # Check for timing variables
        assert "resp_start_time = 0.0" in code
        assert "resp_duration = -1.0" in code
        assert "resp_started = False" in code
        assert "resp_finished = False" in code

        # Check for keyboard settings
        assert "resp_allowed_keys = ['space','left','right']" in code
        assert "resp_store_response = True" in code
        assert "resp_force_end = True" in code
        assert "resp_store_mode = 'last key'" in code

    def test_generate_code_with_custom_values(self):
        """Test code generation with custom properties."""
        node_data = {"id": "kb_2", "label": "key_resp"}
        props = {
            "allowedKeys": "'1','2','3','4','5'",
            "storeResponse": True,
            "forceEndRoutine": True,
            "correctAns": "'3'",
            "startTime": 0.5,
            "duration": 5.0,
            "store": "first key",
            "storeCorrect": True,
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for custom values in code
        assert "key_resp = keyboard.Keyboard(" in code
        assert "key_resp_allowed_keys = ['1','2','3','4','5']" in code
        assert "key_resp_correct_ans = '3'" in code
        assert "key_resp_start_time = 0.5" in code
        assert "key_resp_duration = 5.0" in code
        assert "key_resp_store_mode = 'first key'" in code

    def test_generate_code_with_correct_answer(self):
        """Test code generation with correct answer."""
        node_data = {"id": "kb_3", "label": "trial_resp"}
        props = {"allowedKeys": "'left','right'", "correctAns": "'left'"}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "trial_resp = keyboard.Keyboard(" in code
        assert "trial_resp_correct_ans = 'left'" in code

    def test_generate_code_with_discard_keys(self):
        """Test code generation with discard keys."""
        node_data = {"id": "kb_4", "label": "resp"}
        props = {"discard": "'escape','q'"}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "resp = keyboard.Keyboard(" in code
        assert "resp_discard_keys = ['escape','q']" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "timing" in groups
        assert "advanced" in groups

        # Check basic group contains expected parameters
        basic_params = [p.name for p in groups["basic"]]
        assert "allowedKeys" in basic_params
        assert "storeResponse" in basic_params
        assert "forceEndRoutine" in basic_params
        assert "correctAns" in basic_params

        # Check timing group
        timing_params = [p.name for p in groups["timing"]]
        assert "startTime" in timing_params
        assert "duration" in timing_params

        # Check advanced group
        advanced_params = [p.name for p in groups["advanced"]]
        assert "store" in advanced_params
        assert "storeCorrect" in advanced_params
        assert "syncScreenRefresh" in advanced_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "keyboard"
        assert component_dict["category"] == "input"
        assert len(component_dict["parameters"]) == 12

        # Check that a parameter was serialized correctly
        allowed_keys_param = next(
            p for p in component_dict["parameters"] if p["name"] == "allowedKeys"
        )
        assert allowed_keys_param["type"] == "str"
        assert allowed_keys_param["default"] == "'space','left','right'"
        assert allowed_keys_param["group"] == "basic"

    def test_allowed_keys_format(self):
        """Test different formats for allowed keys."""
        # Single key
        props = {"allowedKeys": "'space'"}
        validated = self.component.validate_props(props)
        assert validated["allowedKeys"] == "'space'"

        # Multiple keys
        props = {"allowedKeys": "'a','s','d','f'"}
        validated = self.component.validate_props(props)
        assert validated["allowedKeys"] == "'a','s','d','f'"

        # Number keys
        props = {"allowedKeys": "'1','2','3'"}
        validated = self.component.validate_props(props)
        assert validated["allowedKeys"] == "'1','2','3'"
