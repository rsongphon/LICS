"""
ImageStim component for PsychoPy.

Implements the visual.ImageStim primitive with full parameter exposure for image display.
"""

from typing import Any, Dict
from ..base import BaseComponent, ComponentParameter


class ImageStimComponent(BaseComponent):
    """
    ImageStim visual stimulus component.

    Wraps PsychoPy's visual.ImageStim class for displaying images with extensive
    positioning, sizing, and transformation options.
    """

    COMPONENT_TYPE = "imagestim"
    CATEGORY = "visual"

    PARAMETERS = [
        # === BASIC PROPERTIES ===
        ComponentParameter(
            name="image",
            type="file",
            default="",
            description="Path to image file (PNG, JPG, BMP, etc.)",
            group="basic"
        ),
        ComponentParameter(
            name="pos",
            type="tuple",
            default=(0.0, 0.0),
            description="Position (x, y) of the image center",
            group="basic"
        ),
        ComponentParameter(
            name="size",
            type="tuple",
            default=(0.5, 0.5),
            description="Size (width, height) of the image",
            group="basic",
            required=False
        ),
        ComponentParameter(
            name="mask",
            type="str",
            default="",
            description="Mask to apply (e.g., 'circle', 'gauss', or path to mask image)",
            group="basic",
            required=False
        ),

        # === APPEARANCE ===
        ComponentParameter(
            name="color",
            type="color",
            default="white",
            description="Color to multiply with image (for tinting)",
            group="appearance"
        ),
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
            description="Contrast of the image stimulus",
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
            name="interpolate",
            type="bool",
            default=True,
            description="Enable texture interpolation (antialiasing)",
            group="advanced"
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
        Generate Python code for the ImageStim component.

        Args:
            node_data: React Flow node data (contains 'id' and 'label')
            props: Validated component properties

        Returns:
            Python code string that creates and configures a visual.ImageStim object
        """
        template = self.get_template()  # Uses default: visual/imagestim.py.j2
        code = template.render(node=node_data, props=props)
        return code
