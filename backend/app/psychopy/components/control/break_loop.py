"""
Break component for PsychoPy experiments.

Exits loops, routines, or entire experiment based on conditions.
"""

from typing import Any, Dict

from app.psychopy.components.base import BaseComponent, ComponentParameter


class BreakComponent(BaseComponent):
    """Break component for early exit from control structures."""

    COMPONENT_TYPE = "break"
    CATEGORY = "control"

    PARAMETERS = [
        # Basic group - essential break parameters
        ComponentParameter(
            name="condition",
            type="str",
            default="False",
            description="Python condition to trigger break",
            group="basic",
        ),
        ComponentParameter(
            name="breakType",
            type="select",
            default="loop",
            description="What to break from",
            group="basic",
            validation={"options": ["loop", "routine", "experiment"]},
        ),
        ComponentParameter(
            name="evaluateEveryFrame",
            type="bool",
            default=True,
            description="Re-evaluate condition every frame",
            group="basic",
        ),
        ComponentParameter(
            name="logBreak",
            type="bool",
            default=True,
            description="Log break event to data file",
            group="basic",
        ),
        # Timing group
        ComponentParameter(
            name="startTime",
            type="float",
            default=0.0,
            description="When to start checking condition (seconds)",
            group="timing",
        ),
        ComponentParameter(
            name="duration",
            type="float",
            default=-1.0,
            description="How long to check condition (-1 for always)",
            group="timing",
        ),
    ]

    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """Generate PsychoPy code for break component."""
        template = self.get_template()
        code = template.render(node=node_data, props=props)
        return code
