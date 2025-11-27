"""
Code component for PsychoPy experiments.

Allows insertion of custom Python code at specific points in the experiment.
"""

from typing import Any, Dict

from app.psychopy.components.base import BaseComponent, ComponentParameter


class CodeComponent(BaseComponent):
    """Code component for custom Python code execution."""

    COMPONENT_TYPE = "code"
    CATEGORY = "control"

    PARAMETERS = [
        # Basic group - essential code parameters
        ComponentParameter(
            name="codeType",
            type="select",
            default="Begin Routine",
            description="When to execute this code",
            group="basic",
            validation={
                "options": [
                    "Begin Experiment",
                    "Begin Routine",
                    "Each Frame",
                    "End Routine",
                    "End Experiment",
                ]
            },
        ),
        ComponentParameter(
            name="code",
            type="str",
            default="# Code here",
            description="Python code to execute",
            group="basic",
        ),
        ComponentParameter(
            name="codeScope",
            type="select",
            default="local",
            description="Variable scope for this code",
            group="basic",
            validation={"options": ["local", "global"]},
        ),
        ComponentParameter(
            name="disabled",
            type="bool",
            default=False,
            description="Disable this code block",
            group="basic",
        ),
        # Advanced group
        ComponentParameter(
            name="translatedCode",
            type="str",
            default="",
            description="PsychoJS translation (optional)",
            group="advanced",
            required=False,
        ),
        ComponentParameter(
            name="beforeComponents",
            type="bool",
            default=False,
            description="Run before other components in same timing slot",
            group="advanced",
        ),
        ComponentParameter(
            name="afterComponents",
            type="bool",
            default=False,
            description="Run after other components in same timing slot",
            group="advanced",
        ),
    ]

    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """Generate PsychoPy code for code component."""
        template = self.get_template()
        code = template.render(node=node_data, props=props)
        return code
