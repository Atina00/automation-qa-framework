import random
from faker import Faker
from typing import List, Dict, Any
from src.config_loader import ConfigLoader

class DataGenerator:
    def __init__(self):
        self.config = ConfigLoader()
        seed = self.config.get('test_data.random_seed', 42)
        self.faker = Faker()
        Faker.seed(seed)
        random.seed(seed)

    def generate_user(self) -> Dict[str, Any]:
        return {
            'id': self.faker.uuid4(),
            'name': self.faker.name(),
            'email': self.faker.email(),
            'age': random.randint(18, 80),
            'phone': self.faker.phone_number(),
            'address': self.faker.address()
        }

    def generate_users(self, count: int = None) -> List[Dict[str, Any]]:
        if count is None:
            count = self.config.get('test_data.users_count', 50)
        return [self.generate_user() for _ in range(count)]

    def generate_request_data(self) -> Dict[str, Any]:
        return {
            'username': self.faker.user_name(),
            'password': self.faker.password(length=12),
            'remember_me': random.choice([True, False]),
            'timestamp': self.faker.iso8601()
        }

    @staticmethod
    def generate_random_headers() -> Dict[str, str]:
        return {
            'User-Agent': Faker().user_agent(),
            'Custom-Header': f"Test-{random.randint(1000, 9999)}",
            'Accept': 'application/json'
        }
