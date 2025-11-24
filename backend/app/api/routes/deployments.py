from typing import Any
import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app import crud
from app.api import deps
from app.models import User
from app.models.experiment_deployment import ExperimentDeployment

router = APIRouter()

@router.get("/", response_model=list[ExperimentDeployment])
def read_deployments(
    session: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve deployments.
    """
    deployments = crud.get_deployments(session=session, skip=skip, limit=limit)
    return deployments

@router.get("/{id}", response_model=ExperimentDeployment)
def read_deployment(
    *,
    session: Session = Depends(deps.get_db),
    id: uuid.UUID,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get deployment by ID.
    """
    deployment = crud.get_deployment(session=session, deployment_id=id)
    if not deployment:
        raise HTTPException(status_code=404, detail="Deployment not found")
    return deployment
