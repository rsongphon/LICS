"""
Routine component for PsychoPy experiments.

Groups components into reusable routines with timing and flow control.
"""

from typing import Any, Dict

from app.psychopy.components.base import BaseComponent, ComponentParameter


class RoutineComponent(BaseComponent):
    """Routine component for grouping trial components."""

    COMPONENT_TYPE = "routine"
    CATEGORY = "control"

    PARAMETERS = [
        # Basic group - essential routine parameters
        ComponentParameter(
            name="routineName",
            type="str",
            default="routine",
            description="Name of this routine",
            group="basic",
        ),
        ComponentParameter(
            name="skipIf",
            type="str",
            default="",
            description="Condition to skip this routine (Python expression)",
            group="basic",
            required=False,
        ),
        ComponentParameter(
            name="forceEnded",
            type="bool",
            default=True,
            description="Can this routine be force-ended",
            group="basic",
        ),
        ComponentParameter(
            name="components",
            type="str",
            default="",
            description="Component IDs in this routine (comma-separated)",
            group="basic",
            required=False,
        ),
        # Timing group
        ComponentParameter(
            name="startTime",
            type="float",
            default=0.0,
            description="Time to start the routine (seconds)",
            group="timing",
        ),
        ComponentParameter(
            name="duration",
            type="float",
            default=-1.0,
            description="Maximum routine duration (-1 for unlimited)",
            group="timing",
        ),
        ComponentParameter(
            name="maxDuration",
            type="float",
            default=-1.0,
            description="Hard maximum duration (-1 for unlimited)",
            group="timing",
        ),
        # Advanced group
        ComponentParameter(
            name="backgroundImage",
            type="file",
            default="",
            description="Background image for this routine",
            group="advanced",
            required=False,
        ),
        ComponentParameter(
            name="backgroundColor",
            type="color",
            default="$[0, 0, 0]",
            description="Background color for this routine",
            group="advanced",
        ),
        ComponentParameter(
            name="saveData",
            type="bool",
            default=True,
            description="Save data from this routine",
            group="advanced",
        ),
    ]

    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """Generate PsychoPy code for routine component."""
        template = self.get_template()
        code = template.render(node=node_data, props=props)
        return code
