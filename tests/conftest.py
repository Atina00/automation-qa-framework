import pytest
import logging
import sys
from pathlib import Path
from src.client import HTTPBinClient
from src.data_generator import DataGenerator
from src.config_loader import ConfigLoader

# Setup logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/test_execution.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

@pytest.fixture(scope="session")
def config():
    return ConfigLoader()

@pytest.fixture(scope="session")
def http_client():
    return HTTPBinClient()

@pytest.fixture
def data_gen():
    return DataGenerator()

@pytest.fixture
def test_user(data_gen):
    return data_gen.generate_user()

@pytest.fixture
def test_users(data_gen):
    count = ConfigLoader().get('test_data.users_count', 50)
    return data_gen.generate_users(count)

@pytest.fixture
def custom_headers(data_gen):
    return data_gen.generate_random_headers()