import unittest
from unittest.mock import MagicMock, patch, mock_open
import sys
import os
import json

# Add edge directory to path so we can import agent
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from agent import EdgeAgent

class TestEdgeAgent(unittest.TestCase):
    def setUp(self):
        # Mock config parser
        self.mock_config = MagicMock()
        self.mock_config.__getitem__.return_value = {
            'backend_url': 'http://test-backend',
            'mqtt_broker': 'test-broker',
            'mqtt_port': '1883',
            'device_id': '',
            'device_api_key': ''
        }
        
        with patch('configparser.ConfigParser', return_value=self.mock_config), \
             patch('os.path.exists', return_value=True), \
             patch('builtins.open', mock_open(read_data="[default]\nbackend_url=http://test")):
            self.agent = EdgeAgent()

    @patch('requests.post')
    def test_register_success(self, mock_post):
        # Mock successful registration response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'device_api_key': 'test_key'}
        mock_post.return_value = mock_response

        self.agent.register()

        # Verify API call
        mock_post.assert_called_once()
        args, kwargs = mock_post.call_args
        self.assertIn('/api/v1/devices/register', args[0])
        self.assertEqual(self.agent.device_api_key, 'test_key')

    @patch('requests.post')
    def test_authenticate_success(self, mock_post):
        self.agent.device_id = 'test_id'
        self.agent.device_api_key = 'test_key'
        
        # Mock successful auth response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'access_token': 'test_jwt'}
        mock_post.return_value = mock_response

        # Mock threading.Timer to avoid actual waiting
        with patch('threading.Timer'):
            self.agent.authenticate()

        # Verify API call
        mock_post.assert_called_once()
        args, kwargs = mock_post.call_args
        self.assertIn('/api/v1/devices/auth', args[0])
        self.assertEqual(self.agent.jwt_token, 'test_jwt')

    @patch('requests.put')
    def test_heartbeat_success(self, mock_put):
        self.agent.jwt_token = 'test_jwt'
        
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_put.return_value = mock_response

        # Mock threading.Timer
        with patch('threading.Timer'):
            self.agent.send_heartbeat()

        # Verify API call
        mock_put.assert_called_once()
        args, kwargs = mock_put.call_args
        self.assertIn('/api/v1/devices/heartbeat', args[0])
        self.assertEqual(kwargs['headers']['Authorization'], 'Bearer test_jwt')

    @patch('paho.mqtt.client.Client')
    def test_mqtt_connect_publish(self, mock_mqtt_client):
        mock_client_instance = MagicMock()
        mock_mqtt_client.return_value = mock_client_instance
        
        self.agent.device_id = 'test_id'
        self.agent.config['default']['ip_address'] = '1.2.3.4'
        
        # Simulate on_connect callback
        self.agent.on_connect(mock_client_instance, None, None, 0)
        
        # Verify subscription
        mock_client_instance.subscribe.assert_called_with('devices/test_id/command')
        
        # Verify status publish
        mock_client_instance.publish.assert_called()
        args, _ = mock_client_instance.publish.call_args
        self.assertEqual(args[0], 'devices/test_id/status')
        payload = json.loads(args[1])
        self.assertEqual(payload['status'], 'online')

if __name__ == '__main__':
    unittest.main()
