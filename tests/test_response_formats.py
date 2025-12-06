import pytest
import json
from src.decorators import RetryDecorator
from src.config_loader import ConfigLoader

class TestResponseFormats:
    """Test various response formats from httpbin"""

    def test_json_response_format(self, http_client):
        """Verify JSON response is properly formatted"""
        response = http_client.get('/json')
        assert response.status_code == 200
        assert response.headers['Content-Type'] == 'application/json'
        data = response.json()
        assert isinstance(data, dict)
        assert 'slideshow' in data

    def test_html_response_format(self, http_client):
        """Verify HTML response is properly formatted"""
        response = http_client.get('/html')
        assert response.status_code == 200
        assert 'text/html' in response.headers['Content-Type']
        assert '<html>' in response.text or '<body>' in response.text

    def test_xml_response_format(self, http_client):
        """Verify XML response is properly formatted"""
        response = http_client.get('/xml')
        assert response.status_code == 200
        assert 'xml' in response.headers['Content-Type'].lower()
        assert response.text.startswith('<?xml')

    def test_json_post_response(self, http_client, test_user):
        """Verify JSON POST response echoes back the request"""
        response = http_client.post('/post', json=test_user)
        assert response.status_code == 200
        data = response.json()
        assert 'json' in data
        assert data['json']['email'] == test_user['email']

    def test_response_headers_present(self, http_client):
        """Verify response contains expected headers"""
        response = http_client.get('/get')
        assert response.status_code == 200
        assert 'Content-Type' in response.headers
        assert 'Date' in response.headers
        assert 'Server' in response.headers

    def test_response_status_codes(self, http_client):
        """Test various HTTP status codes"""
        test_cases = [
            ('/status/200', 200),
            ('/status/201', 201),
            ('/status/400', 400),
            ('/status/404', 404),
            ('/status/500', 500),
        ]

        for endpoint, expected_status in test_cases:
            response = http_client.get(endpoint)
            assert response.status_code == expected_status

    def test_response_is_json_parseable(self, http_client):
        """Verify response body is valid JSON when applicable"""
        response = http_client.post('/post', json={'test': 'data'})
        assert response.status_code == 200
        try:
            data = response.json()
            assert isinstance(data, dict)
        except json.JSONDecodeError:
            pytest.fail("Response is not valid JSON")