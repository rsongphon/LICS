import secrets
import uuid
from datetime import datetime, timedelta
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app import crud
from app.api import deps
from app.core import security
from app.core.config import settings
from app.models import User, Token, Device
from app.schemas.device import (
    DeviceCreate,
    DevicePublic,
    DeviceRegister,
    DevicesPublic,
    DeviceUpdate,
    DeviceRegisterResponse,
    DeviceAuth,
)

router = APIRouter()


@router.get("/", response_model=DevicesPublic)
def read_devices(
    session: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve devices.
    """
    devices = crud.get_devices(session=session, skip=skip, limit=limit)
    count = len(devices)
    return DevicesPublic(data=devices, count=count)


@router.post("/register", response_model=DeviceRegisterResponse)
def register_device(
    *,
    session: Session = Depends(deps.get_db),
    device_in: DeviceRegister,
) -> Any:
    """
    Register a new device.
    """
    # Check if device exists
    device = crud.get_device_by_device_id(session=session, device_id=device_in.device_id)
    if device:
        raise HTTPException(status_code=400, detail="Device already registered")
    
    # Generate API Key
    api_key = secrets.token_urlsafe(32)
    api_key_hash = security.get_password_hash(api_key)
    
    # Create device
    device = Device.model_validate(device_in, update={"device_api_key_hash": api_key_hash})
    session.add(device)
    session.commit()
    session.refresh(device)
    
    # Return device with plaintext key
    response_data = device.model_dump()
    response_data["device_api_key"] = api_key
    response = DeviceRegisterResponse.model_validate(response_data)
    return response


@router.post("/auth", response_model=Token)
def auth_device(
    *,
    session: Session = Depends(deps.get_db),
    device_auth: DeviceAuth,
) -> Any:
    """
    Authenticate a device and return a JWT.
    """
    device = crud.get_device_by_device_id(session=session, device_id=device_auth.device_id)
    if not device:
        raise HTTPException(status_code=400, detail="Incorrect device ID or API key")
    
    if not device.device_api_key_hash or not security.verify_password(device_auth.device_api_key, device.device_api_key_hash):
        raise HTTPException(status_code=400, detail="Incorrect device ID or API key")
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return Token(
        access_token=security.create_access_token(
            device.id, expires_delta=access_token_expires
        ),
        token_type="bearer",
    )


@router.put("/heartbeat", response_model=Any)
def heartbeat(
    *,
    session: Session = Depends(deps.get_db),
    current_device: Device = Depends(deps.get_current_device),
) -> Any:
    """
    Update device heartbeat.
    """
    current_device.last_seen = datetime.utcnow()
    current_device.status = "online"
    session.add(current_device)
    session.commit()
    session.refresh(current_device)
    return {"status": "ok"}


@router.get("/{id}", response_model=DevicePublic)
def read_device(
    *,
    session: Session = Depends(deps.get_db),
    id: uuid.UUID,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get device by ID.
    """
    device = crud.get_device(session=session, device_id=id)
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    return device


@router.put("/{id}", response_model=DevicePublic)
def update_device(
    *,
    session: Session = Depends(deps.get_db),
    id: uuid.UUID,
    device_in: DeviceUpdate,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a device.
    """
    device = crud.get_device(session=session, device_id=id)
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    # Only superusers should update devices? Or any user?
    # Let's assume any active user for now, or restrict to superuser.
    # Plan doesn't specify strict permissions for update, but usually admin.
    if not current_user.is_superuser:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    
    device = crud.update_device(
        session=session, db_device=device, device_in=device_in
    )
    return device


@router.delete("/{id}", response_model=DevicePublic)
def delete_device(
    *,
    session: Session = Depends(deps.get_db),
    id: uuid.UUID,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a device.
    """
    device = crud.get_device(session=session, device_id=id)
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    if not current_user.is_superuser:
        raise HTTPException(status_code=400, detail="Not enough permissions")
    device = crud.delete_device(session=session, db_device=device)
    return device
