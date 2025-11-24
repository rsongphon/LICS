from datetime import datetime
from typing import List, Optional
from uuid import UUID

from sqlmodel import Session, select

from app.models.experiment_deployment import ExperimentDeployment, DeploymentStatus

def create_deployment(
    session: Session, 
    experiment_id: UUID, 
    device_id: UUID
) -> ExperimentDeployment:
    db_obj = ExperimentDeployment(
        experiment_id=experiment_id,
        device_id=device_id,
        status=DeploymentStatus.PENDING
    )
    session.add(db_obj)
    session.commit()
    session.refresh(db_obj)
    return db_obj

def get_deployment(session: Session, deployment_id: UUID) -> Optional[ExperimentDeployment]:
    return session.get(ExperimentDeployment, deployment_id)

def get_deployments(
    session: Session, skip: int = 0, limit: int = 100
) -> List[ExperimentDeployment]:
    statement = select(ExperimentDeployment).offset(skip).limit(limit)
    return session.exec(statement).all()

def update_deployment_status(
    session: Session, 
    deployment_id: UUID, 
    status: DeploymentStatus,
    error_log: Optional[str] = None
) -> Optional[ExperimentDeployment]:
    deployment = get_deployment(session, deployment_id)
    if not deployment:
        return None
    
    deployment.status = status
    if error_log:
        deployment.error_log = error_log
        
    # Update timestamps based on status
    if status == DeploymentStatus.RUNNING:
        deployment.started_at = datetime.utcnow()
    elif status in [DeploymentStatus.COMPLETED, DeploymentStatus.FAILED]:
        deployment.completed_at = datetime.utcnow()
        
    session.add(deployment)
    session.commit()
    session.refresh(deployment)
    return deployment
