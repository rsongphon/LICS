"""
Tests for IfComponent.

Verifies that the If component correctly validates properties and generates
valid PsychoPy code for conditional execution.
"""

import pytest
from app.psychopy.components.control.if_condition import IfComponent


class TestIfComponent:
    """Test suite for IfComponent."""

    def setup_method(self):
        """Create an IfComponent instance for each test."""
        self.component = IfComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "if"
        assert self.component.CATEGORY == "control"
        assert len(self.component.PARAMETERS) == 7

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        assert validated["condition"] == "True"
        assert validated.get("trueComponents", "") == ""
        assert validated.get("falseComponents", "") == ""
        assert validated["evaluateEveryFrame"] is False
        assert validated["logCondition"] is True
        assert validated["startTime"] == 0.0
        assert validated["duration"] == -1.0

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "condition": "key_resp.corr == 1",
            "trueComponents": "feedback_correct,reward_sound",
            "falseComponents": "feedback_incorrect",
            "evaluateEveryFrame": True,
            "logCondition": False,
            "startTime": 1.0,
            "duration": 5.0,
        }
        validated = self.component.validate_props(props)

        assert validated["condition"] == "key_resp.corr == 1"
        assert validated["trueComponents"] == "feedback_correct,reward_sound"
        assert validated["falseComponents"] == "feedback_incorrect"
        assert validated["evaluateEveryFrame"] is True
        assert validated["logCondition"] is False
        assert validated["startTime"] == 1.0
        assert validated["duration"] == 5.0

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "evaluateEveryFrame": "true",
            "logCondition": "false",
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["evaluateEveryFrame"], bool)
        assert validated["evaluateEveryFrame"] is True
        assert isinstance(validated["logCondition"], bool)
        assert validated["logCondition"] is False

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {"id": "if_1", "label": "check_correct"}
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        assert "check_correct_condition = True" in code
        assert "check_correct_log = True" in code
        assert "check_correct_evaluate_every_frame = False" in code
        assert "check_correct_true_components = []" in code
        assert "check_correct_false_components = []" in code

    def test_generate_code_with_condition(self):
        """Test code generation with custom condition."""
        node_data = {"id": "if_2", "label": "accuracy_check"}
        props = {
            "condition": "accuracy > 0.8",
            "trueComponents": "bonus_points",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "accuracy_check_condition = accuracy > 0.8" in code
        assert "accuracy_check_true_components = 'bonus_points'.split(',')" in code

    def test_generate_code_with_branches(self):
        """Test code generation with both branches."""
        node_data = {"id": "if_3", "label": "response_check"}
        props = {
            "condition": "response == 'yes'",
            "trueComponents": "yes_feedback",
            "falseComponents": "no_feedback",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "response_check_condition = response == 'yes'" in code
        assert "response_check_true_components = 'yes_feedback'.split(',')" in code
        assert "response_check_false_components = 'no_feedback'.split(',')" in code
        assert "# True branch" in code
        assert "# False branch" in code

    def test_generate_code_with_evaluate_every_frame(self):
        """Test code generation with frame-by-frame evaluation."""
        node_data = {"id": "if_4", "label": "dynamic_check"}
        props = {
            "condition": "mouse.isPressedIn(target)",
            "evaluateEveryFrame": True,
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "dynamic_check_evaluate_every_frame = True" in code

    def test_generate_code_with_logging(self):
        """Test code generation with condition logging."""
        node_data = {"id": "if_5", "label": "logged_check"}
        props = {
            "condition": "trial_num > 10",
            "logCondition": True,
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "logged_check_log = True" in code
        assert "thisExp.addData('logged_check.condition', logged_check_condition)" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "timing" in groups

        basic_params = [p.name for p in groups["basic"]]
        assert "condition" in basic_params
        assert "trueComponents" in basic_params
        assert "falseComponents" in basic_params

        timing_params = [p.name for p in groups["timing"]]
        assert "startTime" in timing_params
        assert "duration" in timing_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "if"
        assert component_dict["category"] == "control"
        assert len(component_dict["parameters"]) == 7

        condition_param = next(
            p for p in component_dict["parameters"] if p["name"] == "condition"
        )
        assert condition_param["type"] == "str"
        assert condition_param["default"] == "True"
