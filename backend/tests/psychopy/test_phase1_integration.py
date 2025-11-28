"""
Phase 1 Integration Tests - Multi-Target Compiler
Tests the refactored ExperimentCompiler with Python and JavaScript targets.
"""

import pytest
from app.psychopy.compiler import ExperimentCompiler, CompilationTarget


def test_compilation_target_enum():
    """Test CompilationTarget enum values."""
    assert CompilationTarget.PYTHON.value == "python"
    assert CompilationTarget.JAVASCRIPT.value == "javascript"

    # Test enum creation from string
    assert CompilationTarget("python") == CompilationTarget.PYTHON
    assert CompilationTarget("javascript") == CompilationTarget.JAVASCRIPT


def test_compiler_initialization_python():
    """Test compiler initializes correctly for Python target."""
    compiler = ExperimentCompiler(target=CompilationTarget.PYTHON)

    assert compiler.target == CompilationTarget.PYTHON
    assert "python" in compiler.template_dir
    assert compiler.env is not None


def test_compiler_initialization_javascript():
    """Test compiler initializes correctly for JavaScript target."""
    compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

    assert compiler.target == CompilationTarget.JAVASCRIPT
    assert "javascript" in compiler.template_dir
    assert compiler.env is not None


def test_compiler_default_target():
    """Test compiler defaults to Python target."""
    compiler = ExperimentCompiler()

    assert compiler.target == CompilationTarget.PYTHON


def test_backward_compatibility_alias():
    """Test PsychoPyCompiler alias still works."""
    from app.psychopy.compiler import PsychoPyCompiler

    compiler = PsychoPyCompiler()
    assert isinstance(compiler, ExperimentCompiler)
    assert compiler.target == CompilationTarget.PYTHON


def test_backward_compatibility_singleton():
    """Test default compiler instance still works."""
    from app.psychopy.compiler import compiler

    assert isinstance(compiler, ExperimentCompiler)
    assert compiler.target == CompilationTarget.PYTHON


def test_language_filters_registered():
    """Test that language conversion filters are registered."""
    compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

    # Check filters exist
    assert 'js_value' in compiler.env.filters
    assert 'js_op' in compiler.env.filters
    assert 'js_literal' in compiler.env.filters
    assert 'js_color' in compiler.env.filters
    assert 'js_var' in compiler.env.filters


def test_python_compilation_empty_experiment():
    """Test Python compilation with empty experiment."""
    compiler = ExperimentCompiler(target=CompilationTarget.PYTHON)

    psyexp_data = {
        'react_flow': {
            'nodes': [],
            'edges': []
        },
        'component_props': {}
    }

    result = compiler.compile("TestExperiment", psyexp_data)

    # Should return string for Python
    assert isinstance(result, str)
    # Should contain PsychoPy imports
    assert "from psychopy import" in result or "import psychopy" in result


def test_javascript_compilation_empty_experiment():
    """Test JavaScript compilation with empty experiment."""
    compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

    psyexp_data = {
        'react_flow': {
            'nodes': [],
            'edges': []
        },
        'component_props': {}
    }

    result = compiler.compile("TestExperiment", psyexp_data)

    # Should return dict for JavaScript
    assert isinstance(result, dict)
    assert 'html' in result
    assert 'js' in result

    # Verify HTML structure
    assert "<!DOCTYPE html>" in result['html']
    assert "TestExperiment" in result['html']
    assert "psychojs" in result['html'].lower()

    # Verify JS content
    assert "TestExperiment" in result['js']


def test_python_compilation_with_text_component():
    """Test Python compilation with a text component."""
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

    result = compiler.compile("TestExperiment", psyexp_data)

    assert isinstance(result, str)
    assert "welcomeText" in result
    assert "visual.TextStim" in result


def test_component_label_sanitization():
    """Test that component labels are sanitized correctly."""
    compiler = ExperimentCompiler(target=CompilationTarget.PYTHON)

    psyexp_data = {
        'react_flow': {
            'nodes': [
                {
                    'id': 'node1',
                    'type': 'textstim',
                    'data': {'label': 'my-invalid-label!'}
                }
            ],
            'edges': []
        },
        'component_props': {'node1': {}}
    }

    result = compiler.compile("Test", psyexp_data)

    # Label should be sanitized (no hyphens or special chars)
    assert "myinvalidlabel" in result or "component_" in result


def test_render_component_missing_label():
    """Test _render_component handles missing label."""
    compiler = ExperimentCompiler(target=CompilationTarget.PYTHON)

    node = {
        'id': 'test123',
        'type': 'textstim',
        'data': {}  # No label
    }

    result = compiler._render_component(node, {})

    # Should auto-generate label from ID
    assert result  # Non-empty result
    assert "component_" in result


def test_render_component_unknown_type():
    """Test _render_component handles unknown component type."""
    compiler = ExperimentCompiler(target=CompilationTarget.PYTHON)

    node = {
        'id': 'unknown1',
        'type': 'unknown_component_type',
        'data': {'label': 'test'}
    }

    result = compiler._render_component(node, {})

    # Should return empty string for unknown type
    assert result == ""


def test_component_graph_building():
    """Test _build_component_graph constructs relationships correctly."""
    compiler = ExperimentCompiler(target=CompilationTarget.PYTHON)

    nodes = [
        {'id': 'node1', 'type': 'textstim', 'data': {}},
        {'id': 'node2', 'type': 'keyboard', 'data': {}}
    ]

    edges = [
        {'source': 'node1', 'target': 'node2'}
    ]

    graph = compiler._build_component_graph(nodes, edges)

    assert 'node1' in graph
    assert 'node2' in graph
    assert 'node2' in graph['node1']['targets']
    assert 'node1' in graph['node2']['sources']


def test_touch_task_detection():
    """Test _extract_touch_task_info detects touch task components."""
    compiler = ExperimentCompiler(target=CompilationTarget.PYTHON)

    nodes = [
        {'id': 'start1', 'type': 'start_screen', 'data': {'label': 'startScreen'}},
        {'id': 'target1', 'type': 'touch_target', 'data': {'label': 'touchTarget'}},
        {'id': 'controller1', 'type': 'touch_task_controller', 'data': {'label': 'controller'}}
    ]

    edges = [
        {'source': 'start1', 'target': 'controller1'},
        {'source': 'target1', 'target': 'controller1'}
    ]

    graph = compiler._build_component_graph(nodes, edges)
    info = compiler._extract_touch_task_info(nodes, edges, graph)

    assert info['has_touch_task'] is True
    assert 'startScreen' in info['start_screens']
    assert 'touchTarget' in info['touch_targets']
    assert 'controller' in info['controllers']


def test_javascript_placeholder_structure():
    """Test JavaScript placeholder has correct structure."""
    compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

    result = compiler.compile("MyExperiment", {'react_flow': {'nodes': [], 'edges': []}, 'component_props': {}})

    # Verify HTML structure
    html = result['html']
    assert "<html>" in html
    assert "<head>" in html
    assert "<body>" in html
    assert "psychojs" in html
    assert "MyExperiment" in html

    # Verify JS placeholder
    js = result['js']
    assert "MyExperiment" in js
    assert "// Generated by LICS PsychoJS Compiler" in js


def test_multiple_components_render():
    """Test compilation with multiple components."""
    compiler = ExperimentCompiler(target=CompilationTarget.PYTHON)

    psyexp_data = {
        'react_flow': {
            'nodes': [
                {'id': 'text1', 'type': 'textstim', 'data': {'label': 'text1'}},
                {'id': 'rect1', 'type': 'rect', 'data': {'label': 'rect1'}},
                {'id': 'sound1', 'type': 'sound', 'data': {'label': 'sound1'}}
            ],
            'edges': []
        },
        'component_props': {
            'text1': {},
            'rect1': {},
            'sound1': {}
        }
    }

    result = compiler.compile("MultiComponent", psyexp_data)

    assert "text1" in result
    assert "rect1" in result
    assert "sound1" in result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
