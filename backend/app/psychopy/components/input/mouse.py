"""
Mouse response component for PsychoPy experiments.

Handles mouse input from participants, tracks clicks, positions,
and reaction times.
"""

from typing import Any, Dict

from app.psychopy.components.base import BaseComponent, ComponentParameter


class MouseComponent(BaseComponent):
    """Mouse response component for collecting participant clicks and positions."""

    COMPONENT_TYPE = "mouse"
    CATEGORY = "input"

    PARAMETERS = [
        # Basic group - essential mouse parameters
        ComponentParameter(
            name="clickableStimuli",
            type="str",
            default="",
            description="Comma-separated list of component names that can be clicked",
            group="basic",
            required=False,
        ),
        ComponentParameter(
            name="saveMouseState",
            type="bool",
            default=True,
            description="Save the mouse state (position, clicks, times)",
            group="basic",
        ),
        ComponentParameter(
            name="forceEndRoutine",
            type="bool",
            default=True,
            description="End the routine when a click is detected",
            group="basic",
        ),
        ComponentParameter(
            name="newClicksOnly",
            type="bool",
            default=True,
            description="Only register new clicks (ignore clicks from before component started)",
            group="basic",
        ),
        # Timing group
        ComponentParameter(
            name="startTime",
            type="float",
            default=0.0,
            description="Time to start listening for mouse clicks (seconds)",
            group="timing",
        ),
        ComponentParameter(
            name="duration",
            type="float",
            default=-1.0,
            description="How long to listen for clicks (-1 for indefinite)",
            group="timing",
        ),
        # Advanced group
        ComponentParameter(
            name="validButtons",
            type="str",
            default="'left','middle','right'",
            description="Which mouse buttons are valid (comma-separated)",
            group="advanced",
        ),
        ComponentParameter(
            name="store",
            type="select",
            default="last click",
            description="Which click to store",
            group="advanced",
            validation={"options": ["first click", "last click", "all clicks", "nothing"]},
        ),
        ComponentParameter(
            name="timeRelativeTo",
            type="select",
            default="mouse onset",
            description="What to measure reaction time relative to",
            group="advanced",
            validation={"options": ["mouse onset", "experiment", "routine"]},
        ),
        ComponentParameter(
            name="clickWhenDown",
            type="bool",
            default=False,
            description="Register click on button press (True) or release (False)",
            group="advanced",
        ),
        ComponentParameter(
            name="savePosition",
            type="bool",
            default=True,
            description="Save mouse position at each click",
            group="advanced",
        ),
        ComponentParameter(
            name="saveClicks",
            type="bool",
            default=True,
            description="Save which button was clicked",
            group="advanced",
        ),
    ]

    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """Generate PsychoPy code for mouse response component."""
        template = self.get_template()
        code = template.render(node=node_data, props=props)
        return code
