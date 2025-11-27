"""
Base classes for PsychoPy components.

Provides the abstract base class and parameter metadata system that all
PsychoPy components inherit from.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field
from jinja2 import Environment, FileSystemLoader, Template
from pathlib import Path


class ComponentParameter(BaseModel):
    """
    Metadata for a single component parameter.

    Defines the structure, type, default value, and validation rules
    for a parameter that can be configured in the PsychoPy builder UI.
    """

    name: str = Field(..., description="Parameter name (used in code generation)")
    type: str = Field(..., description="Parameter type: 'float', 'int', 'str', 'color', 'bool', 'tuple', 'list', 'select', 'file'")
    default: Any = Field(..., description="Default value for this parameter")
    description: str = Field("", description="Human-readable description for UI")
    group: str = Field("basic", description="Parameter group: 'basic', 'appearance', 'timing', 'advanced'")
    validation: Dict[str, Any] = Field(default_factory=dict, description="Validation rules (e.g., {'min': 0, 'max': 1, 'options': [...]})")
    required: bool = Field(True, description="Whether this parameter is required")

    class Config:
        # Allow arbitrary types for 'default' field (can be tuple, list, etc.)
        arbitrary_types_allowed = True


class BaseComponent(ABC):
    """
    Abstract base class for all PsychoPy components.

    Each component type (Rect, Circle, TextStim, etc.) inherits from this class
    and implements the required methods for validation and code generation.
    """

    # Component metadata (must be overridden in subclasses)
    COMPONENT_TYPE: str = ""  # e.g., 'rect', 'circle', 'text'
    CATEGORY: str = ""  # e.g., 'visual', 'response', 'control', 'audio', 'hardware'
    PARAMETERS: List[ComponentParameter] = []

    def __init__(self):
        """Initialize the component with Jinja2 template environment."""
        if not self.COMPONENT_TYPE:
            raise ValueError(f"{self.__class__.__name__} must define COMPONENT_TYPE")
        if not self.CATEGORY:
            raise ValueError(f"{self.__class__.__name__} must define CATEGORY")

        # Setup Jinja2 environment for template rendering
        template_dir = Path(__file__).parent.parent / "templates"
        self.jinja_env = Environment(
            loader=FileSystemLoader(str(template_dir)),
            trim_blocks=True,
            lstrip_blocks=True
        )

        # Register custom Jinja2 filters
        self.jinja_env.filters['python_val'] = self._python_value_filter

    def validate_props(self, props: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate and normalize component properties.

        Args:
            props: Raw properties from frontend

        Returns:
            Validated and normalized properties with defaults applied

        Raises:
            ValueError: If validation fails
        """
        validated = {}

        for param in self.PARAMETERS:
            value = props.get(param.name)

            # Apply default if not provided
            if value is None:
                if param.required:
                    # Use default value
                    validated[param.name] = param.default
                else:
                    # Optional parameter not provided
                    continue
            else:
                validated[param.name] = value

            # Type validation
            validated_value = self._validate_type(param, validated[param.name])

            # Custom validation rules
            validated_value = self._validate_rules(param, validated_value)

            validated[param.name] = validated_value

        return validated

    def _validate_type(self, param: ComponentParameter, value: Any) -> Any:
        """Validate parameter type."""
        if param.type == 'float':
            try:
                return float(value)
            except (TypeError, ValueError):
                raise ValueError(f"Parameter '{param.name}' must be a float, got {type(value)}")

        elif param.type == 'int':
            try:
                return int(value)
            except (TypeError, ValueError):
                raise ValueError(f"Parameter '{param.name}' must be an integer, got {type(value)}")

        elif param.type == 'str':
            return str(value)

        elif param.type == 'bool':
            if isinstance(value, bool):
                return value
            # Convert string representations
            if isinstance(value, str):
                return value.lower() in ('true', '1', 'yes')
            return bool(value)

        elif param.type in ('tuple', 'list'):
            if not isinstance(value, (tuple, list)):
                raise ValueError(f"Parameter '{param.name}' must be a {param.type}, got {type(value)}")
            return value

        elif param.type == 'color':
            # Color can be string (hex, name) or RGB tuple
            if isinstance(value, str) or isinstance(value, (tuple, list)):
                return value
            raise ValueError(f"Parameter '{param.name}' must be a color (string or RGB tuple)")

        elif param.type == 'select':
            # Must be one of the allowed options
            options = param.validation.get('options', [])
            if value not in options:
                raise ValueError(f"Parameter '{param.name}' must be one of {options}, got {value}")
            return value

        elif param.type == 'file':
            # File path string
            return str(value)

        else:
            # Unknown type, pass through
            return value

    def _validate_rules(self, param: ComponentParameter, value: Any) -> Any:
        """Apply validation rules (min, max, etc.)."""
        validation = param.validation

        # Numeric range validation
        if 'min' in validation:
            if isinstance(value, (int, float)) and value < validation['min']:
                raise ValueError(f"Parameter '{param.name}' must be >= {validation['min']}, got {value}")

        if 'max' in validation:
            if isinstance(value, (int, float)) and value > validation['max']:
                raise ValueError(f"Parameter '{param.name}' must be <= {validation['max']}, got {value}")

        # String length validation
        if 'minLength' in validation:
            if isinstance(value, str) and len(value) < validation['minLength']:
                raise ValueError(f"Parameter '{param.name}' must be at least {validation['minLength']} characters")

        if 'maxLength' in validation:
            if isinstance(value, str) and len(value) > validation['maxLength']:
                raise ValueError(f"Parameter '{param.name}' must be at most {validation['maxLength']} characters")

        return value

    @abstractmethod
    def generate_code(self, node_data: Dict[str, Any], props: Dict[str, Any]) -> str:
        """
        Generate Python code for this component.

        Args:
            node_data: React Flow node data (id, label, position, etc.)
            props: Validated component properties

        Returns:
            Generated Python code string
        """
        pass

    def _python_value_filter(self, value: Any) -> str:
        """
        Jinja2 filter to convert Python values to code strings.

        Examples:
            'red' -> "'red'"
            (0, 0) -> "(0, 0)"
            [1, 2, 3] -> "[1, 2, 3]"
            True -> "True"
        """
        if isinstance(value, str):
            # Escape quotes and wrap in quotes
            escaped = value.replace("'", "\\'")
            return f"'{escaped}'"
        elif isinstance(value, bool):
            return "True" if value else "False"
        elif isinstance(value, (int, float)):
            return str(value)
        elif isinstance(value, (tuple, list)):
            # Recursively convert elements
            elements = [self._python_value_filter(v) for v in value]
            if isinstance(value, tuple):
                return f"({', '.join(elements)})"
            else:
                return f"[{', '.join(elements)}]"
        elif value is None:
            return "None"
        else:
            return str(value)

    def get_template(self, template_name: Optional[str] = None) -> Template:
        """
        Load Jinja2 template for this component.

        Args:
            template_name: Optional template filename. If not provided,
                          uses {CATEGORY}/{COMPONENT_TYPE}.py.j2

        Returns:
            Jinja2 Template object
        """
        if template_name is None:
            template_name = f"{self.CATEGORY}/{self.COMPONENT_TYPE}.py.j2"

        return self.jinja_env.get_template(template_name)

    @classmethod
    def get_parameter_groups(cls) -> Dict[str, List[ComponentParameter]]:
        """
        Group parameters by their 'group' field.

        Returns:
            Dictionary mapping group names to lists of parameters
        """
        groups: Dict[str, List[ComponentParameter]] = {}
        for param in cls.PARAMETERS:
            if param.group not in groups:
                groups[param.group] = []
            groups[param.group].append(param)
        return groups

    @classmethod
    def to_dict(cls) -> Dict[str, Any]:
        """
        Convert component metadata to dictionary format for frontend.

        Returns:
            Dictionary with component type, category, and parameters
        """
        return {
            "type": cls.COMPONENT_TYPE,
            "category": cls.CATEGORY,
            "parameters": [param.dict() for param in cls.PARAMETERS],
            "parameterGroups": {
                group_name: [param.dict() for param in params]
                for group_name, params in cls.get_parameter_groups().items()
            }
        }
