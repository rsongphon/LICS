import configparser
import json
import logging
import os
import sys
import time
import threading
import uuid
import requests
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
        self.config = configparser.ConfigParser()
        if not os.path.exists(config_path):
            logger.error(f"Config file {config_path} not found.")
            sys.exit(1)
        self.config.read(config_path)
        
        self.backend_url = self.config['default']['backend_url']
        self.mqtt_broker = self.config['default']['mqtt_broker']
        self.mqtt_port = int(self.config['default']['mqtt_port'])
        self.device_id = self.config['default'].get('device_id')
        self.device_api_key = self.config['default'].get('device_api_key')
        
        self.jwt_token = None
        self.mqtt_client = None
        self.running = True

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
                "device_api_key": self.device_api_key,
                "device_id": self.device_id # redundant but safe
            }
            # Fix payload to match schema
            payload = {
                "device_id": self.device_id,
                "device_api_key": self.device_api_key
            }
            response = requests.post(f"{self.backend_url}/api/v1/devices/auth", json=payload)
            response.raise_for_status()
            data = response.json()
            self.jwt_token = data['access_token']
            logger.info("Authentication successful. JWT Token obtained.")
            
            # Schedule re-auth (e.g., every 50 minutes)
            threading.Timer(50 * 60, self.authenticate).start()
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
        # TODO: Handle commands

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
