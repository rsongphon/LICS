"""
TextStim component for PsychoPy.

Implements the visual.TextStim primitive with full parameter exposure for text display.
"""

from typing import Any, Dict
from ..base import BaseComponent, ComponentParameter


class TextStimComponent(BaseComponent):
    """
    TextStim visual stimulus component.

    Wraps PsychoPy's visual.TextStim class for displaying text with extensive
    formatting and positioning options.
    """

    COMPONENT_TYPE = "textstim"
    CATEGORY = "visual"

    PARAMETERS = [
        # === BASIC PROPERTIES ===
        ComponentParameter(
            name="text",
            type="str",
            default="Hello World",
            description="The text to display",
            group="basic"
        ),
        ComponentParameter(
            name="font",
            type="str",
            default="Arial",
            description="Font face (e.g., Arial, Times, Courier)",
            group="basic"
        ),
        ComponentParameter(
            name="pos",
            type="tuple",
            default=(0.0, 0.0),
            description="Position (x, y) of the text",
            group="basic"
        ),
        ComponentParameter(
            name="height",
            type="float",
            default=0.1,
            description="Height of the text (size)",
            group="basic",
            validation={"min": 0}
        ),
        ComponentParameter(
            name="color",
            type="color",
            default="white",
            description="Text color (name, hex, or RGB tuple)",
            group="basic"
        ),

        # === APPEARANCE ===
        ComponentParameter(
            name="opacity",
            type="float",
            default=1.0,
            description="Transparency (0.0=transparent, 1.0=opaque)",
            group="appearance",
            validation={"min": 0.0, "max": 1.0}
        ),
        ComponentParameter(
            name="contrast",
            type="float",
            default=1.0,
            description="Contrast of the text stimulus",
            group="appearance",
            validation={"min": -1.0, "max": 1.0}
        ),
        ComponentParameter(
            name="ori",
            type="float",
            default=0.0,
            description="Orientation/rotation in degrees (clockwise)",
            group="appearance"
        ),
        ComponentParameter(
            name="colorSpace",
            type="select",
            default="rgb",
            description="Color space for color values",
            group="appearance",
            validation={"options": ["rgb", "rgb255", "hsv", "hex", "dkl", "lms"]}
        ),
        ComponentParameter(
            name="bold",
            type="bool",
            default=False,
            description="Bold text style",
            group="appearance"
        ),
        ComponentParameter(
            name="italic",
            type="bool",
            default=False,
            description="Italic text style",
            group="appearance"
        ),

        # === TIMING ===
        ComponentParameter(
            name="startTime",
            type="float",
            default=0.0,
            description="Time to start displaying (seconds from trial start)",
            group="timing",
            validation={"min": 0}
        ),
        ComponentParameter(
            name="duration",
            type="float",
            default=1.0,
            description="How long to display (seconds, -1 for indefinite)",
            group="timing",
            validation={"min": -1}
        ),

        # === ADVANCED ===
        ComponentParameter(
            name="units",
            type="select",
            default="norm",
            description="Coordinate system for position and size",
            group="advanced",
            validation={"options": ["norm", "pix", "height", "deg", "cm"]}
        ),
        ComponentParameter(
            name="wrapWidth",
            type="float",
            default=1.0,
            description="Width for text wrapping (in specified units)",
            group="advanced",
            validation={"min": 0},
            required=False
        ),
        ComponentParameter(
            name="alignText",
            type="select",
            default="center",
            description="Horizontal text alignment",
            group="advanced",
            validation={"options": ["left", "center", "right"]}
        ),
        ComponentParameter(
            name="anchor",
            type="select",
            default="center",
            description="Reference point for positioning",
            group="advanced",
            validation={"options": [
                "center", "top", "bottom", "left", "right",
                "top-left", "top-right", "bottom-left", "bottom-right",
                "center-left", "center-right", "top-center", "bottom-center"
            ]}
        ),
        ComponentParameter(
            name="flipHoriz",
            type="bool",
            default=False,
            description="Flip horizontally (mirror on Y axis)",
            group="advanced",
            required=False
        ),
        ComponentParameter(
            name="flipVert",
            type="bool",
            default=False,
            description="Flip vertically (mirror on X axis)",
            group="advanced",
            required=False
        ),
        ComponentParameter(
            name="languageStyle",
            type="select",
            default="LTR",
            description="Language direction",
            group="advanced",
            validation={"options": ["LTR", "RTL", "Arabic"]}
        ),
        ComponentParameter(
            name="draggable",
            type="bool",
            default=False,
            description="Allow drag-and-drop repositioning with mouse",
            group="advanced"
        ),
        ComponentParameter(
            name="depth",
            type="float",
            default=0.0,
            description="Z-order for layering (lower values = behind)",
            group="advanced"
        ),
    ]

    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """
        Generate Python code for the TextStim component.

        Args:
            node_data: React Flow node data (contains 'id' and 'label')
            props: Validated component properties

        Returns:
            Python code string that creates and configures a visual.TextStim object
        """
        template = self.get_template()  # Uses default: visual/textstim.py.j2
        code = template.render(node=node_data, props=props)
        return code
