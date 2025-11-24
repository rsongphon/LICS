# LICS Edge Agent Guide

The LICS Edge Agent is a Python-based application designed to run on Raspberry Pi devices. It manages communication with the LICS backend, handles experiment deployment, and reports device status.

## Directory Structure

The edge agent code is located in the `edge/` directory:

- `agent.py`: Main application logic (Registration, Authentication, Heartbeat, MQTT).
- `setup.sh`: Installation script for Raspberry Pi.
- `requirements.txt`: Python dependencies.
- `config.ini.example`: Template configuration file.
- `Dockerfile`: Dockerfile for the Virtual Pi emulator.
- `mocks/`: Mock libraries (e.g., RPi.GPIO) for development.

## Features

1.  **Automatic Registration**:
    - On first run, the agent generates a UUID and registers with the backend `POST /api/v1/devices/register`.
    - It receives a secure API Key, which is saved to `config.ini`.

2.  **Authentication**:
    - The agent uses its Device ID and API Key to authenticate `POST /api/v1/devices/auth`.
    - It receives a short-lived JWT (JSON Web Token) for subsequent requests.
    - The token is automatically refreshed.

3.  **Heartbeat**:
    - The agent sends a heartbeat `PUT /api/v1/devices/heartbeat` every 30 seconds to indicate it is online.

4.  **MQTT Communication**:
    - Connects to the MQTT broker (default port 1883).
    - Publishes status updates to `devices/{device_id}/status`.
    - Subscribes to commands on `devices/{device_id}/command`.

## Installation on Raspberry Pi

1.  **Clone the repository** (or copy the `edge/` folder).
2.  **Run the setup script**:
    ```bash
    cd edge
    chmod +x setup.sh
    ./setup.sh
    ```
3.  **Configure**:
    - Edit `config.ini` (created by setup script) to point to your backend URL.
    ```ini
    [default]
    backend_url = http://<YOUR_BACKEND_IP>:8000
    mqtt_broker = <YOUR_BACKEND_IP>
    ```
4.  **Run**:
    ```bash
    python agent.py
    ```

## Development (Virtual Pi)

A `virtual-pi` service is included in `docker-compose.yml` to emulate the agent during development.

- **Start**: `docker-compose up -d virtual-pi`
- **Logs**: `docker-compose logs -f virtual-pi`
- **Rebuild**: `docker-compose build virtual-pi`

The Virtual Pi uses mock GPIO libraries to simulate hardware interactions.
