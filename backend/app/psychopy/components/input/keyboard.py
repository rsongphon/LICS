"""
Keyboard response component for PsychoPy experiments.

Handles keyboard input from participants, tracks responses,
reaction times, and accuracy.
"""

from typing import Any, Dict

from app.psychopy.components.base import BaseComponent, ComponentParameter


class KeyboardComponent(BaseComponent):
    """Keyboard response component for collecting participant input."""

    COMPONENT_TYPE = "keyboard"
    CATEGORY = "input"

    PARAMETERS = [
        # Basic group - essential keyboard parameters
        ComponentParameter(
            name="allowedKeys",
            type="str",
            default="'space','left','right'",
            description="Comma-separated list of allowed keys (e.g., 'space','left','right')",
            group="basic",
        ),
        ComponentParameter(
            name="storeResponse",
            type="bool",
            default=True,
            description="Whether to store the key press response",
            group="basic",
        ),
        ComponentParameter(
            name="forceEndRoutine",
            type="bool",
            default=True,
            description="End the routine when a key is pressed",
            group="basic",
        ),
        ComponentParameter(
            name="correctAns",
            type="str",
            default="",
            description="The correct answer (optional, for accuracy tracking)",
            group="basic",
            required=False,
        ),
        # Timing group
        ComponentParameter(
            name="startTime",
            type="float",
            default=0.0,
            description="Time to start listening for key presses (seconds)",
            group="timing",
        ),
        ComponentParameter(
            name="duration",
            type="float",
            default=-1.0,
            description="How long to listen for responses (-1 for indefinite)",
            group="timing",
        ),
        # Advanced group
        ComponentParameter(
            name="store",
            type="select",
            default="last key",
            description="Which key press to store",
            group="advanced",
            validation={"options": ["first key", "last key", "all keys", "nothing"]},
        ),
        ComponentParameter(
            name="storeCorrect",
            type="bool",
            default=True,
            description="Store whether the response was correct",
            group="advanced",
        ),
        ComponentParameter(
            name="syncScreenRefresh",
            type="bool",
            default=True,
            description="Sync key presses to screen refresh for precise timing",
            group="advanced",
        ),
        ComponentParameter(
            name="discard",
            type="str",
            default="'escape'",
            description="Keys to discard/ignore (e.g., 'escape')",
            group="advanced",
            required=False,
        ),
        ComponentParameter(
            name="deviceLabel",
            type="str",
            default="",
            description="Label for keyboard device (optional)",
            group="advanced",
            required=False,
        ),
        ComponentParameter(
            name="waitRelease",
            type="bool",
            default=True,
            description="Wait for key release before recording next press",
            group="advanced",
        ),
    ]

    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """Generate PsychoPy code for keyboard response component."""
        template = self.get_template()
        code = template.render(node=node_data, props=props)
        return code
