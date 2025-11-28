#!/usr/bin/env python3
"""
Test script for Phase 4: Input Component JavaScript Templates
Tests keyboard.js.j2 and mouse.js.j2
"""

import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent
sys.path.insert(0, str(backend_path))

from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

def test_input_components():
    """Test all Phase 4 input component templates"""

    print("=" * 60)
    print("Testing Phase 4 Input Component Templates:")
    print("=" * 60)

    compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

    # Define test components with properties
    components = [
        ('keyboard', {
            'allowedKeys': ['space', 'return', 'escape'],
            'storeResponse': True,
            'store': 'last',
            'forceEndRoutine': True,
            'correctAns': 'space',
            'storeCorrect': True,
            'waitRelease': False,
            'startTime': 0.0,
            'duration': 5.0
        }),
        ('mouse', {
            'clickableStimuli': ['target1', 'target2'],
            'validButtons': [0, 1],  # left and middle click
            'forceEndRoutine': True,
            'saveMouseState': True,
            'newClicksOnly': True,
            'saveClicks': True,
            'savePosition': True,
            'startTime': 0.0,
            'duration': 5.0
        }),
    ]

    results = []

    for comp_type, props in components:
        print(f"\n✓ Testing {comp_type} component...")

        # Create test node
        node = {
            'id': f'{comp_type}1',
            'type': comp_type,
            'data': {'label': f'test_{comp_type}'}
        }

        try:
            # Render the component
            rendered = compiler._render_component(node, props)

            # Parse into sections
            sections = compiler._parse_js_component_code(rendered)

            # Verify sections exist
            has_init = len(sections['init_code']) > 0
            has_frame = len(sections['frame_code']) > 0
            has_end = len(sections['end_code']) > 0

            init_lines = len([l for l in sections['init_code'].split('\n') if l.strip()])
            frame_lines = len([l for l in sections['frame_code'].split('\n') if l.strip()])
            end_lines = len([l for l in sections['end_code'].split('\n') if l.strip()])

            # Verify component-specific code patterns
            if comp_type == 'keyboard':
                has_keyboard_init = 'core.Keyboard' in sections['init_code']
                has_getkeys = 'getKeys' in sections['frame_code']
                has_store_mode = 'storeMode' in sections['frame_code']
                has_correct_check = 'isCorrect' in sections['end_code']

                specific_ok = has_keyboard_init and has_getkeys and has_store_mode and has_correct_check
                specific_msg = f"keyboard init:{has_keyboard_init} getKeys:{has_getkeys} storeMode:{has_store_mode} correctCheck:{has_correct_check}"

            elif comp_type == 'mouse':
                has_mouse_init = 'core.Mouse' in sections['init_code']
                has_getpressed = 'getPressed' in sections['frame_code']
                has_clickable = 'clickable' in sections['frame_code']
                has_position_save = 'positions.map' in sections['end_code']

                specific_ok = has_mouse_init and has_getpressed and has_clickable and has_position_save
                specific_msg = f"mouse init:{has_mouse_init} getPressed:{has_getpressed} clickable:{has_clickable} posSave:{has_position_save}"

            status = "✅ PASS" if (has_init and has_frame and has_end and specific_ok) else "❌ FAIL"
            print(f"  {status}: {comp_type:12} - init:{has_init} frame:{has_frame} end:{has_end}")
            print(f"             Lines: init={init_lines} frame={frame_lines} end={end_lines}")
            print(f"             {specific_msg}")

            results.append({
                'component': comp_type,
                'passed': has_init and has_frame and has_end and specific_ok,
                'init': has_init,
                'frame': has_frame,
                'end': has_end
            })

        except Exception as e:
            print(f"  ❌ FAIL: {comp_type} - Error: {e}")
            results.append({
                'component': comp_type,
                'passed': False,
                'error': str(e)
            })

    # Summary
    print("\n" + "=" * 60)
    passed = sum(1 for r in results if r['passed'])
    total = len(results)
    print(f"Results: {passed}/{total} components passing")
    print("=" * 60)

    if passed == total:
        print("\n✅ All Phase 4 input component templates created successfully!")
        print("\nPhase 4 Status: COMPLETE")
        print("- keyboard.js.j2: ✅ Implemented and tested")
        print("- mouse.js.j2: ✅ Implemented and tested")
    else:
        print("\n⚠️ Some components have issues")
        for r in results:
            if not r['passed']:
                print(f"  - {r['component']}: {r.get('error', 'Missing sections')}")

    return passed == total

if __name__ == '__main__':
    success = test_input_components()
    sys.exit(0 if success else 1)
