"""
Tests for SoundComponent.

Verifies that the Sound component correctly validates properties and generates
valid PsychoPy code for audio playback.
"""

import pytest
from app.psychopy.components.audio.sound import SoundComponent


class TestSoundComponent:
    """Test suite for SoundComponent."""

    def setup_method(self):
        """Create a SoundComponent instance for each test."""
        self.component = SoundComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "sound"
        assert self.component.CATEGORY == "audio"
        assert len(self.component.PARAMETERS) == 12

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        # Check that defaults are applied
        assert validated["sound"] == ""
        assert validated["volume"] == 1.0
        assert validated["loops"] == 0
        assert validated["stopWithRoutine"] is True
        assert validated["stereo"] is True
        assert validated["preLoad"] is True

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "sound": "sounds/beep.wav",
            "volume": 0.5,
            "loops": 3,
            "stopWithRoutine": False,
            "startTime": 1.0,
            "duration": 2.0,
            "stereo": False,
        }
        validated = self.component.validate_props(props)

        assert validated["sound"] == "sounds/beep.wav"
        assert validated["volume"] == 0.5
        assert validated["loops"] == 3
        assert validated["stopWithRoutine"] is False
        assert validated["startTime"] == 1.0
        assert validated["duration"] == 2.0
        assert validated["stereo"] is False

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "volume": "0.7",  # String should convert to float
            "loops": "5",  # String should convert to int
            "stereo": "false",  # String should convert to bool
            "startTime": "2.0",  # String should convert to float
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["volume"], float)
        assert validated["volume"] == 0.7
        assert isinstance(validated["loops"], int)
        assert validated["loops"] == 5
        assert isinstance(validated["stereo"], bool)
        assert validated["stereo"] is False

    def test_validate_props_range_validation(self):
        """Test that range validation works."""
        # Volume must be 0.0-1.0
        with pytest.raises(ValueError, match="must be <= 1.0"):
            self.component.validate_props({"volume": 1.5})

        with pytest.raises(ValueError, match="must be >= 0.0"):
            self.component.validate_props({"volume": -0.1})

        # Loops must be >= -1
        with pytest.raises(ValueError, match="must be >= -1"):
            self.component.validate_props({"loops": -2})

        # Sample rate validation
        with pytest.raises(ValueError, match="must be >= 8000"):
            self.component.validate_props({"sampleRate": 7999})

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {"id": "sound_1", "label": "beep"}
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        # Check for sound.Sound creation
        assert "beep = sound.Sound(" in code
        assert "volume=1.0" in code
        assert "loops=0" in code

        # Check for timing variables
        assert "beep_start_time = 0.0" in code
        assert "beep_duration = -1.0" in code
        assert "beep_started = False" in code
        assert "beep_finished = False" in code

    def test_generate_code_with_custom_values(self):
        """Test code generation with custom properties."""
        node_data = {"id": "sound_2", "label": "tone"}
        props = {
            "sound": "audio/tone.wav",
            "volume": 0.8,
            "loops": 2,
            "stopWithRoutine": True,
            "startTime": 0.5,
            "duration": 3.0,
            "stereo": True,
            "sampleRate": 48000,
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for custom values in code
        assert "tone = sound.Sound(" in code
        assert "'audio/tone.wav'" in code
        assert "volume=0.8" in code
        assert "loops=2" in code
        assert "sampleRate=48000" in code
        assert "tone_start_time = 0.5" in code
        assert "tone_duration = 3.0" in code

    def test_generate_code_with_infinite_loop(self):
        """Test code generation with infinite loop."""
        node_data = {"id": "sound_3", "label": "ambient"}
        props = {"sound": "ambient.mp3", "loops": -1}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "ambient = sound.Sound(" in code
        assert "loops=-1" in code

    def test_generate_code_with_preload(self):
        """Test code generation with pre-load enabled."""
        node_data = {"id": "sound_4", "label": "preloaded"}
        props = {"sound": "sound.wav", "preLoad": True, "volume": 0.9}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "preloaded = sound.Sound(" in code
        assert "preloaded.setVolume(0.9)" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "timing" in groups
        assert "advanced" in groups

        # Check basic group contains expected parameters
        basic_params = [p.name for p in groups["basic"]]
        assert "sound" in basic_params
        assert "volume" in basic_params
        assert "loops" in basic_params
        assert "stopWithRoutine" in basic_params

        # Check timing group
        timing_params = [p.name for p in groups["timing"]]
        assert "startTime" in timing_params
        assert "duration" in timing_params

        # Check advanced group
        advanced_params = [p.name for p in groups["advanced"]]
        assert "stereo" in advanced_params
        assert "preLoad" in advanced_params
        assert "sampleRate" in advanced_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "sound"
        assert component_dict["category"] == "audio"
        assert len(component_dict["parameters"]) == 12

        # Check that a parameter was serialized correctly
        sound_param = next(
            p for p in component_dict["parameters"] if p["name"] == "sound"
        )
        assert sound_param["type"] == "file"
        assert sound_param["default"] == ""
        assert sound_param["group"] == "basic"

    def test_audio_formats(self):
        """Test different audio file formats."""
        formats = ["sound.wav", "sound.mp3", "sound.ogg", "sound.flac"]

        for sound_file in formats:
            props = {"sound": sound_file}
            validated = self.component.validate_props(props)
            assert validated["sound"] == sound_file
