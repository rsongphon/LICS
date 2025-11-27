"""
Tests for BreakComponent.

Verifies that the Break component correctly validates properties and generates
valid PsychoPy code for early exit from loops and routines.
"""

import pytest
from app.psychopy.components.control.break_loop import BreakComponent


class TestBreakComponent:
    """Test suite for BreakComponent."""

    def setup_method(self):
        """Create a BreakComponent instance for each test."""
        self.component = BreakComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "break"
        assert self.component.CATEGORY == "control"
        assert len(self.component.PARAMETERS) == 6

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        assert validated["condition"] == "False"
        assert validated["breakType"] == "loop"
        assert validated["evaluateEveryFrame"] is True
        assert validated["logBreak"] is True
        assert validated["startTime"] == 0.0
        assert validated["duration"] == -1.0

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "condition": "accuracy < 0.5",
            "breakType": "experiment",
            "evaluateEveryFrame": False,
            "logBreak": False,
            "startTime": 5.0,
            "duration": 10.0,
        }
        validated = self.component.validate_props(props)

        assert validated["condition"] == "accuracy < 0.5"
        assert validated["breakType"] == "experiment"
        assert validated["evaluateEveryFrame"] is False
        assert validated["logBreak"] is False
        assert validated["startTime"] == 5.0
        assert validated["duration"] == 10.0

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "evaluateEveryFrame": "false",
            "logBreak": "true",
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["evaluateEveryFrame"], bool)
        assert validated["evaluateEveryFrame"] is False
        assert isinstance(validated["logBreak"], bool)
        assert validated["logBreak"] is True

    def test_validate_props_break_type_validation(self):
        """Test that break type validates against allowed options."""
        for break_type in ["loop", "routine", "experiment"]:
            props = {"breakType": break_type}
            validated = self.component.validate_props(props)
            assert validated["breakType"] == break_type

        with pytest.raises(ValueError, match="must be one of"):
            self.component.validate_props({"breakType": "invalid"})

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {"id": "break_1", "label": "early_exit"}
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        assert "early_exit_condition = False" in code
        assert "early_exit_log = True" in code
        assert "early_exit_evaluate_every_frame = True" in code
        assert "early_exit_checked = False" in code
        assert "early_exit_triggered = False" in code

    def test_generate_code_break_loop(self):
        """Test code generation for loop break."""
        node_data = {"id": "break_2", "label": "exit_loop"}
        props = {
            "condition": "error_count > 3",
            "breakType": "loop",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "exit_loop_condition = error_count > 3" in code
        assert "# Break current loop" in code
        assert "currentLoop.finished = True" in code
        assert "continueRoutine = False" in code

    def test_generate_code_break_routine(self):
        """Test code generation for routine break."""
        node_data = {"id": "break_3", "label": "exit_routine"}
        props = {
            "condition": "response_made",
            "breakType": "routine",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "exit_routine_condition = response_made" in code
        assert "# Break current routine" in code
        assert "continueRoutine = False" in code

    def test_generate_code_break_experiment(self):
        """Test code generation for experiment break."""
        node_data = {"id": "break_4", "label": "quit_experiment"}
        props = {
            "condition": "emergency_stop",
            "breakType": "experiment",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "quit_experiment_condition = emergency_stop" in code
        assert "# Break entire experiment" in code
        assert "core.quit()" in code

    def test_generate_code_with_logging(self):
        """Test code generation with logging enabled."""
        node_data = {"id": "break_5", "label": "logged_break"}
        props = {
            "condition": "max_time_exceeded",
            "logBreak": True,
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "logged_break_log = True" in code
        assert "thisExp.addData('logged_break.triggered', globalClock.getTime())" in code

    def test_generate_code_with_timing(self):
        """Test code generation with timing constraints."""
        node_data = {"id": "break_6", "label": "timed_break"}
        props = {
            "condition": "trial_failed",
            "startTime": 2.0,
            "duration": 5.0,
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "timed_break_start_time = 2.0" in code
        assert "timed_break_duration = 5.0" in code
        assert "if t >= timed_break_start_time:" in code
        assert "if timed_break_duration < 0 or t <= (timed_break_start_time + timed_break_duration):" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "timing" in groups

        basic_params = [p.name for p in groups["basic"]]
        assert "condition" in basic_params
        assert "breakType" in basic_params
        assert "evaluateEveryFrame" in basic_params

        timing_params = [p.name for p in groups["timing"]]
        assert "startTime" in timing_params
        assert "duration" in timing_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "break"
        assert component_dict["category"] == "control"
        assert len(component_dict["parameters"]) == 6

        break_type_param = next(
            p for p in component_dict["parameters"] if p["name"] == "breakType"
        )
        assert break_type_param["type"] == "select"
        assert break_type_param["default"] == "loop"
