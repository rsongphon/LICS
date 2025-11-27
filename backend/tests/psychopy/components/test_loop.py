"""
Tests for LoopComponent.

Verifies that the Loop component correctly validates properties and generates
valid PsychoPy code for trial repetition and condition handling.
"""

import pytest
from app.psychopy.components.control.loop import LoopComponent


class TestLoopComponent:
    """Test suite for LoopComponent."""

    def setup_method(self):
        """Create a LoopComponent instance for each test."""
        self.component = LoopComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "loop"
        assert self.component.CATEGORY == "control"
        assert len(self.component.PARAMETERS) == 12

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        # Check that defaults are applied
        assert validated["loopType"] == "random"
        assert validated["nReps"] == 1
        assert validated.get("conditions", "") == ""
        assert validated["isTrials"] is True
        assert validated["startTime"] == 0.0
        assert validated["duration"] == -1.0
        assert validated["randomSeed"] == -1
        assert validated["stepType"] == "linear"
        assert validated["loopName"] == "trials"

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "loopType": "sequential",
            "nReps": 5,
            "conditions": "conditions.csv",
            "selected": "0:10",
            "isTrials": False,
            "startTime": 1.0,
            "duration": 10.0,
            "randomSeed": 42,
            "loopName": "blocks",
        }
        validated = self.component.validate_props(props)

        assert validated["loopType"] == "sequential"
        assert validated["nReps"] == 5
        assert validated["conditions"] == "conditions.csv"
        assert validated["selected"] == "0:10"
        assert validated["isTrials"] is False
        assert validated["startTime"] == 1.0
        assert validated["duration"] == 10.0
        assert validated["randomSeed"] == 42
        assert validated["loopName"] == "blocks"

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "nReps": "3",  # String should convert to int
            "isTrials": "false",  # String should convert to bool
            "randomSeed": "123",  # String should convert to int
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["nReps"], int)
        assert validated["nReps"] == 3
        assert isinstance(validated["isTrials"], bool)
        assert validated["isTrials"] is False
        assert isinstance(validated["randomSeed"], int)
        assert validated["randomSeed"] == 123

    def test_validate_props_loop_type_validation(self):
        """Test that loop type validates against allowed options."""
        # Valid loop types
        for loop_type in ["random", "sequential", "fullRandom", "staircase", "interleaved stairs"]:
            props = {"loopType": loop_type}
            validated = self.component.validate_props(props)
            assert validated["loopType"] == loop_type

        # Invalid loop type
        with pytest.raises(ValueError, match="must be one of"):
            self.component.validate_props({"loopType": "invalid"})

    def test_validate_props_step_type_validation(self):
        """Test that step type validates against allowed options."""
        # Valid step types
        for step_type in ["linear", "log", "db"]:
            props = {"stepType": step_type}
            validated = self.component.validate_props(props)
            assert validated["stepType"] == step_type

        # Invalid step type
        with pytest.raises(ValueError, match="must be one of"):
            self.component.validate_props({"stepType": "invalid"})

    def test_validate_props_range_validation(self):
        """Test that range validation works."""
        # nReps must be >= 1
        with pytest.raises(ValueError, match="must be >= 1"):
            self.component.validate_props({"nReps": 0})

        # randomSeed must be >= -1
        with pytest.raises(ValueError, match="must be >= -1"):
            self.component.validate_props({"randomSeed": -2})

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {"id": "loop_1", "label": "trials"}
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        # Check for trial handler creation
        assert "trials = data.TrialHandler(" in code
        assert "nReps=1" in code
        assert "method='random'" in code
        assert "trialList=[None]" in code
        assert "seed=None" in code

        # Check for loop structure
        assert "for thisTrials in trials:" in code
        assert "currentLoop = trials" in code

    def test_generate_code_with_conditions_file(self):
        """Test code generation with conditions file."""
        node_data = {"id": "loop_2", "label": "experimental_trials"}
        props = {
            "loopType": "sequential",
            "nReps": 3,
            "conditions": "conditions.csv",
            "loopName": "experiment",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for conditions import
        assert "data.importConditions('conditions.csv')" in code
        assert "experimental_trials_conditions" in code

        # Check for trial handler with conditions
        assert "experimental_trials = data.TrialHandler(" in code
        assert "nReps=3" in code
        assert "method='sequential'" in code
        assert "trialList=experimental_trials_conditions" in code

    def test_generate_code_with_selected_conditions(self):
        """Test code generation with selected conditions."""
        node_data = {"id": "loop_3", "label": "subset_trials"}
        props = {
            "conditions": "conditions.csv",
            "selected": "0:5",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for condition selection logic
        assert "subset_trials_selected = '0:5'" in code
        assert "start, end = map(int, subset_trials_selected.split(':'))" in code
        assert "subset_trials_conditions = subset_trials_conditions[start:end]" in code

    def test_generate_code_with_staircase(self):
        """Test code generation with staircase method."""
        node_data = {"id": "loop_4", "label": "staircase_loop"}
        props = {
            "loopType": "staircase",
            "nReps": 20,
            "endPoints": "0, 1",
            "stepSizes": "0.1, 0.05",
            "stepType": "log",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for staircase handler creation
        assert "staircase_loop = data.StairHandler(" in code
        assert "stepType='log'" in code
        assert "nTrials=20" in code
        assert "staircase_loop_stepsizes" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "timing" in groups
        assert "advanced" in groups

        # Check basic group contains expected parameters
        basic_params = [p.name for p in groups["basic"]]
        assert "loopType" in basic_params
        assert "nReps" in basic_params
        assert "conditions" in basic_params

        # Check timing group
        timing_params = [p.name for p in groups["timing"]]
        assert "startTime" in timing_params
        assert "duration" in timing_params

        # Check advanced group
        advanced_params = [p.name for p in groups["advanced"]]
        assert "randomSeed" in advanced_params
        assert "endPoints" in advanced_params
        assert "stepType" in advanced_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "loop"
        assert component_dict["category"] == "control"
        assert len(component_dict["parameters"]) == 12

        # Check that a parameter was serialized correctly
        loop_type_param = next(
            p for p in component_dict["parameters"] if p["name"] == "loopType"
        )
        assert loop_type_param["type"] == "select"
        assert loop_type_param["default"] == "random"
        assert loop_type_param["group"] == "basic"
