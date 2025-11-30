import os
import sys
from enum import Enum
from jinja2 import Environment, FileSystemLoader
from typing import Dict, Any, List, Optional, Union

# Add templates/shared to Python path for imports
templates_dir = os.path.join(os.path.dirname(__file__), 'templates')
shared_dir = os.path.join(templates_dir, 'shared')
if shared_dir not in sys.path:
    sys.path.insert(0, shared_dir)

from language_filters import register_filters


class CompilationTarget(str, Enum):
    """Compilation target for experiment code generation."""
    PYTHON = "python"
    JAVASCRIPT = "javascript"


class ExperimentCompiler:
    """
    Multi-target experiment compiler.

    Compiles experiment definitions from React Flow builder state into
    executable code for different targets (Python/PsychoPy or JavaScript/PsychoJS).
    """

    def __init__(self, target: CompilationTarget = CompilationTarget.PYTHON):
        """
        Initialize compiler for specified target.

        Args:
            target: Compilation target (PYTHON or JAVASCRIPT)
        """
        self.target = target
        self.template_base_dir = os.path.join(os.path.dirname(__file__), 'templates')
        self.template_dir = self._get_template_dir()
        self.env = self._create_jinja_env()

    def _get_template_dir(self) -> str:
        """Get template directory path for current target."""
        if self.target == CompilationTarget.PYTHON:
            return os.path.join(self.template_base_dir, 'python')
        elif self.target == CompilationTarget.JAVASCRIPT:
            return os.path.join(self.template_base_dir, 'javascript')
        else:
            raise ValueError(f"Unknown compilation target: {self.target}")

    def _create_jinja_env(self) -> Environment:
        """Create and configure Jinja2 environment with appropriate filters."""
        env = Environment(loader=FileSystemLoader(self.template_dir))

        # Register Python literal filter (for Python target)
        def to_python_literal(value):
            if value is None:
                return 'None'
            if isinstance(value, bool):
                return 'True' if value else 'False'
            return repr(value)

        env.filters['python_val'] = to_python_literal

        # Register JavaScript/language conversion filters
        register_filters(env)

        return env

    def _get_connected_nodes(self, edges: List[Dict], node_id: str, direction: str = 'source') -> List[str]:
        """
        Find nodes connected to a given node via edges.

        Args:
            edges: List of edge objects with 'source' and 'target' fields
            node_id: The node ID to find connections for
            direction: 'source' to find nodes that connect TO this node,
                      'target' to find nodes this node connects TO

        Returns:
            List of connected node IDs
        """
        connected = []
        for edge in edges:
            if direction == 'source' and edge.get('target') == node_id:
                connected.append(edge.get('source'))
            elif direction == 'target' and edge.get('source') == node_id:
                connected.append(edge.get('target'))
        return connected

    def _find_node_by_id(self, nodes: List[Dict], node_id: str) -> Optional[Dict]:
        """Find a node by its ID"""
        for node in nodes:
            if node.get('id') == node_id:
                return node
        return None

    def _build_component_graph(self, nodes: List[Dict], edges: List[Dict]) -> Dict:
        """
        Build a graph of component relationships from edges.
        Returns dict mapping node IDs to their connections.
        """
        graph = {}
        for node in nodes:
            node_id = node.get('id')
            graph[node_id] = {
                'node': node,
                'sources': self._get_connected_nodes(edges, node_id, 'source'),
                'targets': self._get_connected_nodes(edges, node_id, 'target')
            }
        return graph

    def compile(self, experiment_name: str, psyexp_data: Dict[str, Any]) -> Union[str, Dict[str, str]]:
        """
        Compile experiment data into executable code.

        Args:
            experiment_name: Name of the experiment
            psyexp_data: Experiment definition from React Flow builder

        Returns:
            For PYTHON target: str (Python script)
            For JAVASCRIPT target: dict with 'html' and 'js' keys
        """
        # Extract nodes and edges
        nodes = psyexp_data.get('react_flow', {}).get('nodes', [])
        edges = psyexp_data.get('react_flow', {}).get('edges', [])
        
        # Extract component properties
        # Properties can be in:
        # 1. psyexp_data.component_props[id].properties (nested)
        # 2. psyexp_data.component_props[id] (direct)
        # 3. node.data.properties (nested)
        # 4. node.data (direct)
        component_props_raw = psyexp_data.get('component_props', {})
        
        if component_props_raw:
            # component_props exists, but check if properties are nested
            component_props = {}
            for node_id, props in component_props_raw.items():
                if isinstance(props, dict) and 'properties' in props:
                    # Unwrap nested properties
                    component_props[node_id] = props['properties']
                else:
                    component_props[node_id] = props
        else:
            # Build component_props from node data
            component_props = {}
            for node in nodes:
                node_id = node.get('id')
                node_data = node.get('data', {})
                
                # Check if properties are nested under 'properties' key
                if 'properties' in node_data:
                    component_props[node_id] = node_data['properties']
                elif node_data:
                    component_props[node_id] = node_data

        # Build component relationship graph
        component_graph = self._build_component_graph(nodes, edges)

        # Render all components
        components_code = []
        for node in nodes:
            node_id = node.get('id')
            props = component_props.get(node_id, {})
            code = self._render_component(node, props)
            if code:
                components_code.append(code)

        # Extract touch task info (for Python target)
        touch_task_info = self._extract_touch_task_info(nodes, edges, component_graph)

        # Generate code based on target
        if self.target == CompilationTarget.PYTHON:
            return self._generate_python(experiment_name, components_code, touch_task_info, nodes, edges, component_props)
        elif self.target == CompilationTarget.JAVASCRIPT:
            return self._generate_javascript(experiment_name, components_code, nodes, edges, component_props)
        else:
            raise ValueError(f"Unknown compilation target: {self.target}")

    def _render_component(self, node: Dict, props: Dict) -> str:
        """
        Render a single component using its template.

        Args:
            node: Node data from React Flow
            props: Component properties

        Returns:
            Rendered code string
        """
        node_type = node.get('type')
        node_id = node.get('id')

        # Ensure label exists and is safe
        if 'label' not in node.get('data', {}):
            node['data']['label'] = f"component_{node_id}"

        # Sanitize label to be valid variable name
        label = "".join(x for x in node['data']['label'] if x.isalnum() or x == "_")
        if not label or label[0].isdigit():
            label = f"component_{label}"
        node['data']['label'] = label

        try:
            # Determine file extension based on target
            ext = 'js.j2' if self.target == CompilationTarget.JAVASCRIPT else 'py.j2'

            # Map component types to template paths (without extension)
            template_map = {
                # Legacy components
                'text': 'components/text',
                'image': 'components/image',
                'gpio': 'components/gpio',
                'start_screen': 'components/start_screen',
                'touch_target': 'components/touch_target',
                'touch_task_controller': 'components/touch_task_controller',
                # Visual primitives
                'rect': 'visual/rect',
                'circle': 'visual/circle',
                'polygon': 'visual/polygon',
                'textstim': 'visual/textstim',
                'imagestim': 'visual/imagestim',
                # Input components
                'keyboard': 'input/keyboard',
                'mouse': 'input/mouse',
                # Audio components
                'sound': 'audio/sound',
                'tone': 'audio/tone',
                'microphone': 'audio/microphone',
                # Control flow
                'loop': 'control/loop',
                'routine': 'control/routine',
                'if': 'control/if',
                'code': 'control/code',
                'break': 'control/break',
            }

            template_base = template_map.get(node_type)
            if not template_base:
                print(f"Warning: No template found for component type '{node_type}' (node_id: {node_id})")
                return ""

            # Construct full template path with appropriate extension
            template_path = f"{template_base}.{ext}"

            tmpl = self.env.get_template(template_path)
            code = tmpl.render(node=node, props=props)
            return code

        except Exception as e:
            print(f"Error rendering component {node_id}: {e}")
            return ""

    def _generate_python(self, experiment_name: str, components_code: List[str], touch_task_info: Dict,
                         nodes: List[Dict], edges: List[Dict], component_props: Dict) -> str:
        """Generate Python/PsychoPy code."""
        # Group components into routines (now used for Python too)
        routines = self._group_components_into_routines(nodes, edges, component_props)
        
        main_template = self.env.get_template('experiment.py.j2')

        context = {
            'expName': experiment_name,
            'components_code': components_code, # Legacy, kept for compatibility if needed
            'routines': routines,
            'touch_task_info': touch_task_info,
        }

        return main_template.render(context)

    def _generate_javascript(self, experiment_name: str, components_code: List[str],
                             nodes: List[Dict], edges: List[Dict], component_props: Dict) -> Dict[str, str]:
        """
        Generate JavaScript/PsychoJS code.

        Returns:
            dict with 'html' and 'js' keys
        """
        from datetime import datetime

        # Group components into routines
        routines = self._group_components_into_routines(nodes, edges, component_props)

        # Extract resources (images, sounds) from components
        resources = self._extract_resources(nodes, component_props)

        # Prepare template context
        context = {
            'expName': experiment_name,
            'timestamp': datetime.now().isoformat(),
            'components_code': components_code,
            'routines': routines,
            'resources': resources,
        }

        # Render JavaScript template
        js_template = self.env.get_template('experiment.js.j2')
        js_content = js_template.render(context)

        # Add JS content to context for HTML embedding
        context['js_content'] = js_content

        # Render HTML template
        html_template = self.env.get_template('experiment.html.j2')
        html_content = html_template.render(context)

        return {
            'html': html_content,
            'js': js_content
        }

    def _parse_component_code(self, code: str) -> Dict[str, str]:
        """
        Parse component code into init/frame/end sections.
        Supports both JavaScript (//) and Python (#) comment markers.

        Markers:
        INIT CODE: // ===== INIT CODE =====  or  # ===== INIT CODE =====
        FRAME CODE: // ===== FRAME CODE =====  or  # ===== FRAME CODE =====
        END CODE: // ===== END CODE =====  or  # ===== END CODE =====
        
        Returns dict with 'init_code', 'frame_code', 'end_code' keys.
        """
        sections = {
            'init_code': '',
            'frame_code': '',
            'end_code': ''
        }

        if not code:
            return sections

        # Split by lines
        lines = code.split('\n')
        current_section = None
        section_lines = {'init': [], 'frame': [], 'end': []}

        for line in lines:
            # Check for section markers
            if '===== INIT CODE =====' in line:
                current_section = 'init'
                continue  # Skip the marker line itself
            elif '===== FRAME CODE =====' in line:
                current_section = 'frame'
                continue
            elif '===== END CODE =====' in line:
                current_section = 'end'
                continue

            # Add line to current section
            if current_section:
                section_lines[current_section].append(line)
            elif not current_section and line.strip():
                 # If content appears before any marker, assume it's init code (backward compatibility)
                 # But only if we haven't seen any markers yet. 
                 # If the template has NO markers, this puts everything in 'init' which might be wrong 
                 # for new templates, but correct for old ones that were just one block.
                 # However, for the new structured templates, we expect markers.
                 # Let's default to 'init' if no markers found at all, but if we are in a structured file
                 # we should be careful. 
                 # For now, let's append to 'init' if no section set.
                 section_lines['init'].append(line)

        # Join lines for each section, preserving empty lines
        sections['init_code'] = '\n'.join(section_lines['init']).strip()
        sections['frame_code'] = '\n'.join(section_lines['frame']).strip()
        sections['end_code'] = '\n'.join(section_lines['end']).strip()

        return sections

    def _group_components_into_routines(self, nodes: List[Dict], edges: List[Dict],
                                        component_props: Dict) -> List[Dict]:
        """
        Group components into routines.
        
        Returns:
            List of routine dicts with structure:
            [
                {
                    'name': 'trial',
                    'components': [
                        {
                            'name': 'component_label',
                            'type': 'textstim',
                            'init_code': '...',
                            'frame_code': '...',
                            'end_code': '...'
                        },
                        ...
                    ]
                },
                ...
            ]
        """
        # For Phase 2: Simple implementation - one routine
        if not nodes:
            return []

        # Check if there are explicit 'routine' components
        routine_nodes = [n for n in nodes if n.get('type') == 'routine']

        if routine_nodes:
            # TODO: Implement proper routine grouping (Phase 3+)
            # For now, just create one routine with all non-routine components
            pass

        # Default: Single 'trial' routine with all components
        components = []
        for node in nodes:
            node_id = node.get('id')
            node_type = node.get('type')

            # Skip control flow components for now (they need special handling)
            if node_type in ['routine', 'loop', 'if', 'code', 'break']:
                continue

            # Get component properties
            props = component_props.get(node_id, {})

            # Render the component template
            rendered_code = self._render_component(node, props)

            # Parse into sections
            sections = self._parse_component_code(rendered_code)

            # Sanitize label to be valid variable name (same logic as _render_component)
            label = node.get('data', {}).get('label', f"component_{node_id}")
            label = "".join(x for x in label if x.isalnum() or x == "_")
            if not label or label[0].isdigit():
                label = f"component_{label}"

            component_info = {
                'name': label,
                'type': node_type,
                'init_code': sections['init_code'] or f"# {label} initialization",
                'frame_code': sections['frame_code'] or f"# {label} frame update",
                'end_code': sections['end_code'] or f"# {label} cleanup",
            }
            components.append(component_info)

        if not components:
            # No renderable components
            return []

        return [
            {
                'name': 'trial',
                'components': components
            }
        ]

    def _extract_resources(self, nodes: List[Dict], component_props: Dict) -> List[Dict]:
        """
        Extract resource files (images, sounds) from component properties.

        Returns:
            List of resource dicts: [{'name': 'image1.png', 'path': '/api/experiments/123/resources/image1.png'}, ...]
        """
        resources = []

        for node in nodes:
            node_id = node.get('id')
            node_type = node.get('type')
            props = component_props.get(node_id, {})

            # Extract image resources
            if node_type in ['imagestim', 'image']:
                image_path = props.get('image') or props.get('image_path')
                if image_path:
                    import os
                    filename = os.path.basename(image_path)
                    resources.append({
                        'name': filename,
                        'path': image_path  # Will be converted to URL later
                    })

            # Extract sound resources
            if node_type in ['sound', 'microphone']:
                sound_path = props.get('sound') or props.get('sound_file')
                if sound_path:
                    import os
                    filename = os.path.basename(sound_path)
                    resources.append({
                        'name': filename,
                        'path': sound_path  # Will be converted to URL later
                    })

        return resources

    def _extract_touch_task_info(self, nodes: List[Dict], edges: List[Dict], component_graph: Dict) -> Dict:
        """
        Extract information about touch task components and their relationships.
        Used by the main template to generate appropriate main loop code.
        """
        info = {
            'has_touch_task': False,
            'start_screens': [],
            'touch_targets': [],
            'controllers': [],
            'controller_target_map': {}  # Maps controller label to target label
        }

        # Find all touch task components
        for node in nodes:
            node_type = node.get('type')
            label = node.get('data', {}).get('label', f"component_{node.get('id')}")

            if node_type == 'start_screen':
                info['start_screens'].append(label)
            elif node_type == 'touch_target':
                info['touch_targets'].append(label)
            elif node_type == 'touch_task_controller':
                info['controllers'].append(label)
                info['has_touch_task'] = True

                # Find connected touch_target via edges
                node_id = node.get('id')
                sources = component_graph.get(node_id, {}).get('sources', [])
                for source_id in sources:
                    source_node = self._find_node_by_id(nodes, source_id)
                    if source_node and source_node.get('type') == 'touch_target':
                        target_label = source_node.get('data', {}).get('label', f"component_{source_id}")
                        info['controller_target_map'][label] = target_label
                        break

        return info


# Create default compiler instance for backward compatibility
compiler = ExperimentCompiler(target=CompilationTarget.PYTHON)

# Backward compatibility: alias old name
PsychoPyCompiler = ExperimentCompiler
