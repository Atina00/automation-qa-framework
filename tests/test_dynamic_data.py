import pytest
from src.decorators import RetryDecorator
from src.config_loader import ConfigLoader

class TestDynamicData:
    """Test handling of dynamic and randomized data"""

    def test_generate_multiple_unique_users(self, data_gen):
        """Verify generated users are unique"""
        users = data_gen.generate_users(100)
        emails = [u['email'] for u in users]
        assert len(set(emails)) == len(emails), "Generated users should have unique emails"

    def test_post_random_user_data(self, http_client, data_gen):
        """Verify posting random user data works"""
        for _ in range(5):
            user = data_gen.generate_user()
            response = http_client.post('/post', json=user)
            assert response.status_code == 200
            data = response.json()
            assert data['json']['email'] == user['email']

    def test_batch_request_with_generated_data(self, http_client, test_users):
        """Verify batch requests with generated data"""
        results = []
        for user in test_users[:10]:
            response = http_client.post('/post', json=user)
            assert response.status_code == 200
            results.append(response.json())

        assert len(results) == 10

    def test_retry_decorator_on_flaky_endpoint(self, http_client):
        """Test retry decorator with exponential backoff"""
        config = ConfigLoader()
        retry_config = {
            'max_attempts': config.get('retry.max_attempts', 3),
            'initial_delay': config.get('retry.initial_delay', 1),
            'backoff_multiplier': config.get('retry.backoff_multiplier', 2),
            'max_delay': config.get('retry.max_delay', 10)
        }

        @RetryDecorator(**retry_config)
        def unreliable_request():
            response = http_client.get('/get')
            assert response.status_code == 200
            return response.json()

        result = unreliable_request()
        assert 'args' in result

    def test_dynamic_endpoint_parameters(self, http_client, data_gen):
        """Test dynamic endpoint parameters with generated data"""
        params = data_gen.generate_request_data()
        response = http_client.get('/get', params=params)
        assert response.status_code == 200
        data = response.json()
        assert data['args']['username'] == params['username']

    def test_generated_headers_consistency(self, data_gen):
        """Verify generated headers contain expected fields"""
        for _ in range(5):
            headers = data_gen.generate_random_headers()
            assert 'User-Agent' in headers
            assert 'Custom-Header' in headers
            assert 'Accept' in headers
            assert headers['Accept'] == 'application/json'

    @pytest.mark.parametrize("iteration", range(3))
    def test_parametrized_requests_with_random_data(self, http_client, data_gen, iteration):
        """Parametrized test with random data generation"""
        for _ in range(5):
            user = data_gen.generate_user()
            response = http_client.post('/post', json=user)
            assert response.status_code == 200
            assert response.json()['json']['name'] == user['name']