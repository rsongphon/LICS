import os
from jinja2 import Environment, FileSystemLoader
from typing import Dict, Any, List, Optional

class PsychoPyCompiler:
    def __init__(self):
        template_dir = os.path.join(os.path.dirname(__file__), 'templates')
        self.env = Environment(loader=FileSystemLoader(template_dir))

        def to_python_literal(value):
            if value is None:
                return 'None'
            if isinstance(value, bool):
                return 'True' if value else 'False'
            return repr(value)

        self.env.filters['python_val'] = to_python_literal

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

    def compile(self, experiment_name: str, psyexp_data: Dict[str, Any]) -> str:
        """
        Compiles the experiment data into a Python script using Jinja2 templates.
        """
        main_template = self.env.get_template('experiment.py.j2')

        # Extract nodes and edges
        nodes = psyexp_data.get('react_flow', {}).get('nodes', [])
        edges = psyexp_data.get('react_flow', {}).get('edges', [])
        component_props = psyexp_data.get('component_props', {})

        # Build component relationship graph
        component_graph = self._build_component_graph(nodes, edges)

        # Process nodes to generate initialization code
        components_code = []
        for node in nodes:
            node_type = node.get('type')
            node_id = node.get('id')
            props = component_props.get(node_id, {})
            
            # Merge node data with props (props take precedence)
            # Also ensure label is safe variable name
            if 'label' not in node.get('data', {}):
                 node['data']['label'] = f"component_{node_id}"
            
            # Sanitize label to be valid python variable
            label = "".join(x for x in node['data']['label'] if x.isalnum() or x == "_")
            if not label or label[0].isdigit():
                label = f"component_{label}"
            node['data']['label'] = label

            try:
                if node_type == 'text':
                    tmpl = self.env.get_template('components/text.py.j2')
                    code = tmpl.render(node=node, props=props)
                    components_code.append(code)
                elif node_type == 'image':
                    tmpl = self.env.get_template('components/image.py.j2')
                    code = tmpl.render(node=node, props=props)
                    components_code.append(code)
                elif node_type == 'keyboard':
                    tmpl = self.env.get_template('components/keyboard.py.j2')
                    code = tmpl.render(node=node, props=props)
                    components_code.append(code)
                elif node_type == 'gpio':
                    tmpl = self.env.get_template('components/gpio.py.j2')
                    code = tmpl.render(node=node, props=props)
                    components_code.append(code)
                elif node_type == 'start_screen':
                    tmpl = self.env.get_template('components/start_screen.py.j2')
                    code = tmpl.render(node=node, props=props)
                    components_code.append(code)
                elif node_type == 'touch_target':
                    tmpl = self.env.get_template('components/touch_target.py.j2')
                    code = tmpl.render(node=node, props=props)
                    components_code.append(code)
                elif node_type == 'touch_task_controller':
                    tmpl = self.env.get_template('components/touch_task_controller.py.j2')
                    code = tmpl.render(node=node, props=props)
                    components_code.append(code)
            except Exception as e:
                print(f"Error rendering component {node_id}: {e}")
                continue

        # Detect touch task components and their relationships
        touch_task_info = self._extract_touch_task_info(nodes, edges, component_graph)

        context = {
            'expName': experiment_name,
            'components_code': components_code,
            'touch_task_info': touch_task_info,
        }

        return main_template.render(context)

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

compiler = PsychoPyCompiler()
