import configparser
import json
import logging
import os
import sys
import time
import threading
import uuid
import requests
import subprocess
import paho.mqtt.client as mqtt

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("EdgeAgent")

class EdgeAgent:
    def __init__(self, config_path="config.ini"):
        self.config_path = config_path
        self.config = configparser.ConfigParser()
        
        if not os.path.exists(config_path):
            logger.warning(f"Config file {config_path} not found. Creating default.")
            self.create_default_config()
            
        self.config.read(config_path)
        
        if 'default' not in self.config:
            logger.warning(f"Config file {config_path} invalid (missing 'default'). Recreating.")
            self.create_default_config()
            self.config.read(config_path)
        
        self.backend_url = self.config['default']['backend_url']
        self.mqtt_broker = self.config['default']['mqtt_broker']
        self.mqtt_port = int(self.config['default']['mqtt_port'])
        self.device_id = self.config['default'].get('device_id')
        self.device_api_key = self.config['default'].get('device_api_key')
        
        self.jwt_token = None
        self.mqtt_client = None
        self.running = True

    def create_default_config(self):
        self.config['default'] = {
            'backend_url': 'http://backend:8000',
            'mqtt_broker': 'mqtt',
            'mqtt_port': '1883'
        }
        self.save_config()

    def save_config(self):
        with open('config.ini', 'w') as configfile:
            self.config.write(configfile)

    def register(self):
        if self.device_api_key:
            logger.info("Device already has API key. Skipping registration.")
            return

        if not self.device_id:
            # Generate a random UUID if no device_id (or use MAC address in real life)
            self.device_id = str(uuid.uuid4())
            self.config['default']['device_id'] = self.device_id
            logger.info(f"Generated new Device ID: {self.device_id}")

        logger.info(f"Registering device {self.device_id}...")
        try:
            payload = {
                "device_id": self.device_id,
                "name": f"Device-{self.device_id[:8]}",
                "description": "Auto-registered edge device",
                "capabilities": {"os": sys.platform}
            }
            response = requests.post(f"{self.backend_url}/api/v1/devices/register", json=payload)
            response.raise_for_status()
            data = response.json()
            self.device_api_key = data['device_api_key']
            self.config['default']['device_api_key'] = self.device_api_key
            self.save_config()
            logger.info("Registration successful. API Key saved.")
        except Exception as e:
            logger.error(f"Registration failed: {e}")
            sys.exit(1)

    def authenticate(self):
        logger.info("Authenticating...")
        try:
            payload = {
                "device_id": self.device_id,
                "device_api_key": self.device_api_key
            }
            response = requests.post(f"{self.backend_url}/api/v1/devices/auth", json=payload)
            response.raise_for_status()
            data = response.json()
            self.jwt_token = data['access_token']
            logger.info("Authentication successful. JWT Token obtained.")
            
            # Cleanup any stale deployments from previous runs
            self.cleanup_stale_deployments()
            
            # Schedule re-auth (e.g., every 50 minutes)
            threading.Timer(50 * 60, self.authenticate).start()
            
        except requests.exceptions.HTTPError as e:
            if e.response.status_code in [400, 401, 403]:
                logger.warning(f"Authentication failed ({e.response.status_code}). Credentials may be invalid. Re-registering...")
                # Clear invalid credentials
                self.device_api_key = None
                if 'device_api_key' in self.config['default']:
                    del self.config['default']['device_api_key']
                self.save_config()
                
                # Re-register and re-authenticate
                self.register()
                self.authenticate()
            else:
                logger.error(f"Authentication failed: {e}")
                # Retry in 1 minute
                threading.Timer(60, self.authenticate).start()
                
        except Exception as e:
            logger.error(f"Authentication failed: {e}")
            # Retry in 1 minute
            threading.Timer(60, self.authenticate).start()

    def send_heartbeat(self):
        if not self.jwt_token:
            return

        try:
            headers = {"Authorization": f"Bearer {self.jwt_token}"}
            response = requests.put(f"{self.backend_url}/api/v1/devices/heartbeat", headers=headers)
            response.raise_for_status()
            logger.debug("Heartbeat sent.")
        except Exception as e:
            logger.error(f"Heartbeat failed: {e}")

        if self.running:
            threading.Timer(30, self.send_heartbeat).start()

    def on_connect(self, client, userdata, flags, rc):
        logger.info(f"Connected to MQTT Broker with result code {rc}")
        # Subscribe to command topic
        topic = f"devices/{self.device_id}/command"
        client.subscribe(topic)
        logger.info(f"Subscribed to {topic}")
        
        # Publish online status
        status_topic = f"devices/{self.device_id}/status"
        client.publish(status_topic, json.dumps({"status": "online", "ip": self.config['default'].get('ip_address', 'unknown')}))
        logger.info(f"Published online status to {status_topic}")

    def on_message(self, client, userdata, msg):
        logger.info(f"Received message on {msg.topic}: {msg.payload.decode()}")
        try:
            payload = json.loads(msg.payload.decode())
            action = payload.get("action")
            if action == "run":
                # Run in a separate thread to not block MQTT loop
                threading.Thread(target=self.run_experiment, args=(payload,)).start()
        except Exception as e:
            logger.error(f"Error processing command: {e}")

    def fetch_script(self, experiment_id):
        # Wait for JWT token (up to 30 seconds)
        for i in range(30):
            if self.jwt_token:
                break
            if i == 0:
                logger.info("Waiting for JWT token...")
            time.sleep(1)
        
        if not self.jwt_token:
            logger.error("Cannot fetch script: No JWT token after waiting")
            return None
            
        try:
            headers = {"Authorization": f"Bearer {self.jwt_token}"}
            response = requests.get(f"{self.backend_url}/api/v1/experiments/{experiment_id}/script", headers=headers)
            response.raise_for_status()
            return response.json()['python_code']
        except Exception as e:
            logger.error(f"Failed to fetch script: {e}")
            return None

    def publish_status(self, deployment_id, status, error=None):
        topic = f"devices/{self.device_id}/status"
        payload = {
            "deployment_id": deployment_id,
            "status": status
        }
        if error:
            payload["error"] = str(error)
            
        self.mqtt_client.publish(topic, json.dumps(payload))
        logger.info(f"Published status {status} for deployment {deployment_id}")

    def run_experiment(self, payload):
        experiment_id = payload.get("experiment_id")
        deployment_id = payload.get("deployment_id")
        
        logger.info(f"Starting experiment {experiment_id} (Deployment {deployment_id})")
        
        self.publish_status(deployment_id, "running")
        
        script_code = self.fetch_script(experiment_id)
        if not script_code:
            self.publish_status(deployment_id, "failed", "Could not fetch script")
            return
            
        # Save script to temp file
        script_path = f"/tmp/{experiment_id}.py"
        try:
            with open(script_path, "w") as f:
                f.write(script_code)
        except Exception as e:
            self.publish_status(deployment_id, "failed", f"Could not save script: {e}")
            return
            
        # Execute script
        try:
            # Use python3 or sys.executable
            logger.info(f"Executing script {script_path}...")
            result = subprocess.run(
                [sys.executable, script_path], 
                capture_output=True, 
                text=True,
                timeout=10 # 10 seconds timeout for testing
            )
            
            if result.returncode == 0:
                logger.info("Experiment completed successfully")
                self.publish_status(deployment_id, "completed")
            else:
                logger.error(f"Experiment failed with code {result.returncode}")
                logger.error(f"Stderr: {result.stderr}")
                self.publish_status(deployment_id, "failed", result.stderr)
                
        except subprocess.TimeoutExpired:
            logger.error("Experiment timed out")
            self.publish_status(deployment_id, "failed", "Timeout")
        except Exception as e:
            logger.error(f"Experiment execution error: {e}")
            self.publish_status(deployment_id, "failed", str(e))

    def cleanup_stale_deployments(self):
        """Mark any running deployments for this device as failed on startup"""
        if not self.jwt_token:
            logger.warning("Cannot cleanup stale deployments: No JWT token")
            return
            
        try:
            headers = {"Authorization": f"Bearer {self.jwt_token}"}
            # Get all deployments for this device
            response = requests.get(f"{self.backend_url}/api/v1/deployments?device_id={self.device_id}", headers=headers)
            if response.status_code == 404:
                logger.info("No deployments endpoint available for cleanup")
                return
                
            response.raise_for_status()
            deployments = response.json().get('data', [])
            
            # Find running deployments and mark them as failed
            for deployment in deployments:
                if deployment.get('status') == 'RUNNING':
                    deployment_id = deployment.get('id')
                    logger.info(f"Marking stale deployment {deployment_id} as failed")
                    self.publish_status(deployment_id, "failed", "Agent restarted while deployment was running")
                    
        except Exception as e:
            logger.warning(f"Failed to cleanup stale deployments: {e}")

    def start(self):
        self.register()
        self.authenticate()
        
        # Start Heartbeat
        self.send_heartbeat()
        
        # Start MQTT
        self.mqtt_client = mqtt.Client(client_id=f"lics-agent-{self.device_id}")
        self.mqtt_client.on_connect = self.on_connect
        self.mqtt_client.on_message = self.on_message
        
        try:
            self.mqtt_client.connect(self.mqtt_broker, self.mqtt_port, 60)
            self.mqtt_client.loop_forever()
        except Exception as e:
            logger.error(f"MQTT Connection failed: {e}")
            sys.exit(1)

if __name__ == "__main__":
    # Create dummy config if not exists
    if not os.path.exists("config.ini"):
        logger.warning("config.ini not found. Creating default.")
        with open("config.ini", "w") as f:
            f.write("[default]\nbackend_url = http://backend:8000\nmqtt_broker = mqtt\nmqtt_port = 1883\n")
            
    agent = EdgeAgent()
    agent.start()
