"""
Microphone component for PsychoPy experiments.

Records audio from microphone input.
"""

from typing import Any, Dict

from app.psychopy.components.base import BaseComponent, ComponentParameter


class MicrophoneComponent(BaseComponent):
    """Microphone component for recording audio."""

    COMPONENT_TYPE = "microphone"
    CATEGORY = "audio"

    PARAMETERS = [
        # Basic group - essential microphone parameters
        ComponentParameter(
            name="saveRecording",
            type="bool",
            default=True,
            description="Save the recording to a file",
            group="basic",
        ),
        ComponentParameter(
            name="outputFile",
            type="str",
            default="recording.wav",
            description="Filename for saved recording",
            group="basic",
        ),
        ComponentParameter(
            name="transcribe",
            type="bool",
            default=False,
            description="Transcribe speech to text (requires internet)",
            group="basic",
        ),
        ComponentParameter(
            name="stopWithRoutine",
            type="bool",
            default=True,
            description="Stop recording when routine ends",
            group="basic",
        ),
        # Timing group
        ComponentParameter(
            name="startTime",
            type="float",
            default=0.0,
            description="Time to start recording (seconds)",
            group="timing",
        ),
        ComponentParameter(
            name="duration",
            type="float",
            default=-1.0,
            description="Recording duration (-1 for unlimited)",
            group="timing",
        ),
        # Advanced group
        ComponentParameter(
            name="sampleRate",
            type="int",
            default=48000,
            description="Sample rate in Hz (48000 is recommended)",
            group="advanced",
            validation={"min": 8000, "max": 192000},
        ),
        ComponentParameter(
            name="channels",
            type="int",
            default=2,
            description="Number of channels (1=mono, 2=stereo)",
            group="advanced",
            validation={"min": 1, "max": 2},
        ),
        ComponentParameter(
            name="maxRecordingSize",
            type="int",
            default=24000,
            description="Maximum recording size in samples",
            group="advanced",
            validation={"min": 1000},
        ),
        ComponentParameter(
            name="deviceIndex",
            type="int",
            default=-1,
            description="Microphone device index (-1 for default)",
            group="advanced",
            validation={"min": -1},
        ),
        ComponentParameter(
            name="transcriptionLanguage",
            type="str",
            default="en-US",
            description="Language for speech transcription",
            group="advanced",
            required=False,
        ),
    ]

    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """Generate PsychoPy code for microphone component."""
        template = self.get_template()
        code = template.render(node=node_data, props=props)
        return code
