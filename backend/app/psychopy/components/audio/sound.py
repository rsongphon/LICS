"""
Sound component for PsychoPy experiments.

Handles audio playback from sound files (WAV, MP3, OGG, etc.).
"""

from typing import Any, Dict

from app.psychopy.components.base import BaseComponent, ComponentParameter


class SoundComponent(BaseComponent):
    """Sound component for playing audio files."""

    COMPONENT_TYPE = "sound"
    CATEGORY = "audio"

    PARAMETERS = [
        # Basic group - essential sound parameters
        ComponentParameter(
            name="sound",
            type="file",
            default="",
            description="Path to sound file (WAV, MP3, OGG, etc.)",
            group="basic",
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
            name="loops",
            type="int",
            default=0,
            description="Number of additional loops (0 = play once, -1 = loop forever)",
            group="basic",
            validation={"min": -1},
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
            default=-1.0,
            description="How long to play (-1 for sound duration)",
            group="timing",
        ),
        # Advanced group
        ComponentParameter(
            name="stereo",
            type="bool",
            default=True,
            description="Play sound in stereo (True) or mono (False)",
            group="advanced",
        ),
        ComponentParameter(
            name="preLoad",
            type="bool",
            default=True,
            description="Pre-load sound into memory for precise timing",
            group="advanced",
        ),
        ComponentParameter(
            name="hamming",
            type="bool",
            default=True,
            description="Apply Hamming window to reduce audio artifacts",
            group="advanced",
        ),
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
            name="syncScreenRefresh",
            type="bool",
            default=False,
            description="Sync sound onset to screen refresh",
            group="advanced",
        ),
    ]

    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """Generate PsychoPy code for sound component."""
        template = self.get_template()
        code = template.render(node=node_data, props=props)
        return code
