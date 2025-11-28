"""
Language conversion utilities for Jinja2 templates.

Provides filters for converting Python code patterns to JavaScript equivalents.
"""

def python_to_js_value(value, type_hint="auto"):
    """
    Convert Python value representation to JavaScript.

    Args:
        value: The value to convert
        type_hint: Type hint for conversion ("bool", "none", "string", "list", "auto")

    Returns:
        JavaScript-compatible value representation

    Examples:
        >>> python_to_js_value(True, "bool")
        'true'
        >>> python_to_js_value(None, "none")
        'null'
        >>> python_to_js_value([1, 2, 3], "list")
        [1, 2, 3]
    """
    if type_hint == "bool":
        if isinstance(value, bool):
            return "true" if value else "false"
        return str(value).lower()

    elif type_hint == "none" or type_hint == "null":
        return "null" if value is None else value

    elif type_hint == "string":
        return value

    elif type_hint == "list" or type_hint == "array":
        return value

    elif type_hint == "auto":
        if value is None:
            return "null"
        elif isinstance(value, bool):
            return "true" if value else "false"
        else:
            return value

    return value


def python_to_js_operator(operator):
    """
    Convert Python operators to JavaScript equivalents.

    Args:
        operator: Python operator string

    Returns:
        JavaScript operator string

    Examples:
        >>> python_to_js_operator("is")
        '==='
        >>> python_to_js_operator("and")
        '&&'
    """
    mapping = {
        "is": "===",
        "is not": "!==",
        "not": "!",
        "and": "&&",
        "or": "||",
        "True": "true",
        "False": "false",
        "None": "null",
    }
    return mapping.get(operator, operator)


def python_to_js_literal(value):
    """
    Convert Python literal to JavaScript literal.

    Handles common Python types and converts them to JavaScript equivalents.

    Args:
        value: Python value to convert

    Returns:
        JavaScript literal string
    """
    if value is None:
        return "null"
    elif isinstance(value, bool):
        return "true" if value else "false"
    elif isinstance(value, str):
        # Escape quotes and return quoted string
        escaped = value.replace('"', '\\"').replace("'", "\\'")
        return f'"{escaped}"'
    elif isinstance(value, (int, float)):
        return str(value)
    elif isinstance(value, (list, tuple)):
        items = [python_to_js_literal(item) for item in value]
        return f"[{', '.join(items)}]"
    elif isinstance(value, dict):
        pairs = [f"{python_to_js_literal(k)}: {python_to_js_literal(v)}"
                 for k, v in value.items()]
        return f"{{{', '.join(pairs)}}}"
    else:
        return repr(value)


def to_js_color(color_value):
    """
    Convert PsychoPy color to PsychoJS color constructor.

    Args:
        color_value: Color string (e.g., 'white', '#FF0000', [1.0, 0.5, 0.0])

    Returns:
        JavaScript PsychoJS color constructor call

    Examples:
        >>> to_js_color('white')
        "new util.Color('white')"
        >>> to_js_color('#FF0000')
        "new util.Color('#FF0000')"
    """
    if isinstance(color_value, str):
        return f"new util.Color('{color_value}')"
    elif isinstance(color_value, (list, tuple)):
        color_str = f"[{', '.join(str(c) for c in color_value)}]"
        return f"new util.Color({color_str})"
    else:
        return f"new util.Color('{color_value}')"


def sanitize_js_variable_name(name):
    """
    Sanitize a variable name for JavaScript.

    Ensures the name is a valid JavaScript identifier.

    Args:
        name: Variable name to sanitize

    Returns:
        Valid JavaScript variable name
    """
    # Remove invalid characters
    sanitized = "".join(c if c.isalnum() or c == "_" else "_" for c in str(name))

    # Ensure doesn't start with digit
    if sanitized and sanitized[0].isdigit():
        sanitized = f"_{sanitized}"

    # Ensure not empty
    if not sanitized:
        sanitized = "component"

    # Avoid JavaScript reserved words
    reserved = {
        "break", "case", "catch", "class", "const", "continue", "debugger",
        "default", "delete", "do", "else", "export", "extends", "finally",
        "for", "function", "if", "import", "in", "instanceof", "new",
        "return", "super", "switch", "this", "throw", "try", "typeof",
        "var", "void", "while", "with", "yield", "let", "static", "enum",
        "await", "implements", "interface", "package", "private", "protected",
        "public"
    }

    if sanitized.lower() in reserved:
        sanitized = f"{sanitized}_"

    return sanitized


def register_filters(env):
    """
    Register all language conversion filters with a Jinja2 environment.

    Args:
        env: Jinja2 Environment instance
    """
    env.filters['js_value'] = python_to_js_value
    env.filters['js_op'] = python_to_js_operator
    env.filters['js_literal'] = python_to_js_literal
    env.filters['js_color'] = to_js_color
    env.filters['js_var'] = sanitize_js_variable_name
