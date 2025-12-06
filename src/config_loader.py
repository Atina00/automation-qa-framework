import os
import yaml
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv

class ConfigLoader:
    _instance = None
    _config = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not self._config:
            self.load_config()

    def load_config(self) -> Dict[str, Any]:
        load_dotenv(Path(__file__).parent.parent / ".env")

        config_path = Path(__file__).parent.parent / "config" / "config.yaml"
        with open(config_path, 'r') as f:
            self._config = yaml.safe_load(f)

        # Override with env vars
        if os.getenv("BASE_URL"):
            self._config['api']['base_url'] = os.getenv("BASE_URL")
        if os.getenv("API_TIMEOUT"):
            self._config['api']['timeout'] = int(os.getenv("API_TIMEOUT"))

        return self._config

    @property
    def config(self) -> Dict[str, Any]:
        return self._config

    def get(self, key: str, default=None):
        keys = key.split('.')
        val = self._config
        for k in keys:
            val = val.get(k, {})
        return val if val else default