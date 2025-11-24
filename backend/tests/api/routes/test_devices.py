from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.config import settings
from tests.utils.device import create_random_device
from tests.utils.utils import random_lower_string


def test_create_device(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    # Test registration via register endpoint (open or admin?)
    # Our register endpoint is open but checks for duplicates.
    # Wait, register endpoint is POST /devices/register
    # And we also have POST /devices/ (not implemented? No, only register in router)
    # Ah, I didn't implement POST /devices/ in router, only /register.
    # Let's check the router implementation again.
    # I implemented /register.
    
    data = {"device_id": random_lower_string(), "name": "Foo"}
    response = client.post(
        f"{settings.API_V1_STR}/devices/register",
        json=data,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["device_id"] == data["device_id"]
    assert content["name"] == data["name"]
    assert "id" in content


def test_read_device(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    device = create_random_device(db)
    response = client.get(
        f"{settings.API_V1_STR}/devices/{device.id}",
        headers=superuser_token_headers,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["name"] == device.name
    assert content["id"] == str(device.id)


def test_delete_device(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    device = create_random_device(db)
    response = client.delete(
        f"{settings.API_V1_STR}/devices/{device.id}",
        headers=superuser_token_headers,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["id"] == str(device.id)


def test_register_device(client: TestClient, db: Session) -> None:
    # Test successful registration
    data = {
        "device_id": random_lower_string(),
        "name": "Test Device",
        "description": "Test Description",
        "capabilities": {"os": "linux"}
    }
    response = client.post(
        f"{settings.API_V1_STR}/devices/register",
        json=data,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["device_id"] == data["device_id"]
    assert "device_api_key" in content
    assert len(content["device_api_key"]) > 0

    # Test duplicate registration
    response = client.post(
        f"{settings.API_V1_STR}/devices/register",
        json=data,
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Device already registered"


def test_device_auth(client: TestClient, db: Session) -> None:
    # Register first
    device_id = random_lower_string()
    data = {
        "device_id": device_id,
        "name": "Auth Device",
    }
    reg_response = client.post(
        f"{settings.API_V1_STR}/devices/register",
        json=data,
    )
    api_key = reg_response.json()["device_api_key"]

    # Test successful auth
    auth_data = {
        "device_id": device_id,
        "device_api_key": api_key
    }
    response = client.post(
        f"{settings.API_V1_STR}/devices/auth",
        json=auth_data,
    )
    assert response.status_code == 200
    content = response.json()
    assert "access_token" in content
    assert content["token_type"] == "bearer"

    # Test invalid key
    auth_data["device_api_key"] = "wrong_key"
    response = client.post(
        f"{settings.API_V1_STR}/devices/auth",
        json=auth_data,
    )
    assert response.status_code == 400

    # Test invalid device_id
    auth_data["device_id"] = "wrong_id"
    auth_data["device_api_key"] = api_key
    response = client.post(
        f"{settings.API_V1_STR}/devices/auth",
        json=auth_data,
    )
    assert response.status_code == 400


def test_device_heartbeat(client: TestClient, db: Session) -> None:
    # Register and Auth
    device_id = random_lower_string()
    data = {"device_id": device_id, "name": "Heartbeat Device"}
    reg_response = client.post(f"{settings.API_V1_STR}/devices/register", json=data)
    api_key = reg_response.json()["device_api_key"]
    
    auth_response = client.post(
        f"{settings.API_V1_STR}/devices/auth",
        json={"device_id": device_id, "device_api_key": api_key}
    )
    token = auth_response.json()["access_token"]

    # Test Heartbeat
    response = client.put(
        f"{settings.API_V1_STR}/devices/heartbeat",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

    # Verify DB update (optional, but good for integration)
    # We can fetch the device and check last_seen, but that requires DB session access or another API call.
    # Let's use API call if available, or just trust the 200 OK for now.

