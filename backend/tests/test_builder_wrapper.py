import sys
import os
import json
from pathlib import Path

# Add backend to path
BACKEND_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BACKEND_DIR))

# Add psychopy to path (same logic as wrapper)
BASE_DIR = BACKEND_DIR.parent
PSYCHOPY_REPO = BASE_DIR / "reference_repos" / "psychopy"
if str(PSYCHOPY_REPO) not in sys.path:
    sys.path.insert(0, str(PSYCHOPY_REPO))

try:
    from app.psychopy_wrapper import wrapper
    print("Successfully imported wrapper")
except ImportError as e:
    print(f"Failed to import wrapper: {e}")
    sys.exit(1)

def test_wrapper():
    print("Creating new experiment...")
    wrapper.new_experiment()
    
    print("Adding routine 'trial'...")
    wrapper.add_routine("trial")
    
    print("Inserting 'trial' to flow...")
    wrapper.insert_routine_to_flow("trial", 0)
    
    print("Adding Text component...")
    # Note: Component type names might need adjustment based on what psychopy expects
    # 'Text' is usually 'Text' or 'TextStim'
    try:
        wrapper.add_component("trial", "Text", "myText")
        print("Component added.")
    except Exception as e:
        print(f"Failed to add component: {e}")
        # Try 'TextStim' just in case
        try:
            wrapper.add_component("trial", "TextStim", "myText")
            print("Component added with 'TextStim'.")
        except Exception as e2:
            print(f"Failed to add component with 'TextStim': {e2}")

    print("Getting JSON...")
    data = wrapper.get_experiment_json()
    print(json.dumps(data, indent=2))
    
    # Check if flow has items
    if len(data['flow']) > 0:
        print("Flow verification passed.")
    else:
        print("Flow verification failed: Flow is empty.")

    # Check if routines has items
    if 'trial' in data['routines']:
        print("Routine verification passed.")
        if len(data['routines']['trial']['components']) > 0:
            print("Component verification passed.")
        else:
            print("Component verification failed: No components in routine.")
    else:
        print("Routine verification failed: 'trial' not in routines.")

if __name__ == "__main__":
    test_wrapper()
