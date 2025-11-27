"""
Tests for MicrophoneComponent.

Verifies that the Microphone component correctly validates properties and generates
valid PsychoPy code for audio recording.
"""

import pytest
from app.psychopy.components.audio.microphone import MicrophoneComponent


class TestMicrophoneComponent:
    """Test suite for MicrophoneComponent."""

    def setup_method(self):
        """Create a MicrophoneComponent instance for each test."""
        self.component = MicrophoneComponent()

    def test_component_metadata(self):
        """Test that component metadata is correctly defined."""
        assert self.component.COMPONENT_TYPE == "microphone"
        assert self.component.CATEGORY == "audio"
        assert len(self.component.PARAMETERS) == 11

    def test_validate_props_with_defaults(self):
        """Test property validation with all defaults."""
        props = {}
        validated = self.component.validate_props(props)

        # Check that defaults are applied
        assert validated["saveRecording"] is True
        assert validated["outputFile"] == "recording.wav"
        assert validated["transcribe"] is False
        assert validated["stopWithRoutine"] is True
        assert validated["sampleRate"] == 48000
        assert validated["channels"] == 2

    def test_validate_props_with_custom_values(self):
        """Test property validation with custom values."""
        props = {
            "saveRecording": True,
            "outputFile": "speech.wav",
            "transcribe": True,
            "stopWithRoutine": False,
            "startTime": 1.0,
            "duration": 5.0,
            "sampleRate": 44100,
            "channels": 1,
        }
        validated = self.component.validate_props(props)

        assert validated["saveRecording"] is True
        assert validated["outputFile"] == "speech.wav"
        assert validated["transcribe"] is True
        assert validated["stopWithRoutine"] is False
        assert validated["startTime"] == 1.0
        assert validated["duration"] == 5.0
        assert validated["sampleRate"] == 44100
        assert validated["channels"] == 1

    def test_validate_props_type_conversion(self):
        """Test that values are converted to correct types."""
        props = {
            "saveRecording": "true",  # String should convert to bool
            "transcribe": "false",  # String should convert to bool
            "sampleRate": "48000",  # String should convert to int
            "channels": "1",  # String should convert to int
        }
        validated = self.component.validate_props(props)

        assert isinstance(validated["saveRecording"], bool)
        assert validated["saveRecording"] is True
        assert isinstance(validated["transcribe"], bool)
        assert validated["transcribe"] is False
        assert isinstance(validated["sampleRate"], int)
        assert validated["sampleRate"] == 48000
        assert isinstance(validated["channels"], int)
        assert validated["channels"] == 1

    def test_validate_props_range_validation(self):
        """Test that range validation works."""
        # Sample rate validation
        with pytest.raises(ValueError, match="must be >= 8000"):
            self.component.validate_props({"sampleRate": 7999})

        with pytest.raises(ValueError, match="must be <= 192000"):
            self.component.validate_props({"sampleRate": 200000})

        # Channels must be 1 or 2
        with pytest.raises(ValueError, match="must be >= 1"):
            self.component.validate_props({"channels": 0})

        with pytest.raises(ValueError, match="must be <= 2"):
            self.component.validate_props({"channels": 3})

        # maxRecordingSize must be >= 1000
        with pytest.raises(ValueError, match="must be >= 1000"):
            self.component.validate_props({"maxRecordingSize": 500})

    def test_generate_code_with_defaults(self):
        """Test code generation with default properties."""
        node_data = {"id": "mic_1", "label": "mic"}
        props = self.component.validate_props({})
        code = self.component.generate_code(node_data, props)

        # Check for microphone.AdvAudioCapture creation
        assert "mic = microphone.AdvAudioCapture(" in code

        # Check for timing variables
        assert "mic_start_time = 0.0" in code
        assert "mic_duration = -1.0" in code
        assert "mic_started = False" in code
        assert "mic_finished = False" in code

        # Check for microphone settings
        assert "mic_save_recording = True" in code
        assert "mic_output_file = 'recording.wav'" in code
        assert "mic_transcribe = False" in code

    def test_generate_code_with_custom_values(self):
        """Test code generation with custom properties."""
        node_data = {"id": "mic_2", "label": "voice_rec"}
        props = {
            "saveRecording": True,
            "outputFile": "participant_response.wav",
            "transcribe": True,
            "startTime": 2.0,
            "duration": 10.0,
            "sampleRate": 44100,
            "channels": 1,
            "transcriptionLanguage": "en-US",
        }
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        # Check for custom values in code
        assert "voice_rec = microphone.AdvAudioCapture(" in code
        assert "voice_rec_output_file = 'participant_response.wav'" in code
        assert "voice_rec_transcribe = True" in code
        assert "voice_rec_start_time = 2.0" in code
        assert "voice_rec_duration = 10.0" in code
        assert "voice_rec_sample_rate = 44100" in code
        assert "voice_rec_transcription_language = 'en-US'" in code

    def test_generate_code_with_mono(self):
        """Test code generation with mono recording."""
        node_data = {"id": "mic_3", "label": "mono_mic"}
        props = {"channels": 1}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "mono_mic = microphone.AdvAudioCapture(" in code
        assert "chnls=1" in code

    def test_generate_code_with_stereo(self):
        """Test code generation with stereo recording."""
        node_data = {"id": "mic_4", "label": "stereo_mic"}
        props = {"channels": 2}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "stereo_mic = microphone.AdvAudioCapture(" in code
        assert "chnls=2" in code

    def test_generate_code_with_device_index(self):
        """Test code generation with specific device index."""
        node_data = {"id": "mic_5", "label": "external_mic"}
        props = {"deviceIndex": 2}
        validated = self.component.validate_props(props)
        code = self.component.generate_code(node_data, validated)

        assert "external_mic = microphone.AdvAudioCapture(" in code
        assert "external_mic_device_index = 2" in code

    def test_parameter_groups(self):
        """Test that parameters are correctly grouped."""
        groups = self.component.get_parameter_groups()

        assert "basic" in groups
        assert "timing" in groups
        assert "advanced" in groups

        # Check basic group contains expected parameters
        basic_params = [p.name for p in groups["basic"]]
        assert "saveRecording" in basic_params
        assert "outputFile" in basic_params
        assert "transcribe" in basic_params

        # Check timing group
        timing_params = [p.name for p in groups["timing"]]
        assert "startTime" in timing_params
        assert "duration" in timing_params

        # Check advanced group
        advanced_params = [p.name for p in groups["advanced"]]
        assert "sampleRate" in advanced_params
        assert "channels" in advanced_params
        assert "deviceIndex" in advanced_params

    def test_to_dict_serialization(self):
        """Test serialization for frontend."""
        component_dict = self.component.to_dict()

        assert component_dict["type"] == "microphone"
        assert component_dict["category"] == "audio"
        assert len(component_dict["parameters"]) == 11

        # Check that a parameter was serialized correctly
        save_param = next(
            p for p in component_dict["parameters"] if p["name"] == "saveRecording"
        )
        assert save_param["type"] == "bool"
        assert save_param["default"] is True
        assert save_param["group"] == "basic"
