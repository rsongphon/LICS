"""
Tests for ToneComponent.

Verifies that the Tone component correctly validates properties and generates
valid PsychoPy code for tone generation.
"""

import pytest
from app.psychopy.components.audio.tone import ToneComponent


class TestToneComponent:
    """Test suite for ToneComponent."""

    def setup_method(self):
        """Create a ToneComponent instance for each test."""
        self.component = ToneComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "tone"
        assert self.component.CATEGORY == "audio"
        assert len(self.component.PARAMETERS) == 11

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        # Check that defaults are applied
        assert validated["frequency"] == 440.0
        assert validated["volume"] == 1.0
        assert validated["waveform"] == "sine"
        assert validated["stopWithRoutine"] is True
        assert validated["duration"] == 0.5

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "frequency": 880.0,
            "volume": 0.6,
            "waveform": "square",
            "stopWithRoutine": False,
            "startTime": 1.0,
            "duration": 2.0,
        }
        validated = self.component.validate_props(props)

        assert validated["frequency"] == 880.0
        assert validated["volume"] == 0.6
        assert validated["waveform"] == "square"
        assert validated["stopWithRoutine"] is False
        assert validated["startTime"] == 1.0
        assert validated["duration"] == 2.0

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "frequency": "1000",  # String should convert to float
            "volume": "0.7",  # String should convert to float
            "duration": "1.5",  # String should convert to float
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["frequency"], float)
        assert validated["frequency"] == 1000.0
        assert isinstance(validated["volume"], float)
        assert validated["volume"] == 0.7
        assert isinstance(validated["duration"], float)
        assert validated["duration"] == 1.5

    def test_validate_props_range_validation(self):
        """Test that range validation works."""
        # Frequency must be 20-20000 Hz
        with pytest.raises(ValueError, match="must be >= 20.0"):
            self.component.validate_props({"frequency": 10.0})

        with pytest.raises(ValueError, match="must be <= 20000.0"):
            self.component.validate_props({"frequency": 25000.0})

        # Volume must be 0.0-1.0
        with pytest.raises(ValueError, match="must be <= 1.0"):
            self.component.validate_props({"volume": 1.5})

        # Duration must be > 0
        with pytest.raises(ValueError, match="must be >= 0.001"):
            self.component.validate_props({"duration": 0.0})

    def test_validate_props_select_validation(self):
        """Test that select type validates against options."""
        # Valid waveforms
        for waveform in ["sine", "square", "sawtooth", "triangle"]:
            props = {"waveform": waveform}
            validated = self.component.validate_props(props)
            assert validated["waveform"] == waveform

        # Invalid waveform
        with pytest.raises(ValueError, match="must be one of"):
            self.component.validate_props({"waveform": "invalid"})

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {"id": "tone_1", "label": "beep"}
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        # Check for sound.Sound creation
        assert "beep = sound.Sound(" in code
        assert "440.0" in code  # Default frequency
        assert "volume=1.0" in code

        # Check for timing variables
        assert "beep_start_time = 0.0" in code
        assert "beep_duration = 0.5" in code
        assert "beep_waveform = 'sine'" in code

    def test_generate_code_with_custom_values(self):
        """Test code generation with custom properties."""
        node_data = {"id": "tone_2", "label": "high_beep"}
        props = {
            "frequency": 2000.0,
            "volume": 0.7,
            "waveform": "square",
            "duration": 0.2,
            "startTime": 0.5,
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for custom values in code
        assert "high_beep = sound.Sound(" in code
        assert "2000.0" in code
        assert "volume=0.7" in code
        assert "high_beep_waveform = 'square'" in code
        assert "high_beep_start_time = 0.5" in code
        assert "high_beep_duration = 0.2" in code

    def test_generate_code_with_different_waveforms(self):
        """Test code generation with different waveform types."""
        node_data = {"id": "tone_3", "label": "wave"}

        for waveform in ["sine", "square", "sawtooth", "triangle"]:
            props = {"waveform": waveform}
            validated = self.component.validate_props(props)
            code = self.component.generate_code(node_data, validated)

            assert f"wave_waveform = '{waveform}'" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "timing" in groups
        assert "advanced" in groups

        # Check basic group contains expected parameters
        basic_params = [p.name for p in groups["basic"]]
        assert "frequency" in basic_params
        assert "volume" in basic_params
        assert "waveform" in basic_params

        # Check timing group
        timing_params = [p.name for p in groups["timing"]]
        assert "startTime" in timing_params
        assert "duration" in timing_params

        # Check advanced group
        advanced_params = [p.name for p in groups["advanced"]]
        assert "sampleRate" in advanced_params
        assert "hamming" in advanced_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "tone"
        assert component_dict["category"] == "audio"
        assert len(component_dict["parameters"]) == 11

        # Check that a parameter was serialized correctly
        freq_param = next(
            p for p in component_dict["parameters"] if p["name"] == "frequency"
        )
        assert freq_param["type"] == "float"
        assert freq_param["default"] == 440.0
        assert freq_param["group"] == "basic"

    def test_musical_notes(self):
        """Test frequencies for common musical notes."""
        notes = {
            "A4": 440.0,
            "C4": 261.63,
            "E4": 329.63,
            "A5": 880.0,
        }

        for note, frequency in notes.items():
            props = {"frequency": frequency}
            validated = self.component.validate_props(props)
            assert validated["frequency"] == frequency
