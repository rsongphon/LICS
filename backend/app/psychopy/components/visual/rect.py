"""
Rectangle (Rect) component for PsychoPy.

Implements the visual.Rect primitive with full parameter exposure.
"""

from typing import Any, Dict
from ..base import BaseComponent, ComponentParameter


class RectComponent(BaseComponent):
    """
    Rectangle visual stimulus component.

    Wraps PsychoPy's visual.Rect class with full parameter exposure for the builder UI.
    Rectangles are one of the most versatile visual primitives used in behavioral experiments.
    """

    COMPONENT_TYPE = "rect"
    CATEGORY = "visual"

    PARAMETERS = [
        # === BASIC PROPERTIES ===
        ComponentParameter(
            name="width",
            type="float",
            default=0.5,
            description="Width of the rectangle in stimulus units",
            group="basic"
        ),
        ComponentParameter(
            name="height",
            type="float",
            default=0.5,
            description="Height of the rectangle in stimulus units",
            group="basic"
        ),
        ComponentParameter(
            name="pos",
            type="tuple",
            default=(0.0, 0.0),
            description="Position (x, y) of the rectangle center",
            group="basic"
        ),
        ComponentParameter(
            name="fillColor",
            type="color",
            default="white",
            description="Fill color (name, hex, or RGB tuple)",
            group="basic"
        ),

        # === APPEARANCE ===
        ComponentParameter(
            name="lineColor",
            type="color",
            default="white",
            description="Border/outline color",
            group="appearance"
        ),
        ComponentParameter(
            name="lineWidth",
            type="float",
            default=1.5,
            description="Border width in pixels",
            group="appearance",
            validation={"min": 0}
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
                "top-left", "top-right", "bottom-left", "bottom-right"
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
    ]

    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """
        Generate Python code for the Rect component.

        Args:
            node_data: React Flow node data (contains 'id' and 'label')
            props: Validated component properties

        Returns:
            Python code string that creates and configures a visual.Rect object
        """
        # Get the Jinja2 template
        template = self.get_template()  # Uses default: visual/rect.py.j2

        # Render the template with node data and props
        code = template.render(
            node=node_data,
            props=props
        )

        return code
