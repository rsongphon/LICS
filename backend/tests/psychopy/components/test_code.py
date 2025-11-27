"""
Tests for CodeComponent.

Verifies that the Code component correctly validates properties and generates
valid PsychoPy code for custom code insertion.
"""

import pytest
from app.psychopy.components.control.code import CodeComponent


class TestCodeComponent:
    """Test suite for CodeComponent."""

    def setup_method(self):
        """Create a CodeComponent instance for each test."""
        self.component = CodeComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "code"
        assert self.component.CATEGORY == "control"
        assert len(self.component.PARAMETERS) == 7

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        assert validated["codeType"] == "Begin Routine"
        assert validated["code"] == "# Code here"
        assert validated["codeScope"] == "local"
        assert validated["disabled"] is False
        assert validated.get("translatedCode", "") == ""
        assert validated["beforeComponents"] is False
        assert validated["afterComponents"] is False

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "codeType": "Each Frame",
            "code": "reaction_times.append(t)",
            "codeScope": "global",
            "disabled": True,
            "translatedCode": "reactionTimes.push(t);",
            "beforeComponents": True,
            "afterComponents": False,
        }
        validated = self.component.validate_props(props)

        assert validated["codeType"] == "Each Frame"
        assert validated["code"] == "reaction_times.append(t)"
        assert validated["codeScope"] == "global"
        assert validated["disabled"] is True
        assert validated["translatedCode"] == "reactionTimes.push(t);"
        assert validated["beforeComponents"] is True
        assert validated["afterComponents"] is False

    def test_validate_props_code_type_validation(self):
        """Test that code type validates against allowed options."""
        valid_types = [
            "Begin Experiment",
            "Begin Routine",
            "Each Frame",
            "End Routine",
            "End Experiment",
        ]
        for code_type in valid_types:
            props = {"codeType": code_type}
            validated = self.component.validate_props(props)
            assert validated["codeType"] == code_type

        with pytest.raises(ValueError, match="must be one of"):
            self.component.validate_props({"codeType": "Invalid Type"})

    def test_validate_props_scope_validation(self):
        """Test that code scope validates against allowed options."""
        for scope in ["local", "global"]:
            props = {"codeScope": scope}
            validated = self.component.validate_props(props)
            assert validated["codeScope"] == scope

        with pytest.raises(ValueError, match="must be one of"):
            self.component.validate_props({"codeScope": "invalid"})

    def test_generate_code_begin_experiment(self):
        """Test code generation for Begin Experiment."""
        node_data = {"id": "code_1", "label": "init_vars"}
        props = {
            "codeType": "Begin Experiment",
            "code": "trial_count = 0\\naccuracy_list = []",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "# Begin Experiment Code" in code
        assert "trial_count = 0" in code
        assert "accuracy_list = []" in code

    def test_generate_code_begin_routine(self):
        """Test code generation for Begin Routine."""
        node_data = {"id": "code_2", "label": "routine_init"}
        props = {
            "codeType": "Begin Routine",
            "code": "current_trial = trial_num",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "# Begin Routine Code" in code
        assert "current_trial = trial_num" in code

    def test_generate_code_each_frame(self):
        """Test code generation for Each Frame."""
        node_data = {"id": "code_3", "label": "frame_update"}
        props = {
            "codeType": "Each Frame",
            "code": "if mouse.isPressedIn(target):\\n    feedback.color = 'green'",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "# Each Frame Code" in code
        assert "if frameN >= 0:" in code

    def test_generate_code_with_global_scope(self):
        """Test code generation with global scope."""
        node_data = {"id": "code_4", "label": "global_vars"}
        props = {
            "codeType": "Begin Experiment",
            "code": "experiment_started = True",
            "codeScope": "global",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "globals().update(locals())" in code

    def test_generate_code_disabled(self):
        """Test code generation when disabled."""
        node_data = {"id": "code_5", "label": "disabled_code"}
        props = {
            "code": "this_should_not_run()",
            "disabled": True,
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "# Code block 'disabled_code' is disabled" in code
        assert "pass" in code
        assert "this_should_not_run()" not in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "advanced" in groups

        basic_params = [p.name for p in groups["basic"]]
        assert "codeType" in basic_params
        assert "code" in basic_params
        assert "codeScope" in basic_params

        advanced_params = [p.name for p in groups["advanced"]]
        assert "translatedCode" in advanced_params
        assert "beforeComponents" in advanced_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "code"
        assert component_dict["category"] == "control"
        assert len(component_dict["parameters"]) == 7

        code_type_param = next(
            p for p in component_dict["parameters"] if p["name"] == "codeType"
        )
        assert code_type_param["type"] == "select"
        assert code_type_param["default"] == "Begin Routine"
