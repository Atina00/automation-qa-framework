import pika
import json
import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class MessageBroker:
    """RabbitMQ message broker for test integration"""

    def __init__(self, rabbitmq_url: str = None):
        self.rabbitmq_url = rabbitmq_url or 'amqp://guest:guest@localhost:5672/'
        self.connection = None
        self.channel = None
        self.consumed_messages = []

    def connect(self) -> None:
        """Establish connection to RabbitMQ"""
        try:
            parameters = pika.URLParameters(self.rabbitmq_url)
            self.connection = pika.BlockingConnection(parameters)
            self.channel = self.connection.channel()
            logger.info(f"✓ Connected to RabbitMQ: {self.rabbitmq_url}")
        except Exception as e:
            logger.error(f"✗ Failed to connect to RabbitMQ: {str(e)}")
            raise

    def disconnect(self) -> None:
        """Close RabbitMQ connection"""
        if self.connection and not self.connection.is_closed:
            self.connection.close()
            logger.info("✓ Disconnected from RabbitMQ")

    def declare_queue(self, queue_name: str, durable: bool = True) -> None:
        """Declare a queue"""
        self.channel.queue_declare(queue=queue_name, durable=durable)
        logger.info(f"✓ Queue declared: {queue_name}")

    def publish_message(self, queue_name: str, message: Dict[str, Any]) -> None:
        """Publish message to queue"""
        self.channel.basic_publish(
            exchange='',
            routing_key=queue_name,
            body=json.dumps(message),
            properties=pika.BasicProperties(
                delivery_mode=pika.spec.PERSISTENT_DELIVERY_MODE
            )
        )
        logger.info(f"✓ Message published to {queue_name}: {message}")

    def consume_message(self, queue_name: str, timeout: int = 5) -> Dict[str, Any]:
        """Consume a single message from queue"""
        def callback(ch, method, properties, body):
            self.consumed_messages.append(json.loads(body))
            ch.basic_ack(delivery_tag=method.delivery_tag)

        self.channel.basic_consume(queue=queue_name, on_message_callback=callback)

        logger.info(f"→ Waiting for message from {queue_name} (timeout: {timeout}s)")
        try:
            self.channel.connection.call_later(timeout, self._timeout_callback)
            self.channel.start_consuming()
        except Exception as e:
            logger.warning(f"⊘ Consume timeout or error: {str(e)}")
        finally:
            try:
                self.channel.stop_consuming()
            except:
                pass

        if self.consumed_messages:
            msg = self.consumed_messages.pop(0)
            logger.info(f"✓ Message consumed: {msg}")
            return msg
        return None

    def _timeout_callback(self):
        """Stop consuming after timeout"""
        self.channel.stop_consuming()

    def purge_queue(self, queue_name: str) -> None:
        """Clear all messages from queue"""
        self.channel.queue_purge(queue=queue_name)
        logger.info(f"✓ Queue purged: {queue_name}")

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()