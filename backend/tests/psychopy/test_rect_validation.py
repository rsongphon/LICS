"""
Validation test for RectComponent end-to-end functionality.

This test validates:
1. Component can be instantiated
2. Properties can be validated with custom values
3. Code can be generated
4. Generated code is valid Python syntax
"""

import ast
import pytest
from app.psychopy.components.visual.rect import RectComponent


def test_rect_component_full_workflow():
    """Test complete workflow: instantiate -> validate -> generate code."""

    # Step 1: Create component instance
    component = RectComponent()

    assert component.COMPONENT_TYPE == "rect"
    assert component.CATEGORY == "visual"

    # Step 2: Validate properties (simulating what frontend would send)
    custom_props = {
        "width": 0.8,
        "height": 0.6,
        "pos": (0.2, -0.3),
        "fillColor": "#FF0000",
        "lineColor": "blue",
        "opacity": 0.75,
        "ori": 45.0,
        "colorSpace": "rgb",
        "startTime": 1.0,
        "duration": 2.5,
        "units": "height",
        "anchor": "center",
        "interpolate": True,
        "draggable": False,
        "depth": -1.0,
        "flipHoriz": False,
        "flipVert": True,
    }

    validated_props = component.validate_props(custom_props)

    # Verify validation worked
    assert validated_props["width"] == 0.8
    assert validated_props["height"] == 0.6
    assert validated_props["pos"] == (0.2, -0.3)
    assert validated_props["fillColor"] == "#FF0000"
    assert validated_props["opacity"] == 0.75
    assert validated_props["flipVert"] is True

    # Step 3: Generate code (simulating what happens during compilation)
    node_data = {
        "id": "rect_test_1",
        "label": "my_rectangle",
        "type": "rect"
    }

    generated_code = component.generate_code(node_data, validated_props)

    # Step 4: Verify generated code
    assert "my_rectangle = visual.Rect(" in generated_code
    assert "width=0.8" in generated_code
    assert "height=0.6" in generated_code
    assert "pos=(0.2, -0.3)" in generated_code
    assert "fillColor='#FF0000'" in generated_code
    assert "lineColor='blue'" in generated_code
    assert "opacity=0.75" in generated_code
    assert "ori=45.0" in generated_code
    assert "my_rectangle_start_time = 1.0" in generated_code
    assert "my_rectangle_duration = 2.5" in generated_code

    # Step 5: Verify generated code is valid Python syntax
    try:
        # Parse the generated code to ensure it's syntactically valid
        # We need to wrap it in a valid context for parsing
        code_with_context = f"""
from psychopy import visual

win = None  # Mock window

{generated_code}
"""
        ast.parse(code_with_context)
    except SyntaxError as e:
        pytest.fail(f"Generated code has syntax error: {e}")

    print("\n" + "="*70)
    print("✅ VALIDATION SUCCESS!")
    print("="*70)
    print("\nGenerated PsychoPy Code:")
    print("-"*70)
    print(generated_code)
    print("-"*70)


def test_rect_component_with_defaults():
    """Test that component works with all default values."""

    component = RectComponent()

    # Validate with empty props (should use all defaults)
    validated_props = component.validate_props({})

    # Check key defaults
    assert validated_props["width"] == 0.5
    assert validated_props["height"] == 0.5
    assert validated_props["pos"] == (0.0, 0.0)
    assert validated_props["fillColor"] == "white"
    assert validated_props["opacity"] == 1.0
    assert validated_props["startTime"] == 0.0
    assert validated_props["duration"] == 1.0

    # Generate code with defaults
    node_data = {"id": "rect_default", "label": "default_rect"}
    generated_code = component.generate_code(node_data, validated_props)

    assert "default_rect = visual.Rect(" in generated_code
    assert "width=0.5" in generated_code
    assert "fillColor='white'" in generated_code

    print("\n" + "="*70)
    print("✅ DEFAULT VALUES TEST PASSED!")
    print("="*70)


def test_rect_component_validation_errors():
    """Test that validation catches invalid values."""

    component = RectComponent()

    # Test opacity out of range
    with pytest.raises(ValueError, match="must be <= 1.0"):
        component.validate_props({"opacity": 1.5})

    with pytest.raises(ValueError, match="must be >= 0.0"):
        component.validate_props({"opacity": -0.1})

    # Test invalid colorSpace
    with pytest.raises(ValueError, match="must be one of"):
        component.validate_props({"colorSpace": "invalid"})

    # Test invalid units
    with pytest.raises(ValueError, match="must be one of"):
        component.validate_props({"units": "meters"})

    print("\n" + "="*70)
    print("✅ VALIDATION ERRORS TEST PASSED!")
    print("="*70)


def test_rect_component_parameter_groups():
    """Test that parameters are properly grouped for UI."""

    component = RectComponent()
    groups = component.get_parameter_groups()

    # Verify all groups exist
    assert "basic" in groups
    assert "appearance" in groups
    assert "timing" in groups
    assert "advanced" in groups

    # Verify basic group has expected parameters
    basic_params = [p.name for p in groups["basic"]]
    assert "width" in basic_params
    assert "height" in basic_params
    assert "pos" in basic_params
    assert "fillColor" in basic_params

    # Verify appearance group
    appearance_params = [p.name for p in groups["appearance"]]
    assert "lineColor" in appearance_params
    assert "opacity" in appearance_params
    assert "ori" in appearance_params

    # Verify timing group
    timing_params = [p.name for p in groups["timing"]]
    assert "startTime" in timing_params
    assert "duration" in timing_params

    # Verify advanced group
    advanced_params = [p.name for p in groups["advanced"]]
    assert "units" in advanced_params
    assert "depth" in advanced_params
    assert "draggable" in advanced_params

    print("\n" + "="*70)
    print("✅ PARAMETER GROUPS TEST PASSED!")
    print("="*70)
    print(f"\nBasic group ({len(basic_params)} params): {', '.join(basic_params)}")
    print(f"Appearance group ({len(appearance_params)} params): {', '.join(appearance_params)}")
    print(f"Timing group ({len(timing_params)} params): {', '.join(timing_params)}")
    print(f"Advanced group ({len(advanced_params)} params): {', '.join(advanced_params)}")


if __name__ == "__main__":
    # Run all validation tests
    test_rect_component_full_workflow()
    test_rect_component_with_defaults()
    test_rect_component_validation_errors()
    test_rect_component_parameter_groups()

    print("\n" + "="*70)
    print("🎉 ALL VALIDATION TESTS PASSED!")
    print("="*70)
