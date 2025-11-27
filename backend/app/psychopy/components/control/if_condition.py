"""
If component for PsychoPy experiments.

Conditional execution of components based on runtime conditions.
"""

from typing import Any, Dict

from app.psychopy.components.base import BaseComponent, ComponentParameter


class IfComponent(BaseComponent):
    """If component for conditional execution."""

    COMPONENT_TYPE = "if"
    CATEGORY = "control"

    PARAMETERS = [
        # Basic group - essential conditional parameters
        ComponentParameter(
            name="condition",
            type="str",
            default="True",
            description="Python condition to evaluate",
            group="basic",
        ),
        ComponentParameter(
            name="trueComponents",
            type="str",
            default="",
            description="Components to execute if condition is True (comma-separated IDs)",
            group="basic",
            required=False,
        ),
        ComponentParameter(
            name="falseComponents",
            type="str",
            default="",
            description="Components to execute if condition is False (comma-separated IDs)",
            group="basic",
            required=False,
        ),
        ComponentParameter(
            name="evaluateEveryFrame",
            type="bool",
            default=False,
            description="Re-evaluate condition every frame",
            group="basic",
        ),
        ComponentParameter(
            name="logCondition",
            type="bool",
            default=True,
            description="Log condition result to data file",
            group="basic",
        ),
        # Timing group
        ComponentParameter(
            name="startTime",
            type="float",
            default=0.0,
            description="When to evaluate condition (seconds)",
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
        """Generate PsychoPy code for if component."""
        template = self.get_template()
        code = template.render(node=node_data, props=props)
        return code
