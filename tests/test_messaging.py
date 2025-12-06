import pytest
import json
import time
from src.messaging import MessageBroker
from src.config_loader import ConfigLoader

@pytest.fixture
def message_broker():
    """Fixture to provide message broker"""
    config = ConfigLoader()
    rabbitmq_url = config.get('rabbitmq.url') or 'amqp://guest:guest@localhost:5672/'
    broker = MessageBroker(rabbitmq_url)
    try:
        broker.connect()
        yield broker
        broker.disconnect()
    except Exception as e:
        pytest.skip(f"RabbitMQ not available: {str(e)}")

@pytest.fixture(autouse=True)
def cleanup_queues(message_broker):
    """Clean up test queues before/after tests"""
    test_queue = 'test_queue_automation'
    try:
        message_broker.declare_queue(test_queue)
        message_broker.purge_queue(test_queue)
    except:
        pass
    yield
    try:
        message_broker.purge_queue(test_queue)
    except:
        pass

class TestMessaging:
    """Test messaging integration with RabbitMQ"""

    def test_publish_and_consume_message(self, message_broker):
        """Test basic publish and consume"""
        queue_name = 'test_queue_automation'
        test_message = {
            'id': 'test-123',
            'action': 'test_action',
            'timestamp': '2024-01-15T10:00:00Z'
        }

        message_broker.publish_message(queue_name, test_message)
        time.sleep(0.5)

        consumed = message_broker.consume_message(queue_name, timeout=2)
        assert consumed is not None
        assert consumed['id'] == test_message['id']
        assert consumed['action'] == test_message['action']

    def test_publish_multiple_messages(self, message_broker):
        """Test publishing multiple messages"""
        queue_name = 'test_queue_automation'
        messages = [
            {'order': i, 'data': f'message_{i}'}
            for i in range(5)
        ]

        for msg in messages:
            message_broker.publish_message(queue_name, msg)

        time.sleep(1)

        consumed_messages = []
        for _ in range(5):
            msg = message_broker.consume_message(queue_name, timeout=2)
            if msg:
                consumed_messages.append(msg)

        assert len(consumed_messages) == len(messages)

    def test_message_format_validation(self, message_broker):
        """Test message format is preserved"""
        queue_name = 'test_queue_automation'
        original_message = {
            'user_id': 'user_123',
            'action': 'api_call',
            'request': {
                'method': 'POST',
                'endpoint': '/api/users',
                'payload': {'name': 'John', 'email': 'john@example.com'}
            },
            'response': {
                'status': 200,
                'duration_ms': 123
            }
        }

        message_broker.publish_message(queue_name, original_message)
        time.sleep(0.5)

        consumed = message_broker.consume_message(queue_name, timeout=2)
        assert consumed == original_message
        assert consumed['request']['payload']['name'] == 'John'