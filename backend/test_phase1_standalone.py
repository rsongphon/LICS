#!/usr/bin/env python3
"""
Standalone Phase 1 Test Script
Tests the refactored compiler without requiring pytest or database.
"""

import sys
import os

# Add backend to path
sys.path.insert(0, '/Users/beacon/LICS/backend')

def test_imports():
    """Test that all imports work."""
    print("Test 1: Imports...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget, PsychoPyCompiler
        print("  ✅ ExperimentCompiler imported")
        print("  ✅ CompilationTarget imported")
        print("  ✅ PsychoPyCompiler (backward compatibility) imported")
        return True
    except Exception as e:
        print(f"  ❌ Import failed: {e}")
        return False


def test_compilation_targets():
    """Test CompilationTarget enum."""
    print("\nTest 2: CompilationTarget enum...")
    try:
        from app.psychopy.compiler import CompilationTarget

        assert CompilationTarget.PYTHON.value == "python", "Python target value mismatch"
        assert CompilationTarget.JAVASCRIPT.value == "javascript", "JavaScript target value mismatch"

        # Test enum creation
        assert CompilationTarget("python") == CompilationTarget.PYTHON
        assert CompilationTarget("javascript") == CompilationTarget.JAVASCRIPT

        print("  ✅ Enum values correct")
        print(f"  ✅ Available targets: {[t.value for t in CompilationTarget]}")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        return False


def test_python_compiler_initialization():
    """Test Python compiler initialization."""
    print("\nTest 3: Python compiler initialization...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

        compiler = ExperimentCompiler(target=CompilationTarget.PYTHON)

        assert compiler.target == CompilationTarget.PYTHON
        assert "python" in compiler.template_dir
        assert compiler.env is not None

        print(f"  ✅ Compiler initialized with target: {compiler.target.value}")
        print(f"  ✅ Template directory: {compiler.template_dir}")
        print(f"  ✅ Jinja2 environment created")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_javascript_compiler_initialization():
    """Test JavaScript compiler initialization."""
    print("\nTest 4: JavaScript compiler initialization...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

        compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

        assert compiler.target == CompilationTarget.JAVASCRIPT
        assert "javascript" in compiler.template_dir
        assert compiler.env is not None

        print(f"  ✅ Compiler initialized with target: {compiler.target.value}")
        print(f"  ✅ Template directory: {compiler.template_dir}")
        print(f"  ✅ Jinja2 environment created")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_language_filters():
    """Test language conversion filters."""
    print("\nTest 5: Language conversion filters...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

        compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

        # Check filters are registered
        filters = ['js_value', 'js_op', 'js_literal', 'js_color', 'js_var', 'python_val']
        for filter_name in filters:
            assert filter_name in compiler.env.filters, f"Filter '{filter_name}' not registered"

        print(f"  ✅ All {len(filters)} filters registered:")
        for f in filters:
            print(f"     - {f}")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_python_compilation():
    """Test Python compilation with empty experiment."""
    print("\nTest 6: Python compilation (empty experiment)...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

        compiler = ExperimentCompiler(target=CompilationTarget.PYTHON)

        psyexp_data = {
            'react_flow': {
                'nodes': [],
                'edges': []
            },
            'component_props': {}
        }

        result = compiler.compile("TestExperiment", psyexp_data)

        assert isinstance(result, str), "Python compilation should return string"
        assert len(result) > 0, "Result should not be empty"

        print(f"  ✅ Compilation successful")
        print(f"  ✅ Result type: {type(result).__name__}")
        print(f"  ✅ Result length: {len(result)} characters")
        print(f"  ✅ First 100 chars: {result[:100]}...")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_javascript_compilation():
    """Test JavaScript compilation with empty experiment."""
    print("\nTest 7: JavaScript compilation (empty experiment)...")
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

        result = compiler.compile("TestExperiment", psyexp_data)

        assert isinstance(result, dict), "JavaScript compilation should return dict"
        assert 'html' in result, "Result should have 'html' key"
        assert 'js' in result, "Result should have 'js' key"
        assert isinstance(result['html'], str), "HTML should be string"
        assert isinstance(result['js'], str), "JS should be string"
        assert "<!DOCTYPE html>" in result['html'], "HTML should have DOCTYPE"
        assert "TestExperiment" in result['html'], "HTML should contain experiment name"
        assert "psychojs" in result['html'].lower(), "HTML should reference PsychoJS"

        print(f"  ✅ Compilation successful")
        print(f"  ✅ Result type: {type(result).__name__}")
        print(f"  ✅ HTML length: {len(result['html'])} characters")
        print(f"  ✅ JS length: {len(result['js'])} characters")
        print(f"  ✅ HTML preview: {result['html'][:150]}...")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_backward_compatibility():
    """Test backward compatibility."""
    print("\nTest 8: Backward compatibility...")
    try:
        from app.psychopy.compiler import PsychoPyCompiler, compiler as default_compiler

        # Test alias
        instance = PsychoPyCompiler()
        assert instance.target.value == "python", "Default should be Python"

        # Test default singleton
        assert default_compiler.target.value == "python", "Default compiler should be Python"

        print(f"  ✅ PsychoPyCompiler alias works")
        print(f"  ✅ Default compiler instance works")
        print(f"  ✅ Both default to Python target")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_python_with_component():
    """Test Python compilation with a component."""
    print("\nTest 9: Python compilation with TextStim component...")
    try:
        from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

        compiler = ExperimentCompiler(target=CompilationTarget.PYTHON)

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

        result = compiler.compile("ComponentTest", psyexp_data)

        assert "welcomeText" in result, "Component label should appear in code"
        assert "visual.TextStim" in result or "TextStim" in result, "Should use PsychoPy TextStim"

        print(f"  ✅ Component rendered successfully")
        print(f"  ✅ Result contains component label")
        print(f"  ✅ Result contains PsychoPy visual.TextStim")
        return True
    except Exception as e:
        print(f"  ❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run all tests."""
    print("=" * 70)
    print("PHASE 1 INTEGRATION TESTS - Multi-Target Compiler")
    print("=" * 70)

    tests = [
        test_imports,
        test_compilation_targets,
        test_python_compiler_initialization,
        test_javascript_compiler_initialization,
        test_language_filters,
        test_python_compilation,
        test_javascript_compilation,
        test_backward_compatibility,
        test_python_with_component,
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
        print("\n🎉 ALL TESTS PASSED! Phase 1 is ready for Phase 2.")
        return 0
    else:
        print(f"\n⚠️  {total_count - passed_count} test(s) failed. Review output above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
