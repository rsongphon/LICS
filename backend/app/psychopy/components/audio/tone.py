"""
Tone component for PsychoPy experiments.

Generates pure tones (sine, square, sawtooth) programmatically.
"""

from typing import Any, Dict

from app.psychopy.components.base import BaseComponent, ComponentParameter


class ToneComponent(BaseComponent):
    """Tone component for generating pure tones."""

    COMPONENT_TYPE = "tone"
    CATEGORY = "audio"

    PARAMETERS = [
        # Basic group - essential tone parameters
        ComponentParameter(
            name="frequency",
            type="float",
            default=440.0,
            description="Frequency in Hz (440 Hz = A4 note)",
            group="basic",
            validation={"min": 20.0, "max": 20000.0},
        ),
        ComponentParameter(
            name="volume",
            type="float",
            default=1.0,
            description="Volume (0.0 to 1.0, where 1.0 is 100%)",
            group="basic",
            validation={"min": 0.0, "max": 1.0},
        ),
        ComponentParameter(
            name="waveform",
            type="select",
            default="sine",
            description="Waveform type",
            group="basic",
            validation={"options": ["sine", "square", "sawtooth", "triangle"]},
        ),
        ComponentParameter(
            name="stopWithRoutine",
            type="bool",
            default=True,
            description="Stop playing when routine ends",
            group="basic",
        ),
        # Timing group
        ComponentParameter(
            name="startTime",
            type="float",
            default=0.0,
            description="Time to start playing (seconds)",
            group="timing",
        ),
        ComponentParameter(
            name="duration",
            type="float",
            default=0.5,
            description="Duration of the tone in seconds",
            group="timing",
            validation={"min": 0.001},
        ),
        # Advanced group
        ComponentParameter(
            name="sampleRate",
            type="int",
            default=44100,
            description="Sample rate in Hz (44100 is CD quality)",
            group="advanced",
            validation={"min": 8000, "max": 192000},
        ),
        ComponentParameter(
            name="blockSize",
            type="int",
            default=128,
            description="Audio block size (lower = lower latency, higher CPU)",
            group="advanced",
            validation={"min": 64, "max": 2048},
        ),
        ComponentParameter(
            name="hamming",
            type="bool",
            default=True,
            description="Apply Hamming window to reduce audio artifacts",
            group="advanced",
        ),
        ComponentParameter(
            name="stereo",
            type="bool",
            default=True,
            description="Play tone in stereo (True) or mono (False)",
            group="advanced",
        ),
        ComponentParameter(
            name="syncScreenRefresh",
            type="bool",
            default=False,
            description="Sync tone onset to screen refresh",
            group="advanced",
        ),
    ]

    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """Generate PsychoPy code for tone component."""
        template = self.get_template()
        code = template.render(node=node_data, props=props)
        return code
