import sys
import os
from pathlib import Path

# Add backend to path
sys.path.append('/Users/beacon/LICS/backend')

from app.psychopy.compiler import ExperimentCompiler, CompilationTarget

def test_compiler():
    compiler = ExperimentCompiler()
    
    # Mock data
    nodes = [
        {
            'id': '1',
            'type': 'textstim',
            'data': {'label': 'myText'},
            'position': {'x': 0, 'y': 0}
        }
    ]
    edges = []
    component_props = {
        '1': {
            'text': 'Hello World',
            'duration': 2.0,
            'color': 'white'
        }
    }
    
    psyexp_data = {
        'react_flow': {
            'nodes': nodes,
            'edges': edges
        },
        'component_props': component_props
    }
    
    # Set target
    compiler = ExperimentCompiler(target=CompilationTarget.JAVASCRIPT)

    # Compile for JS
    print("Compiling for JavaScript...")
    try:
        result = compiler.compile(
            experiment_name="TestExp",
            psyexp_data=psyexp_data
        )
        code = result['js']
        
        print("\nGenerated JS Code Preview:\n")
        # Find RoutineBegin
        start_idx = code.find("function trialRoutineBegin")
        if start_idx != -1:
            print(code[start_idx:start_idx+1000] + "...\n")
        else:
            print("trialRoutineBegin not found")
        
        # Checks
        if "thisComponent.status = PsychoJS.Status.NOT_STARTED;" in code:
            print("[PASS] Status initialization found")
        else:
            print("[FAIL] Status initialization NOT found")
            
        if "frameDur = 1.0 / Math.round(expInfo['frameRate']);" in code:
            print("[PASS] frameDur calculation found")
        else:
            print("[FAIL] frameDur calculation NOT found")

        if "flowScheduler.add(trialRoutineBegin());" in code:
            print("[PASS] Routine invocation in scheduler found")
        else:
            print("[FAIL] Routine invocation in scheduler NOT found (missing parentheses?)")

        if "const { TrialHandler, MultiStairHandler } = data;" in code:
            print("[PASS] TrialHandler import found")
        else:
            print("[FAIL] TrialHandler import NOT found")

    except Exception as e:
        print(f"Compilation failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_compiler()
