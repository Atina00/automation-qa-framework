from prometheus_client import Counter, Histogram
import time

class TestMetrics:
    def __init__(self):
        self.request_count = Counter(
            'test_requests_total',
            'Total API requests made during tests',
            ['method', 'endpoint']
        )

        self.request_duration = Histogram(
            'test_request_duration_seconds',
            'API request duration',
            ['endpoint'],
            buckets=(0.1, 0.5, 1.0, 2.0, 5.0, 10.0)
        )

        self.retry_count = Counter(
            'test_retries_total',
            'Total number of retries',
            ['function']
        )

        self.test_duration = Histogram(
            'test_duration_seconds',
            'Test execution duration',
            buckets=(1.0, 5.0, 10.0, 30.0, 60.0)
        )

        self.failed_requests = Counter(
            'test_failed_requests_total',
            'Total failed API requests',
            ['endpoint', 'status_code']
        )

    def record_request(self, method: str, endpoint: str, duration: float, success: bool, status_code: int = None):
        self.request_count.labels(method=method, endpoint=endpoint).inc()
        self.request_duration.labels(endpoint=endpoint).observe(duration)

        if not success and status_code:
            self.failed_requests.labels(endpoint=endpoint, status_code=status_code).inc()

    def record_retry(self, function_name: str):
        self.retry_count.labels(function=function_name).inc()