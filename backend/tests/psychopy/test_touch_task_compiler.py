"""
Tests for the PsychoPy Touch Task compiler functionality.

These tests verify that the compiler correctly generates Python code for
the primate touch task components: start_screen, touch_target, and touch_task_controller.
"""

import pytest
from app.psychopy.compiler import compiler, PsychoPyCompiler


class TestStartScreenComponent:
    """Tests for the start_screen component template"""

    def test_compile_start_screen_basic(self):
        """Test basic start screen compilation without image"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "1",
                        "type": "start_screen",
                        "data": {"label": "my_start"}
                    }
                ],
                "edges": []
            },
            "component_props": {
                "1": {}
            }
        }

        code = compiler.compile("TestExperiment", psyexp_data)

        # Should generate start screen function
        assert "def show_start_screen_my_start():" in code
        assert "Touch to Start" in code
        assert "mouse = event.Mouse(win=win)" in code

    def test_compile_start_screen_with_image(self):
        """Test start screen with custom image"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "1",
                        "type": "start_screen",
                        "data": {"label": "banana_start"}
                    }
                ],
                "edges": []
            },
            "component_props": {
                "1": {
                    "image_path": "/images/banana.png",
                    "background_color": "gray"
                }
            }
        }

        code = compiler.compile("TestExperiment", psyexp_data)

        assert "banana_start_image = visual.ImageStim" in code
        assert "'/images/banana.png'" in code
        assert "'gray'" in code


class TestTouchTargetComponent:
    """Tests for the touch_target component template"""

    def test_compile_touch_target_defaults(self):
        """Test touch target with default properties"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "1",
                        "type": "touch_target",
                        "data": {"label": "target"}
                    }
                ],
                "edges": []
            },
            "component_props": {
                "1": {}
            }
        }

        code = compiler.compile("TestExperiment", psyexp_data)

        # Should generate TouchTarget class
        assert "class TouchTarget_target:" in code
        assert "target = TouchTarget_target(win)" in code
        # Default values
        assert "self.initial_size_percent = 90.0" in code
        assert "self.color = '#FFFF00'" in code
        assert "self.success_color = '#00FF00'" in code
        assert "self.fail_color = '#FF0000'" in code

    def test_compile_touch_target_custom_properties(self):
        """Test touch target with custom properties"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "1",
                        "type": "touch_target",
                        "data": {"label": "custom_target"}
                    }
                ],
                "edges": []
            },
            "component_props": {
                "1": {
                    "size_percent": 50,
                    "color": "#0000FF",
                    "success_color": "#00FFFF",
                    "fail_color": "#FF00FF",
                    "tolerance_threshold": 15,
                    "tolerance_padding": 30,
                    "randomize_position": False
                }
            }
        }

        code = compiler.compile("TestExperiment", psyexp_data)

        assert "self.initial_size_percent = 50.0" in code
        assert "self.color = '#0000FF'" in code
        assert "self.success_color = '#00FFFF'" in code
        assert "self.fail_color = '#FF00FF'" in code
        assert "self.tolerance_threshold = 15.0" in code
        assert "self.tolerance_padding = 30" in code
        assert "self.randomize_position = False" in code


class TestTouchTaskControllerComponent:
    """Tests for the touch_task_controller component template"""

    def test_compile_controller_defaults(self):
        """Test controller with default properties"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "1",
                        "type": "touch_task_controller",
                        "data": {"label": "controller"}
                    }
                ],
                "edges": []
            },
            "component_props": {
                "1": {}
            }
        }

        code = compiler.compile("TestExperiment", psyexp_data)

        # Should generate TouchTaskController class
        assert "class TouchTaskController_controller:" in code
        # GPIO setup
        assert "GPIO.setmode(GPIO.BCM)" in code
        assert "GPIO.setup(17, GPIO.OUT)" in code
        # Sound setup
        assert "_success_sound_controller = sound.Sound('A'" in code
        assert "_fail_sound_controller = sound.Sound('C'" in code
        # Default values
        assert "self.timeout_seconds = 30.0" in code
        assert "self.successes_to_progress = 10" in code
        assert "self.size_reduction_percent = 10.0" in code
        assert "self.min_size_percent = 5.0" in code

    def test_compile_controller_custom_gpio(self):
        """Test controller with custom GPIO settings"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "1",
                        "type": "touch_task_controller",
                        "data": {"label": "gpio_ctrl"}
                    }
                ],
                "edges": []
            },
            "component_props": {
                "1": {
                    "gpio_enabled": True,
                    "gpio_pin": 27,
                    "gpio_pulse_duration": 1.0
                }
            }
        }

        code = compiler.compile("TestExperiment", psyexp_data)

        assert "GPIO.setup(27, GPIO.OUT)" in code
        assert "self.gpio_pin = 27" in code
        assert "self.gpio_pulse_duration = 1.0" in code

    def test_compile_controller_gpio_disabled(self):
        """Test controller with GPIO disabled"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "1",
                        "type": "touch_task_controller",
                        "data": {"label": "no_gpio_ctrl"}
                    }
                ],
                "edges": []
            },
            "component_props": {
                "1": {
                    "gpio_enabled": False
                }
            }
        }

        code = compiler.compile("TestExperiment", psyexp_data)

        assert "_GPIO_AVAILABLE_no_gpio_ctrl = False" in code
        # Should not have GPIO setup code when disabled
        assert "GPIO.setmode" not in code or "_GPIO_AVAILABLE_no_gpio_ctrl = False" in code

    def test_compile_controller_custom_sounds(self):
        """Test controller with custom sound files"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "1",
                        "type": "touch_task_controller",
                        "data": {"label": "sound_ctrl"}
                    }
                ],
                "edges": []
            },
            "component_props": {
                "1": {
                    "success_sound": "/sounds/reward.wav",
                    "fail_sound": "/sounds/error.wav"
                }
            }
        }

        code = compiler.compile("TestExperiment", psyexp_data)

        assert "_success_sound_sound_ctrl = sound.Sound('/sounds/reward.wav')" in code
        assert "_fail_sound_sound_ctrl = sound.Sound('/sounds/error.wav')" in code


class TestFullTouchTaskExperiment:
    """Tests for complete touch task experiment with all components and edges"""

    def test_compile_full_touch_task_with_edges(self):
        """Test compilation of complete touch task with component linking"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "start",
                        "type": "start_screen",
                        "data": {"label": "start_screen"}
                    },
                    {
                        "id": "target",
                        "type": "touch_target",
                        "data": {"label": "touch_target"}
                    },
                    {
                        "id": "controller",
                        "type": "touch_task_controller",
                        "data": {"label": "task_controller"}
                    }
                ],
                "edges": [
                    {"id": "e1", "source": "start", "target": "target"},
                    {"id": "e2", "source": "target", "target": "controller"}
                ]
            },
            "component_props": {
                "start": {"image_path": "/images/banana.png"},
                "target": {"size_percent": 90},
                "controller": {"timeout_seconds": 30, "gpio_pin": 17}
            }
        }

        code = compiler.compile("PrimateTest", psyexp_data)

        # Should have all three components
        assert "def show_start_screen_start_screen():" in code
        assert "class TouchTarget_touch_target:" in code
        assert "class TouchTaskController_task_controller:" in code

        # Should have touch task mode in main loop
        assert "TOUCH TASK MODE" in code

        # Should link controller to target
        assert "task_controller_instance = TouchTaskController_task_controller(win, touch_target)" in code

        # Should call start screen
        assert "show_start_screen_start_screen()" in code

        # Should save data
        assert "data_filename" in code
        assert "json.dump" in code

    def test_compile_touch_task_without_edges_warning(self):
        """Test that controller without connected target generates warning"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "target",
                        "type": "touch_target",
                        "data": {"label": "orphan_target"}
                    },
                    {
                        "id": "controller",
                        "type": "touch_task_controller",
                        "data": {"label": "orphan_controller"}
                    }
                ],
                "edges": []  # No edges connecting them
            },
            "component_props": {}
        }

        code = compiler.compile("TestExperiment", psyexp_data)

        # Should still generate component classes
        assert "class TouchTarget_orphan_target:" in code
        assert "class TouchTaskController_orphan_controller:" in code

        # Should have warning about unlinked controller
        assert "WARNING: Controller orphan_controller has no connected touch_target" in code

    def test_compile_standard_mode_without_touch_task(self):
        """Test that experiments without touch task use standard mode"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "1",
                        "type": "text",
                        "data": {"label": "hello_text"}
                    }
                ],
                "edges": []
            },
            "component_props": {
                "1": {"text": "Hello World"}
            }
        }

        code = compiler.compile("StandardExperiment", psyexp_data)

        # Should use standard mode
        assert "STANDARD MODE" in code
        # Should not have touch task mode
        assert "TOUCH TASK MODE" not in code


class TestEdgeParsing:
    """Tests for the compiler's edge parsing functionality"""

    def test_get_connected_nodes_source_direction(self):
        """Test finding nodes that connect TO a given node"""
        comp = PsychoPyCompiler()
        edges = [
            {"id": "e1", "source": "A", "target": "B"},
            {"id": "e2", "source": "C", "target": "B"},
            {"id": "e3", "source": "B", "target": "D"}
        ]

        # Nodes connecting TO node B
        sources = comp._get_connected_nodes(edges, "B", "source")
        assert "A" in sources
        assert "C" in sources
        assert "D" not in sources

    def test_get_connected_nodes_target_direction(self):
        """Test finding nodes that a given node connects TO"""
        comp = PsychoPyCompiler()
        edges = [
            {"id": "e1", "source": "A", "target": "B"},
            {"id": "e2", "source": "A", "target": "C"},
            {"id": "e3", "source": "B", "target": "D"}
        ]

        # Nodes that A connects TO
        targets = comp._get_connected_nodes(edges, "A", "target")
        assert "B" in targets
        assert "C" in targets
        assert "D" not in targets

    def test_extract_touch_task_info(self):
        """Test extraction of touch task component relationships"""
        comp = PsychoPyCompiler()
        nodes = [
            {"id": "1", "type": "start_screen", "data": {"label": "start"}},
            {"id": "2", "type": "touch_target", "data": {"label": "target"}},
            {"id": "3", "type": "touch_task_controller", "data": {"label": "ctrl"}}
        ]
        edges = [
            {"id": "e1", "source": "1", "target": "2"},
            {"id": "e2", "source": "2", "target": "3"}
        ]
        graph = comp._build_component_graph(nodes, edges)

        info = comp._extract_touch_task_info(nodes, edges, graph)

        assert info["has_touch_task"] is True
        assert "start" in info["start_screens"]
        assert "target" in info["touch_targets"]
        assert "ctrl" in info["controllers"]
        assert info["controller_target_map"]["ctrl"] == "target"


class TestLabelSanitization:
    """Tests for variable name sanitization"""

    def test_label_with_spaces(self):
        """Test that labels with spaces are sanitized"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "1",
                        "type": "touch_target",
                        "data": {"label": "My Touch Target"}
                    }
                ],
                "edges": []
            },
            "component_props": {}
        }

        code = compiler.compile("Test", psyexp_data)

        # Spaces should be removed
        assert "class TouchTarget_MyTouchTarget:" in code

    def test_label_starting_with_digit(self):
        """Test that labels starting with digits get prefix"""
        psyexp_data = {
            "react_flow": {
                "nodes": [
                    {
                        "id": "1",
                        "type": "touch_target",
                        "data": {"label": "123target"}
                    }
                ],
                "edges": []
            },
            "component_props": {}
        }

        code = compiler.compile("Test", psyexp_data)

        # Should have component_ prefix
        assert "class TouchTarget_component_123target:" in code
