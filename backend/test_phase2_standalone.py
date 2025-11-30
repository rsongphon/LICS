#!/usr/bin/env python3
"""
Standalone Phase 2 Test Script
Tests the PsychoJS template rendering and JavaScript code generation.
"""

import sys
import os

# Add backend to path
sys.path.insert(0, '/Users/beacon/LICS/backend')


def test_javascript_templates_exist():
    """Test that JavaScript templates exist."""
    print("Test 1: JavaScript templates exist...")
    try:
        template_dir = '/Users/beacon/LICS/backend/app/psychopy/templates/javascript'

        assert os.path.exists(template_dir), f"JavaScript template directory not found: {template_dir}"

        html_template = os.path.join(template_dir, 'experiment.html.j2')
        js_template = os.path.join(template_dir, 'experiment.js.j2')

        assert os.path.exists(html_template), f"HTML template not found: {html_template}"
        assert os.path.exists(js_template), f"JS template not found: {js_template}"

        print(f"  ✅ JavaScript template directory exists: {template_dir}")
        print(f"  ✅ HTML template exists: experiment.html.j2")
        print(f"  ✅ JS template exists: experiment.js.j2")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        return False


def test_empty_experiment_javascript_compilation():
    """Test JavaScript compilation with empty experiment."""
    print("\nTest 2: Empty experiment JavaScript compilation...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

        compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

        psyexp_data = {
            'react_flow': {
                'nodes': [],
                'edges': []
            },
            'component_props': {}
        }

        result = compiler.compile("EmptyExperiment", psyexp_data)

        # Verify result structure
        assert isinstance(result, dict), "JavaScript compilation should return dict"
        assert 'html' in result, "Result should have 'html' key"
        assert 'js' in result, "Result should have 'js' key"
        assert isinstance(result['html'], str), "HTML should be string"
        assert isinstance(result['js'], str), "JS should be string"

        # Verify HTML content
        html = result['html']
        assert "<!DOCTYPE html>" in html, "HTML should have DOCTYPE"
        assert "EmptyExperiment" in html, "HTML should contain experiment name"
        assert "psychojs" in html.lower(), "HTML should reference PsychoJS"
        assert "pavlovia.org/lib/psychojs" in html, "HTML should load PsychoJS library"
        assert "preview-banner" in html, "HTML should have preview banner"
        assert "loading-screen" in html, "HTML should have loading screen"

        # Verify JS content
        js = result['js']
        assert "EmptyExperiment" in js, "JS should contain experiment name"
        assert "PsychoJS" in js or "psychoJS" in js, "JS should reference PsychoJS"
        assert "Scheduler" in js, "JS should use Scheduler"
        assert "flowScheduler" in js, "JS should have flowScheduler"
        assert "initPsychoJS" in js, "JS should have initPsychoJS function"
        assert "experimentInit" in js, "JS should have experimentInit function"
        assert "quitPsychoJS" in js, "JS should have quitPsychoJS function"

        print(f"  ✅ Compilation successful")
        print(f"  ✅ Result has correct structure (dict with 'html' and 'js' keys)")
        print(f"  ✅ HTML length: {len(result['html'])} characters")
        print(f"  ✅ JS length: {len(result['js'])} characters")
        print(f"  ✅ HTML contains DOCTYPE, experiment name, PsychoJS references")
        print(f"  ✅ JS contains Scheduler, PsychoJS initialization, experiment flow")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_experiment_with_single_component():
    """Test JavaScript compilation with a single text component."""
    print("\nTest 3: Experiment with single text component...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

        compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

        psyexp_data = {
            'react_flow': {
                'nodes': [
                    {
                        'id': 'text1',
                        'type': 'textstim',
                        'data': {'label': 'welcomeText'}
                    }
                ],
                'edges': []
            },
            'component_props': {
                'text1': {
                    'text': 'Hello World',
                    'font': 'Arial',
                    'color': 'white'
                }
            }
        }

        result = compiler.compile("SingleComponentTest", psyexp_data)

        assert isinstance(result, dict), "Should return dict"
        assert 'html' in result and 'js' in result, "Should have html and js"

        html = result['html']
        js = result['js']

        # Verify component appears in generated code
        assert "SingleComponentTest" in html, "HTML should contain experiment name"
        assert "SingleComponentTest" in js, "JS should contain experiment name"
        
        # Check for variable declaration
        assert "let welcomeText;" in js, "JS should declare component variable by name"

        # Verify routine structure for single component
        assert "trialRoutineBegin" in js or "placeholderRoutineBegin" in js, "JS should have routine begin function"

        print(f"  ✅ Single component compilation successful")
        print(f"  ✅ HTML length: {len(html)} characters")
        print(f"  ✅ JS length: {len(js)} characters")
        print(f"  ✅ Routine structure present in JS")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_routine_grouping():
    """Test _group_components_into_routines method."""
    print("\nTest 4: Routine grouping logic...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

        compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

        nodes = [
            {'id': 'text1', 'type': 'textstim', 'data': {'label': 'text1'}},
            {'id': 'rect1', 'type': 'rect', 'data': {'label': 'rect1'}},
            {'id': 'loop1', 'type': 'loop', 'data': {'label': 'trials'}},  # Should be skipped
        ]
        edges = []
        component_props = {}

        routines = compiler._group_components_into_routines(nodes, edges, component_props)

        assert isinstance(routines, list), "Should return list"
        assert len(routines) == 1, "Should create single 'trial' routine for Phase 2"
        assert routines[0]['name'] == 'trial', "Routine should be named 'trial'"
        assert 'components' in routines[0], "Routine should have components list"

        components = routines[0]['components']
        assert len(components) == 2, "Should have 2 components (loop excluded)"
        assert components[0]['name'] == 'text1', "First component should be text1"
        assert components[1]['name'] == 'rect1', "Second component should be rect1"
        assert components[0]['type'] == 'textstim', "Type should match"

        print(f"  ✅ Routine grouping successful")
        print(f"  ✅ Created 1 routine named 'trial'")
        print(f"  ✅ Grouped 2 components (control flow excluded)")
        print(f"  ✅ Component names and types preserved")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_resource_extraction():
    """Test _extract_resources method."""
    print("\nTest 5: Resource extraction logic...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

        compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

        nodes = [
            {'id': 'img1', 'type': 'imagestim', 'data': {}},
            {'id': 'sound1', 'type': 'sound', 'data': {}},
            {'id': 'text1', 'type': 'textstim', 'data': {}},  # No resources
        ]
        component_props = {
            'img1': {'image': '/uploads/experiment1/cat.png'},
            'sound1': {'sound': '/uploads/experiment1/beep.wav'},
            'text1': {'text': 'Hello'}
        }

        resources = compiler._extract_resources(nodes, component_props)

        assert isinstance(resources, list), "Should return list"
        assert len(resources) == 2, "Should extract 2 resources (image + sound)"

        # Verify resource structure
        assert all('name' in r and 'path' in r for r in resources), "Resources should have name and path"

        # Check extracted filenames
        resource_names = [r['name'] for r in resources]
        assert 'cat.png' in resource_names, "Should extract image filename"
        assert 'beep.wav' in resource_names, "Should extract sound filename"

        print(f"  ✅ Resource extraction successful")
        print(f"  ✅ Extracted 2 resources from 3 components")
        print(f"  ✅ Resources: {resource_names}")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_html_structure():
    """Test HTML template structure in detail."""
    print("\nTest 6: HTML template structure...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

        compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

        psyexp_data = {
            'react_flow': {'nodes': [], 'edges': []},
            'component_props': {}
        }

        result = compiler.compile("HTMLTest", psyexp_data)
        html = result['html']

        # Check essential HTML structure
        required_elements = [
            '<html>',
            '<head>',
            '<body>',
            '</body>',
            '</html>',
            '<meta charset="utf-8">',
            '<title>HTMLTest</title>',
            # 'psychojs.js', # Removed as we use full URL now
            'pixi-sound.js',
            'preview-banner',
            'loading-screen',
            'root',  # PsychoJS target container
            # 'experiment.js',  # No longer external
            'const psychoJS = new PsychoJS',  # Embedded JS content
            # 'pavlovia.org/lib/psychojs-2023.2.3.js',  # Pavlovia CDN (now in JS import)
            'createjs.min.js',  # Required dependency
        ]

        missing = [elem for elem in required_elements if elem not in html]
        assert not missing, f"Missing HTML elements: {missing}"

        # Check for module type
        assert 'type="module"' in html, "Script should be type='module'"

        # Check CSS styles present
        assert '<style>' in html, "Should have style tag"
        assert 'background-color' in html, "Should have styling"

        # Check preview banner warning
        assert 'PREVIEW MODE' in html, "Should have preview mode warning"
        assert 'GPIO is simulated' in html, "Should warn about GPIO simulation"

        print(f"  ✅ HTML structure complete")
        print(f"  ✅ All required HTML elements present")
        print(f"  ✅ CSS styling included")
        print(f"  ✅ Preview banner with warnings")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_javascript_scheduler_structure():
    """Test JavaScript Scheduler structure in detail."""
    print("\nTest 7: JavaScript Scheduler structure...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

        compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

        # Add a component to ensure routines are generated
        psyexp_data = {
            'react_flow': {
                'nodes': [
                    {'id': 'test_text', 'type': 'text', 'data': {'label': 'text_1'}}
                ], 
                'edges': []
            },
            'component_props': {}
        }

        result = compiler.compile("SchedulerTest", psyexp_data)
        js = result['js']

        # Check for essential Scheduler components
        required_elements = [
            "const { core, data, sound, util, visual, hardware } = await import('https://pavlovia.org/lib/psychojs-2023.2.3.js');",
            'const { PsychoJS } = core;',
            'const { Window } = core;',
            'const { Scheduler } = util;',
            'const psychoJS = new PsychoJS',
            'psychoJS.start',
            'psychoJS.start',
            'psychoJS.schedule(experimentInit)',
            'flowScheduler.add(trialRoutineBegin)',
            'flowScheduler.add(trialRoutineEachFrame)',
            'flowScheduler.add(trialRoutineEnd)',
            'flowScheduler.add(quitPsychoJS',
            'new Scheduler(psychoJS)',
            'function initPsychoJS()',
            'function experimentInit()',
            'function updateInfo()',
            'function quitPsychoJS',
            'psychoJS.start({',
            'psychoJS.schedule(experimentInit)',
            # 'psychoJS.schedule(psychoJS.gui.DlgFromDict',  # Dialog disabled for preview
        ]

        # Check for placeholder text if no components
        if 'Placeholder Routine' in js:
            print("  ✅ Placeholder routine text found")
        missing = [elem for elem in required_elements if elem not in js]
        if missing:
            print("\nGenerated JS:\n" + js)
        assert not missing, f"Missing JS elements: {missing}"

        # Check for placeholder routine (empty experiment)
        assert 'placeholderRoutineBegin' in js or 'trialRoutineBegin' in js, "Should have routine begin function"

        print(f"  ✅ JavaScript Scheduler structure complete")
        print(f"  ✅ All required Scheduler elements present")
        print(f"  ✅ Routine functions defined")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_write_output_files():
    """Write generated HTML/JS to files for manual browser testing."""
    print("\nTest 8: Write output files for manual testing...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

        compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

        # Test with single component
        psyexp_data = {
            'react_flow': {
                'nodes': [
                    {
                        'id': 'text1',
                        'type': 'textstim',
                        'data': {'label': 'welcomeText'}
                    }
                ],
                'edges': []
            },
            'component_props': {
                'text1': {
                    'text': 'Hello from LICS PsychoJS!',
                    'font': 'Arial',
                    'color': 'white'
                }
            }
        }

        result = compiler.compile("ManualTestExperiment", psyexp_data)

        # Write files to backend directory for easy access
        output_dir = '/Users/beacon/LICS/backend/psychojs_test_output'
        os.makedirs(output_dir, exist_ok=True)

        html_path = os.path.join(output_dir, 'test_experiment.html')
        js_path = os.path.join(output_dir, 'experiment.js')

        # Write HTML file
        with open(html_path, 'w') as f:
            f.write(result['html'])

        # Write JS file
        with open(js_path, 'w') as f:
            f.write(result['js'])

        print(f"  ✅ Output files written successfully")
        print(f"  ✅ HTML: {html_path}")
        print(f"  ✅ JS: {js_path}")
        print(f"\n  📝 To test in browser:")
        print(f"     1. Open {html_path} in a web browser")
        print(f"     2. Check browser console for errors")
        print(f"     3. Verify PsychoJS loads and initializes")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run all Phase 2 tests."""
    print("=" * 70)
    print("PHASE 2 TESTS - PsychoJS Template Rendering")
    print("=" * 70)

    tests = [
        test_javascript_templates_exist,
        test_empty_experiment_javascript_compilation,
        test_experiment_with_single_component,
        test_routine_grouping,
        test_resource_extraction,
        test_html_structure,
        test_javascript_scheduler_structure,
        test_write_output_files,
    ]

    results = []
    for test in tests:
        try:
            passed = test()
            results.append((test.__name__, passed))
        except Exception as e:
            print(f"\n  ❌ Unexpected error in {test.__name__}: {e}")
            import traceback
            traceback.print_exc()
            results.append((test.__name__, False))

    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)

    passed_count = sum(1 for _, passed in results if passed)
    total_count = len(results)

    for test_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status}: {test_name}")

    print(f"\nTotal: {passed_count}/{total_count} tests passed")

    if passed_count == total_count:
        print("\n🎉 ALL PHASE 2 TESTS PASSED! JavaScript templates working correctly.")
        print("📋 Next steps:")
        print("   - Phase 3-6: Create 21 component templates")
        print("   - Phase 7: Add frontend preview panel")
        return 0
    else:
        print(f"\n⚠️  {total_count - passed_count} test(s) failed. Review output above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
