import sys
import os
from pathlib import Path
import json
from typing import Dict, Any, List, Optional

# Add reference_repos/psychopy to sys.path to allow importing psychopy
# This assumes the backend is running from LICS/backend
# and the repo is at LICS/reference_repos/psychopy
BASE_DIR = Path(__file__).resolve().parent.parent.parent
PSYCHOPY_REPO = BASE_DIR / "reference_repos" / "psychopy"

if str(PSYCHOPY_REPO) not in sys.path:
    sys.path.insert(0, str(PSYCHOPY_REPO))

try:
    from psychopy.experiment import Experiment
    from psychopy.experiment.routines import Routine
    from psychopy.experiment.components import getInitVals
    from psychopy.experiment.loops import LoopInitiator, LoopTerminator
except ImportError as e:
    print(f"Warning: Could not import psychopy from {PSYCHOPY_REPO}. Error: {e}")
    Experiment = None
    Routine = None

class PsychoPyWrapper:
    """
    Singleton wrapper to manage the active PsychoPy Experiment object.
    """
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(PsychoPyWrapper, cls).__new__(cls)
            cls._instance.exp = None
            if Experiment:
                cls._instance.new_experiment()
        return cls._instance

    def new_experiment(self):
        """Create a new empty experiment."""
        if Experiment:
            self.exp = Experiment()
            # Default settings
            self.exp.prefsBuilder['unclutteredNamespace'] = True
            
            # Create default 'trial' routine
            self.add_routine('trial')
            self.insert_routine_to_flow('trial', 0)

    def load_experiment(self, filename: str):
        """Load an experiment from a .psyexp file."""
        if Experiment:
            self.exp = Experiment()
            self.exp.loadFromXML(filename)

    def save_experiment(self, filename: str):
        """Save the current experiment to a .psyexp file."""
        if self.exp:
            self.exp.saveToXML(filename)

    def get_experiment_json(self) -> Dict[str, Any]:
        """
        Serialize the current experiment to JSON for the frontend.
        """
        if not self.exp:
            return {}

        return {
            "metadata": {
                "name": self.exp.settings.params['expName'].val,
                "version": self.exp.settings.params['expVersion'].val,
            },
            "flow": self._serialize_flow(),
            "routines": self._serialize_routines(),
        }

    def _serialize_flow(self) -> List[Dict[str, Any]]:
        """Serialize the experiment flow."""
        flow_list = []
        if not self.exp:
            return flow_list

        for entry in self.exp.flow:
            item = {
                "type": entry.getType(),
            }
            
            if entry.getType() == 'Routine':
                item["name"] = entry.params['name'].val
                item["id"] = entry.params['name'].val # Use name as ID for now
            elif entry.getType() == 'LoopInitiator':
                item["name"] = entry.loop.params['name'].val
                item["loopType"] = entry.loop.getType()
                item["id"] = entry.loop.params['name'].val
            elif entry.getType() == 'LoopTerminator':
                item["name"] = entry.loop.params['name'].val
                item["id"] = entry.loop.params['name'].val + "_end"
            
            flow_list.append(item)
        return flow_list

    def _serialize_routines(self) -> Dict[str, Any]:
        """Serialize all routines and their components."""
        routines_dict = {}
        if not self.exp:
            return routines_dict

        for name, routine in self.exp.routines.items():
            routines_dict[name] = {
                "name": name,
                "components": self._serialize_components(routine)
            }
        return routines_dict

    def _serialize_components(self, routine) -> List[Dict[str, Any]]:
        """Serialize components within a routine."""
        components_list = []
        for comp in routine:
            # Skip the RoutineSettingsComponent which is hidden in UI usually
            if comp.type == 'RoutineSettings':
                continue
                
            comp_data = {
                "type": comp.type,
                "name": comp.params['name'].val,
                "params": {}
            }
            
            # Serialize parameters
            for param_name, param in comp.params.items():
                # Handle different param types
                val = param.val
                # Convert to string if it's a complex object, or keep as is if JSON serializable
                # PsychoPy params have .val, .valType, .updates
                comp_data["params"][param_name] = {
                    "val": val,
                    "valType": param.valType,
                    "updates": getattr(param, 'updates', None)
                }
            
            components_list.append(comp_data)
        return components_list

    # --- Manipulation Methods ---

    def add_routine(self, name: str):
        """Add a new routine to the experiment."""
        if not self.exp:
            return
        if name in self.exp.routines:
            raise ValueError(f"Routine '{name}' already exists.")
        
        new_routine = Routine(name=name, exp=self.exp)
        self.exp.routines[name] = new_routine
        # Note: This doesn't add it to the flow, just to the available routines.

    def insert_routine_to_flow(self, routine_name: str, index: int):
        """Insert a routine into the flow at a specific index."""
        if not self.exp:
            return
        if routine_name not in self.exp.routines:
            raise ValueError(f"Routine '{routine_name}' not found.")
        
        routine = self.exp.routines[routine_name]
        self.exp.flow.addRoutine(routine, index)

    def add_component(self, routine_name: str, component_type: str, component_name: str):
        """Add a component to a routine."""
        if not self.exp:
            return
        if routine_name not in self.exp.routines:
            raise ValueError(f"Routine '{routine_name}' not found.")
        
        routine = self.exp.routines[routine_name]
        
        # We need to instantiate the component class based on type
        # This requires mapping type string to class
        from psychopy.experiment import components
        # This is a bit complex as we need to find the class
        # For now, let's try to find it in the components module
        
        # Helper to find component class
        from psychopy.experiment import components
        
        # Get all available components
        all_components = components.getAllComponents()
        
        # Try to find the component class
        # Frontend sends e.g. "Text", backend expects "TextComponent"
        comp_class_name = f"{component_type}Component"
        comp_class = all_components.get(comp_class_name)
        
        if not comp_class:
             # Try exact match just in case
             comp_class = all_components.get(component_type)
             
        if not comp_class:
             raise ValueError(f"Component type '{component_type}' not found. Available: {list(all_components.keys())}")

        new_comp = comp_class(self.exp, parentName=routine_name, name=component_name)
        routine.addComponent(new_comp)

    def update_param(self, routine_name: str, component_name: str, param_name: str, value: Any):
        """Update a parameter of a component."""
        if not self.exp:
            return
        
        routine = self.exp.routines.get(routine_name)
        if not routine:
            raise ValueError(f"Routine '{routine_name}' not found.")
            
        comp = routine.getComponentFromName(component_name)
        if not comp:
            # Debug: print available components
            available = [c.params['name'].val for c in routine]
            print(f"Component '{component_name}' not found. Available in '{routine_name}': {available}")
            raise ValueError(f"Component '{component_name}' not found in routine '{routine_name}'. Available: {available}")
            
        if param_name in comp.params:
            param = comp.params[param_name]
            
            # Type conversion based on valType
            if param.valType == 'num':
                try:
                    # Try to convert to float or int
                    if isinstance(value, str):
                        if '.' in value:
                            value = float(value)
                        else:
                            value = int(value)
                except ValueError:
                    # Keep as string if conversion fails (might be a variable name)
                    pass
            elif param.valType == 'bool':
                 if isinstance(value, str):
                     value = value.lower() == 'true'
            
            param.val = value
        else:
            raise ValueError(f"Parameter '{param_name}' not found in component '{component_name}'.")

    def compile_experiment(self, target: str = "PsychoPy") -> str:
        """Compile the experiment to Python or JS code."""
        if not self.exp:
            return ""
        
        import copy
        
        # If compiling to JS, we need to sanitize some Python-specific settings
        # that don't translate automatically to JS.
        if target == "PsychoJS":
            # Work on a copy to avoid affecting the active experiment state
            exp_copy = copy.deepcopy(self.exp)
            
            # 1. Sanitize 'Experiment info'
            # Remove Python f-strings like f'{randint(...)}'
            if 'Experiment info' in exp_copy.settings.params:
                # Use simple empty string for participant in JS
                # TODO: Implement JS equivalent for random ID if needed
                exp_copy.settings.params['Experiment info'].val = "{'participant': '', 'session': '001'}"
                
            # 2. Sanitize 'Data filename'
            # Remove Python string formatting like u'data/%s_%s_%s' % (...)
            if 'Data filename' in exp_copy.settings.params:
                # Use JS template literal or concatenation
                # expInfo['date'] is set in JS updateInfo()
                exp_copy.settings.params['Data filename'].val = "'data/' + expInfo['participant'] + '_' + expName + '_' + expInfo['date']"
            
            script = exp_copy.writeScript(target=target)
        else:
            script = self.exp.writeScript(target=target)
            
        return str(script)

    def prepare_local_run(self, output_dir: Path):
        """
        Prepare the experiment for local running in a browser.
        Generates JS code, index.html, and downloads PsychoJS libraries.
        """
        if not self.exp:
            raise ValueError("No experiment loaded.")

        # Ensure output directory exists
        output_dir.mkdir(parents=True, exist_ok=True)

        # 1. Set expPath to trigger index.html generation in writeScript
        # We work on a copy to avoid side effects on the main experiment object
        import copy
        exp_copy = copy.deepcopy(self.exp)
        
        # Sanitize settings for JS (same as in compile_experiment)
        if 'Experiment info' in exp_copy.settings.params:
            exp_copy.settings.params['Experiment info'].val = "{'participant': '', 'session': '001'}"
        if 'Data filename' in exp_copy.settings.params:
            exp_copy.settings.params['Data filename'].val = "'data/' + expInfo['participant'] + '_' + expName + '_' + expInfo['date']"

        # Ensure expName is not empty
        if not exp_copy.settings.params['expName'].val:
            exp_copy.settings.params['expName'].val = "experiment"

        # Sanitize all component parameters for JS
        # Sanitize all component parameters for JS
        for routine in exp_copy.routines.values():
            for comp in routine:
                # Special handling for RoutineSettingsComponent
                # Check for both possible type names just in case
                if comp.type in ['RoutineSettings', 'RoutineSettingsComponent']:
                    if 'stopVal' in comp.params:
                        val = comp.params['stopVal'].val
                        if val is None or val == "None" or val == "":
                            comp.params['stopVal'].val = "undefined"

                for param_name, param in comp.params.items():
                    # Convert Python booleans to JS string booleans
                    if param.val is True or param.val == "True":
                        param.val = "true"
                    elif param.val is False or param.val == "False":
                        param.val = "false"

        # Force Use version to 2024.1.0 to match the downloaded library
        if 'Use version' in exp_copy.settings.params:
            exp_copy.settings.params['Use version'].val = "2024.1.0"

        # Set the path where the JS file will be written
        # This is crucial because writeInitCodeJS uses this path to determine where to write index.html
        js_path = output_dir / f"{exp_copy.settings.params['expName'].val}.js"
        
        # 2. Generate JS script (this also generates index.html as a side effect)
        # We use modular=True which is the default for PsychoJS
        # IMPORTANT: We MUST pass js_path to writeScript, otherwise it sets exp.expPath to None
        # and index.html is not generated.
        script = exp_copy.writeScript(expPath=str(js_path), target="PsychoJS")
        
        # Write the generated script to file
        with open(js_path, "w", encoding="utf-8") as f:
            f.write(str(script))
            
        # Write legacy browser script (required by index.html template)
        legacy_js_path = output_dir / f"{exp_copy.settings.params['expName'].val}-legacy-browsers.js"
        legacy_script = exp_copy.writeScript(expPath=str(legacy_js_path), target="PsychoJS", modular=False)
        with open(legacy_js_path, "w", encoding="utf-8") as f:
            f.write(str(legacy_script))

        # 3. Download PsychoJS libraries
        # We can try to import the tool from psychopy, or implement a simple version here
        self._download_psychojs_fallback(output_dir)
            
    def _download_psychojs_fallback(self, output_dir: Path):
        """Fallback method to download PsychoJS libraries if psychopy tool fails."""
        import requests
        from psychopy import __version__ as currentVersion
        
        # Use a stable version that is known to exist on lib.pavlovia.org
        # currentVersion might be a dev version (e.g. 2026.1.0) which doesn't exist yet
        ver = "2024.1.0" 
        
        lib_path = output_dir / "lib"
        lib_path.mkdir(parents=True, exist_ok=True)
        
        extensions = ['css', 'iife.js', 'iife.js.map', 'js', 'js.LEGAL.txt', 'js.map']
        for ext in extensions:
            filename = f"psychojs-{ver}.{ext}"
            file_path = lib_path / filename
            if file_path.exists():
                continue
                
            url = f"https://lib.pavlovia.org/{filename}"
            try:
                response = requests.get(url)
                if response.status_code == 200:
                    with open(file_path, "wb") as f:
                        f.write(response.content)
                else:
                    print(f"Failed to download {url}: {response.status_code}")
            except Exception as e:
                print(f"Error downloading {url}: {e}")


# Global instance
wrapper = PsychoPyWrapper()
