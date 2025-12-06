import requests
import logging
from typing import Dict, Any, Optional
import time
from src.config_loader import ConfigLoader
from src.metrics import TestMetrics

logger = logging.getLogger(__name__)
metrics = TestMetrics()

class HTTPBinClient:
    def __init__(self):
        self.config = ConfigLoader()
        self.base_url = self.config.get('api.base_url')
        self.timeout = self.config.get('api.timeout', 30)
        self.verify_ssl = self.config.get('api.verify_ssl', True)
        self.session = requests.Session()

    def _request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        start_time = time.time()

        try:
            logger.info(f"→ {method} {url}")
            response = self.session.request(
                method=method,
                url=url,
                timeout=self.timeout,
                verify=self.verify_ssl,
                **kwargs
            )

            duration = time.time() - start_time
            logger.info(f"← {response.status_code} ({duration:.2f}s)")

            metrics.record_request(
                method=method,
                endpoint=endpoint,
                duration=duration,
                success=response.ok,
                status_code=response.status_code
            )

            return response
        except Exception as e:
            duration = time.time() - start_time
            logger.error(f"✗ Request failed: {str(e)}")
            metrics.record_request(
                method=method,
                endpoint=endpoint,
                duration=duration,
                success=False
            )
            raise

    def get(self, endpoint: str, params: Dict = None, headers: Dict = None) -> requests.Response:
        return self._request('GET', endpoint, params=params, headers=headers)

    def post(self, endpoint: str, json: Dict = None, data: Dict = None, headers: Dict = None) -> requests.Response:
        return self._request('POST', endpoint, json=json, data=data, headers=headers)

    def put(self, endpoint: str, json: Dict = None, headers: Dict = None) -> requests.Response:
        return self._request('PUT', endpoint, json=json, headers=headers)

    def patch(self, endpoint: str, json: Dict = None, headers: Dict = None) -> requests.Response:
        return self._request('PATCH', endpoint, json=json, headers=headers)

    def delete(self, endpoint: str, headers: Dict = None) -> requests.Response:
        return self._request('DELETE', endpoint, headers=headers)