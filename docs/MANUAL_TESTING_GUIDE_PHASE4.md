# LICS Manual Testing Guide (Phase 4)

## Overview

This document provides comprehensive manual testing procedures for features implemented in **Phase 4** (Data & Deployment) of the LICS project, specifically focusing on **Trial Data Collection** (Week 11) and **WebSocket & Export** (Week 12).

**Testing Environment:**
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

**Prerequisites:**
- All Docker services running (`docker-compose up`)
- Superuser account created (`admin@lics.com`)
- At least one Experiment and one Device created
- `mosquitto_pub` tool installed (optional, for simulating MQTT messages) or use Docker: `docker-compose exec mqtt mosquitto_pub ...`

---

## Phase 4: Data & Deployment - Manual Testing

### 4.1 Trial Data Collection (API & MQTT)

#### Test 4.1.1: Verify Results API (Empty State)
**Steps:**
1. Log in to Swagger UI (`http://localhost:8000/docs`)
2. Authorize with admin credentials
3. z
4. Execute `GET /api/v1/results/deployments/{deployment_id}/results`

**Expected Results:**
- ✅ Response code: `200 OK`
- ✅ Response body: `[]` (Empty list)

**Pass/Fail:** [ ]

---

#### Test 4.1.2: Simulate Trial Data Ingestion (MQTT)
**Steps:**
1. Identify a `device_id` (e.g., from Devices page)
2. Simulate a device sending trial data via MQTT:
   ```bash
   docker-compose exec mqtt mosquitto_pub -t "devices/{device_id}/data" -m '{"deployment_id": "{deployment_id}", "trial_number": 1, "stimulus": {"text": "test"}, "response": {"key": "space"}, "reaction_time": 0.5, "correct": true, "timestamp": "2023-10-27T10:00:00Z"}'
   ```
   *(Replace `{device_id}` and `{deployment_id}` with actual UUIDs)*

**Expected Results:**
- ✅ Backend logs show "Received trial data..."
- ✅ Backend logs show "Saved trial result..."

**Pass/Fail:** [ ]

---

#### Test 4.1.3: Verify Results API (Populated)
**Steps:**
1. Execute `GET /api/v1/results/deployments/{deployment_id}/results` again

**Expected Results:**
- ✅ Response code: `200 OK`
- ✅ Response body contains the trial result sent in Test 4.1.2
- ✅ Fields match the sent JSON

**Pass/Fail:** [ ]

---

### 4.2 Real-time Updates (WebSockets)

#### Test 4.2.1: Verify WebSocket Connection
**Steps:**
1. Open the Frontend (`http://localhost:5173`)
2. Log in
3. Open Developer Tools (F12) -> Network tab -> WS (WebSockets)
4. Refresh the page

**Expected Results:**
- ✅ A WebSocket connection to `ws://localhost:8000/api/v1/ws?token=...` is established
- ✅ Status is `101 Switching Protocols`

**Pass/Fail:** [ ]

---

#### Test 4.2.2: Real-time Deployment Status Update
**Steps:**
1. Navigate to the **Deployments List** page (`/deployments`)
2. Simulate a device status update via MQTT:
   ```bash
   docker-compose exec mqtt mosquitto_pub -t "devices/{device_id}/status" -m '{"deployment_id": "{deployment_id}", "status": "running", "error": null}'
   ```
3. Watch the UI (do not refresh)

**Expected Results:**
- ✅ The status badge for the deployment changes to "running" (Blue) instantly
- ✅ No page reload required

**Pass/Fail:** [ ]

---

#### Test 4.2.3: Real-time Trial Results
**Steps:**
1. Navigate to the **Deployment Results** page (`/deployments/{id}`)
2. Simulate a NEW trial result via MQTT:
   ```bash
   docker-compose exec mqtt mosquitto_pub -t "devices/{device_id}/data" -m '{"deployment_id": "{deployment_id}", "trial_number": 2, "stimulus": {"text": "realtime"}, "response": {"key": "enter"}, "reaction_time": 0.8, "correct": false, "timestamp": "2023-10-27T10:05:00Z"}'
   ```
3. Watch the table

**Expected Results:**
- ✅ A new row appears in the table instantly
- ✅ Data matches the sent JSON (Trial #2, RT 0.8, etc.)

**Pass/Fail:** [ ]

---

### 4.3 Data Export

#### Test 4.3.1: Export to JSON
**Steps:**
1. On the **Deployment Results** page
2. Click the "Export JSON" button

**Expected Results:**
- ✅ A file named `deployment_{id}_results.json` is downloaded
- ✅ File content is valid JSON
- ✅ Contains all trial results (including the ones from 4.1.2 and 4.2.3)

**Pass/Fail:** [ ]

---

#### Test 4.3.2: Export to CSV
**Steps:**
1. On the **Deployment Results** page
2. Click the "Export CSV" button

**Expected Results:**
- ✅ A file named `deployment_{id}_results.csv` is downloaded
- ✅ File content is valid CSV
- ✅ Headers include standard fields (`trial_number`, `timestamp`, etc.)
- ✅ Headers include flattened fields (e.g., `response_key`, `stimulus`)
- ✅ Data rows correspond to the trial results

**Pass/Fail:** [ ]

---

### 4.4 Edge Integration (Optional / If Hardware Available)

#### Test 4.4.1: End-to-End Experiment Run
**Steps:**
1. Deploy an experiment to a real device (or Virtual Pi)
2. Allow the experiment to run and complete trials
3. Monitor the **Deployment Results** page on the frontend

**Expected Results:**
- ✅ Status updates to "running"
- ✅ Trial results appear in real-time as they occur on the device
- ✅ Status updates to "completed" when finished
- ✅ All data is exportable

**Pass/Fail:** [ ]
