import pytest
from src.config_loader import ConfigLoader

class TestRequestInspection:
    """Test request inspection capabilities"""

    def test_inspect_get_request(self, http_client):
        """Verify GET request details are returned"""
        response = http_client.get('/get', params={'key': 'value'})
        assert response.status_code == 200
        data = response.json()
        assert 'args' in data
        assert data['args']['key'] == 'value'

    def test_inspect_post_request(self, http_client, test_user):
        """Verify POST request details are returned"""
        response = http_client.post('/post', json=test_user)
        assert response.status_code == 200
        data = response.json()
        assert 'json' in data
        assert data['json'] == test_user

    def test_inspect_request_headers(self, http_client, custom_headers):
        """Verify custom headers are echoed back"""
        response = http_client.get('/headers', headers=custom_headers)
        assert response.status_code == 200
        data = response.json()
        assert 'headers' in data
        assert data['headers']['Custom-Header'] == custom_headers['Custom-Header']

    def test_inspect_form_data(self, http_client):
        """Verify form data is properly captured"""
        form_data = {
            'username': 'testuser',
            'password': 'testpass123'
        }
        response = http_client.post('/post', data=form_data)
        assert response.status_code == 200
        data = response.json()
        assert 'form' in data or 'data' in data

    def test_inspect_multiple_query_params(self, http_client):
        """Verify multiple query parameters are handled"""
        params = {
            'param1': 'value1',
            'param2': 'value2',
            'param3': 'value3'
        }
        response = http_client.get('/get', params=params)
        assert response.status_code == 200
        data = response.json()
        assert data['args'] == params

    def test_inspect_user_agent(self, http_client):
        """Verify User-Agent header is captured"""
        response = http_client.get('/user-agent')
        assert response.status_code == 200
        data = response.json()
        assert 'user-agent' in data
        assert len(data['user-agent']) > 0

    def test_inspect_ip_address(self, http_client):
        """Verify IP address is captured"""
        response = http_client.get('/ip')
        assert response.status_code == 200
        data = response.json()
        assert 'origin' in data
        assert len(data['origin']) > 0