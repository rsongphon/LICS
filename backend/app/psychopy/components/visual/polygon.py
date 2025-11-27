"""
Polygon component for PsychoPy.

Implements the visual.Polygon primitive with full parameter exposure.
"""

from typing import Any, Dict
from ..base import BaseComponent, ComponentParameter


class PolygonComponent(BaseComponent):
    """
    Polygon visual stimulus component.

    Wraps PsychoPy's visual.Polygon class for creating regular polygons
    (triangle, pentagon, hexagon, etc.) or irregular shapes via vertex coordinates.
    """

    COMPONENT_TYPE = "polygon"
    CATEGORY = "visual"

    PARAMETERS = [
        # === BASIC PROPERTIES ===
        ComponentParameter(
            name="edges",
            type="int",
            default=5,
            description="Number of edges/vertices for regular polygon",
            group="basic",
            validation={"min": 3}
        ),
        ComponentParameter(
            name="radius",
            type="float",
            default=0.2,
            description="Radius of the polygon (size)",
            group="basic"
        ),
        ComponentParameter(
            name="pos",
            type="tuple",
            default=(0.0, 0.0),
            description="Position (x, y) of the polygon center",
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
            name="closeShape",
            type="bool",
            default=True,
            description="Whether to close the shape (connect last to first vertex)",
            group="advanced"
        ),
    ]

    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """
        Generate Python code for the Polygon component.

        Args:
            node_data: React Flow node data (contains 'id' and 'label')
            props: Validated component properties

        Returns:
            Python code string that creates and configures a visual.Polygon object
        """
        template = self.get_template()  # Uses default: visual/polygon.py.j2
        code = template.render(node=node_data, props=props)
        return code
