"""
Loop component for PsychoPy experiments.

Repeats trials with different conditions using various loop methods.
"""

from typing import Any, Dict

from app.psychopy.components.base import BaseComponent, ComponentParameter


class LoopComponent(BaseComponent):
    """Loop component for trial repetition and condition handling."""

    COMPONENT_TYPE = "loop"
    CATEGORY = "control"

    PARAMETERS = [
        # Basic group - essential loop parameters
        ComponentParameter(
            name="loopType",
            type="select",
            default="random",
            description="Method for selecting conditions",
            group="basic",
            validation={
                "options": [
                    "random",
                    "sequential",
                    "fullRandom",
                    "staircase",
                    "interleaved stairs",
                ]
            },
        ),
        ComponentParameter(
            name="nReps",
            type="int",
            default=1,
            description="Number of repetitions of the loop",
            group="basic",
            validation={"min": 1},
        ),
        ComponentParameter(
            name="conditions",
            type="file",
            default="",
            description="Path to conditions file (CSV/XLSX)",
            group="basic",
            required=False,
        ),
        ComponentParameter(
            name="selected",
            type="str",
            default="",
            description="Which conditions to use (e.g., '0:5' or '1,3,5')",
            group="basic",
            required=False,
        ),
        ComponentParameter(
            name="isTrials",
            type="bool",
            default=True,
            description="Is this a trials loop (vs. blocks)?",
            group="basic",
        ),
        # Timing group
        ComponentParameter(
            name="startTime",
            type="float",
            default=0.0,
            description="Time to start the loop (seconds)",
            group="timing",
        ),
        ComponentParameter(
            name="duration",
            type="float",
            default=-1.0,
            description="Duration of the loop (-1 for until complete)",
            group="timing",
        ),
        # Advanced group - staircase and randomization
        ComponentParameter(
            name="randomSeed",
            type="int",
            default=-1,
            description="Seed for randomization (-1 for random seed)",
            group="advanced",
            validation={"min": -1},
        ),
        ComponentParameter(
            name="endPoints",
            type="str",
            default="0, 1",
            description="Start and end values for staircase (comma-separated)",
            group="advanced",
            required=False,
        ),
        ComponentParameter(
            name="stepSizes",
            type="str",
            default="0.1",
            description="Step sizes for staircase (comma-separated)",
            group="advanced",
            required=False,
        ),
        ComponentParameter(
            name="stepType",
            type="select",
            default="linear",
            description="How steps are calculated in staircase",
            group="advanced",
            validation={"options": ["linear", "log", "db"]},
        ),
        ComponentParameter(
            name="loopName",
            type="str",
            default="trials",
            description="Name for this loop (used in data file)",
            group="advanced",
        ),
    ]

    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """Generate PsychoPy code for loop component."""
        template = self.get_template()
        code = template.render(node=node_data, props=props)
        return code
