import uuid
import enum
from datetime import datetime
from typing import TYPE_CHECKING, Optional

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from .experiment import Experiment
    from .device import Device

class DeploymentStatus(str, enum.Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"

class ExperimentDeploymentBase(SQLModel):
    experiment_id: uuid.UUID = Field(foreign_key="experiments.id", nullable=False)
    device_id: uuid.UUID = Field(foreign_key="devices.id", nullable=False)
    status: DeploymentStatus = Field(default=DeploymentStatus.PENDING)
    deployed_at: datetime = Field(default_factory=datetime.utcnow)
    started_at: datetime | None = None
    completed_at: datetime | None = None
    error_log: str | None = None

class ExperimentDeployment(ExperimentDeploymentBase, table=True):
    __tablename__ = "experiment_deployments"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)

    # Relationships
    experiment: "Experiment" = Relationship()
    device: "Device" = Relationship()
