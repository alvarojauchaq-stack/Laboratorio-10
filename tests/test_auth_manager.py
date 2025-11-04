import pytest
from components.auth_manager import AuthManager

API_KEY = "123456"

def test_valid_api_key():
    auth = AuthManager(accepted_api_key=API_KEY)
    assert auth.validate(API_KEY) is True

def test_invalid_api_key():
    auth = AuthManager(accepted_api_key=API_KEY)
    with pytest.raises(Exception):
        auth.validate("wrong_key")
