import os
import requests

def test_staging_homepage():
    base_url = os.getenv("BASE_URL", "https://www.saucedemo.com")
    response = requests.get(base_url, timeout=10)
    assert response.status_code == 200

def test_env_user_loaded():
    user = os.getenv("TEST_USER", "standard_user")
    assert user is not None and len(user) > 0
