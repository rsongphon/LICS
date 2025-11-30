from typing import Any, Dict, List
from pydantic import BaseModel
from fastapi import APIRouter, HTTPException, Body, Depends
from app.psychopy_wrapper import wrapper

router = APIRouter()

@router.get("/experiment", response_model=Dict[str, Any])
def get_experiment():
    """
    Get the current experiment state as JSON.
    """
    if not wrapper.exp:
        # If no experiment is loaded, create a new one for now
        wrapper.new_experiment()
    
    return wrapper.get_experiment_json()

@router.post("/experiment/new")
def new_experiment():
    """
    Create a new empty experiment.
    """
    wrapper.new_experiment()
    return wrapper.get_experiment_json()

@router.post("/routine")
def add_routine(name: str = Body(..., embed=True)):
    """
    Add a new routine to the experiment.
    """
    try:
        wrapper.add_routine(name)
        return wrapper.get_experiment_json()
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/flow/insert")
def insert_routine_to_flow(routine_name: str = Body(...), index: int = Body(...)):
    """
    Insert a routine into the flow at a specific index.
    """
    try:
        wrapper.insert_routine_to_flow(routine_name, index)
        return wrapper.get_experiment_json()
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/component")
def add_component(
    routine_name: str = Body(...),
    component_type: str = Body(...),
    component_name: str = Body(...)
):
    """
    Add a component to a routine.
    """
    try:
        wrapper.add_component(routine_name, component_type, component_name)
        return wrapper.get_experiment_json()
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/param")
def update_param(
    routine_name: str = Body(...),
    component_name: str = Body(...),
    param_name: str = Body(...),
    value: Any = Body(...)
):
    """
    Update a parameter of a component.
    """
    try:
        print(f"Updating param: routine={routine_name}, component={component_name}, param={param_name}, value={value}")
        wrapper.update_param(routine_name, component_name, param_name, value)
        return wrapper.get_experiment_json()
    except ValueError as e:
        print(f"Error updating param: {e}")
        raise HTTPException(status_code=400, detail=str(e))

class CompileRequest(BaseModel):
    target: str = "PsychoPy"

@router.post("/compile")
async def compile_experiment(request: CompileRequest):
    """
    Compile the experiment to Python or JS code.
    """
    try:
        code = wrapper.compile_experiment(target=request.target)
        return {"code": code}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
