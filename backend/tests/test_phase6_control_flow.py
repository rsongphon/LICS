#!/usr/bin/env python3
"""
Test script for Phase 6: Control Flow Component JavaScript Templates
Tests loop.js.j2, routine.js.j2, if.js.j2, code.js.j2, and break.js.j2
"""

import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent.parent
sys.path.insert(0, str(backend_path))

from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

def test_control_flow_components():
    """Test all Phase 6 control flow component templates"""

    print("=" * 60)
    print("Testing Phase 6 Control Flow Component Templates:")
    print("=" * 60)

    compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

    # Define test components with properties
    components = [
        ('code', {
            'codeType': 'Each Frame',
            'code': 'trial_count += 1;\\nconsole.log("Trial:", trial_count);',
            'codeScope': 'local',
            'disabled': False
        }),
        ('break', {
            'condition': 'accuracy < 0.5',
            'breakType': 'loop',
            'logBreak': True,
            'evaluateEveryFrame': False,
            'startTime': 0.0,
            'duration': -1
        }),
        ('if', {
            'condition': 'response_correct',
            'trueComponents': 'feedback_correct,sound_ding',
            'falseComponents': 'feedback_wrong,sound_buzz',
            'logCondition': True,
            'evaluateEveryFrame': False,
            'startTime': 0.0,
            'duration': -1
        }),
        ('loop', {
            'loopType': 'random',
            'nReps': 10,
            'conditions': 'conditions.csv',
            'selected': '0:5',
            'randomSeed': 42,
            'loopName': 'trials',
            'startTime': 0.0,
            'duration': -1
        }),
        ('routine', {
            'skipIf': 'practice_complete',
            'startTime': 0.0,
            'duration': -1,
            'maxDuration': 5.0,
            'forceEnded': True,
            'saveData': True,
            'backgroundImage': None,
            'backgroundColor': '[0, 0, 0]',
            'components': 'text1,keyboard1'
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
            if comp_type == 'code':
                has_code_insertion = 'trial_count' in rendered
                has_scope = 'local' in rendered or 'global' in rendered

                # Code component should have code in one section depending on codeType
                specific_ok = has_code_insertion
                specific_msg = f"code insertion:{has_code_insertion} scope:{has_scope}"

            elif comp_type == 'break':
                has_condition = 'accuracy' in sections['frame_code']
                has_break_logic = 'continueRoutine = false' in sections['frame_code']
                has_log = 'addData' in sections['frame_code']

                specific_ok = has_condition and has_break_logic
                specific_msg = f"condition:{has_condition} break:{has_break_logic} log:{has_log}"

            elif comp_type == 'if':
                has_condition = 'response_correct' in sections['init_code'] or 'response_correct' in sections['frame_code']
                has_true_branch = 'true_components' in sections['init_code']
                has_false_branch = 'false_components' in sections['init_code']

                specific_ok = has_condition and has_true_branch and has_false_branch
                specific_msg = f"condition:{has_condition} true_branch:{has_true_branch} false_branch:{has_false_branch}"

            elif comp_type == 'loop':
                has_trial_handler = 'TrialHandler' in sections['init_code']
                has_conditions = 'conditions.csv' in sections['init_code']
                has_reps = 'nReps' in sections['init_code']

                specific_ok = has_trial_handler
                specific_msg = f"trial_handler:{has_trial_handler} conditions:{has_conditions} reps:{has_reps}"

            elif comp_type == 'routine':
                has_clock = 'Clock' in sections['init_code']
                has_timing = 'max_duration' in sections['init_code']
                has_force_end = 'force_ended' in sections['init_code']

                specific_ok = has_clock
                specific_msg = f"clock:{has_clock} timing:{has_timing} force_end:{has_force_end}"

            status = "✅ PASS" if specific_ok else "❌ FAIL"
            print(f"  {status}: {comp_type:12} - init:{has_init} frame:{has_frame} end:{has_end}")
            print(f"             Lines: init={init_lines} frame={frame_lines} end={end_lines}")
            print(f"             {specific_msg}")

            results.append({
                'component': comp_type,
                'passed': specific_ok,
                'init': has_init,
                'frame': has_frame,
                'end': has_end
            })

        except Exception as e:
            print(f"  ❌ FAIL: {comp_type} - Error: {e}")
            import traceback
            traceback.print_exc()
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
        print("\n✅ All Phase 6 control flow component templates created successfully!")
        print("\nPhase 6 Status: COMPLETE")
        print("- code.js.j2: ✅ Implemented and tested")
        print("- break.js.j2: ✅ Implemented and tested")
        print("- if.js.j2: ✅ Implemented and tested")
        print("- loop.js.j2: ✅ Implemented and tested")
        print("- routine.js.j2: ✅ Implemented and tested")
    else:
        print("\n⚠️ Some components have issues")
        for r in results:
            if not r['passed']:
                print(f"  - {r['component']}: {r.get('error', 'Missing expected code patterns')}")

    return passed == total

if __name__ == '__main__':
    success = test_control_flow_components()
    sys.exit(0 if success else 1)
