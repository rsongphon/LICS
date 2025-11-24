# Verifying Phase 3: Edge Integration

This guide outlines the steps to verify the end-to-end flow of deploying an experiment to an edge device (or the Virtual Pi).

## Prerequisites

1.  **LICS Stack Running**: Ensure all services are up.
    ```bash
    docker-compose up -d
    ```
2.  **Virtual Pi Running**: Ensure the emulator is active.
    ```bash
    docker-compose up -d virtual-pi
    docker-compose logs -f virtual-pi
    ```

## Step 1: Verify Device Registration

1.  Open the **LICS Dashboard** at [http://localhost:5173](http://localhost:5173).
2.  Navigate to the **Devices** page.
3.  You should see a device named `Device-<uuid>` (or similar) with status **Online**.
    *   *Note: The Virtual Pi auto-registers on startup.*
4.  If the device is not there, check the `virtual-pi` logs. It should say "Registration successful" and "Heartbeat sent".

## Step 2: Create and Compile an Experiment

1.  Navigate to the **Experiments** page.
2.  Click **Create Experiment**.
3.  Enter a name (e.g., "Edge Test") and click **Create**.
4.  In the Builder:
    *   Drag a **Text** component to the timeline.
    *   (Optional) Change the text to "Hello Edge".
5.  Click the **Save** button.
6.  Click the **Compile** button.
    *   Wait for the "Experiment compiled" toast notification.
    *   Click the **Code Preview** tab to confirm Python code was generated.

## Step 3: Deploy to Device

1.  In the Builder toolbar, click the **Deploy** button (Rocket icon).
2.  A modal will appear listing online devices.
3.  Select the **Online** device (your Virtual Pi).
4.  Click **Deploy**.
5.  You should see a "Deployment started" toast.

## Step 4: Verify Execution

### Frontend Verification
1.  Navigate to the **Deployments** page (from the Sidebar).
2.  You should see a new row for your deployment.
3.  **Status Flow**:
    *   Initially: `pending`
    *   After a few seconds: `running` (Badge turns Blue)
    *   After execution finishes: `completed` (Badge turns Green)
    *   *Note: You may need to refresh the page to see status updates if WebSockets aren't fully live yet.*

### Backend/Edge Verification
1.  Check the **Virtual Pi Logs**:
    ```bash
    docker-compose logs -f virtual-pi
    ```
    *   Look for: `Received message on devices/<id>/command`
    *   Look for: `Starting experiment...`
    *   Look for: `Executing script /tmp/<id>.py...`
    *   Look for: `Experiment completed successfully`
    *   Look for: `Published status completed`

2.  Check the **Database** (Optional):
    *   Open Adminer at [http://localhost:8080](http://localhost:8080).
    *   Login (System: PostgreSQL, Server: db, User: lics_user, Pass: secure_password, DB: lics).
    *   Check the `experiment_deployments` table.
    *   Verify `status` is `completed` and `completed_at` is set.

## Troubleshooting

*   **Device Offline?**
    *   Restart the virtual pi: `docker-compose restart virtual-pi`.
    *   Check logs for connection errors.
*   **Deployment Stuck in Pending?**
    *   Check if the backend MQTT client is connected (backend logs).
    *   Check if the agent received the command.
*   **Experiment Failed?**
    *   Check the `error_log` column in `experiment_deployments`.
    *   Check the agent logs for Python tracebacks.

## Future Improvements

### PsychoPy Installation
Currently, the `virtual-pi` uses a **mock PsychoPy library** (`edge/mocks/psychopy`) to simulate experiment execution without requiring a heavy graphical environment. This is sufficient for verifying the deployment pipeline and communication flow.

**Future Task:**
*   Update `edge/Dockerfile` to install the full `psychopy` library and its system dependencies (e.g., `libgtk-3-dev`, `libasound2-dev`, `libsdl2-dev`).
*   Configure `xvfb` (X Virtual Framebuffer) to allow headless execution of graphical experiments.
*   Verify that actual PsychoPy visual stimuli can be generated and logged.
