import requests
from unittest.mock import patch, Mock

def fetch_user():
    response = requests.get("https://api.example.com/user")
    return response.json()


def test_fetch_user():
    mock_response = Mock()
    mock_response.json.return_value = {"name": "Linh"}

    with patch("requests.get", return_value=mock_response):
        result = fetch_user()
        assert result == {"name": "Linh"}