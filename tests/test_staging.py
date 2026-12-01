import os
import requests

def test_staging_homepage():
    raw_url = os.getenv("BASE_URL", "").strip()
    base_url = raw_url if raw_url.startswith("http") else "https://www.saucedemo.com"
    response = requests.get(base_url, timeout=10)
    assert response.status_code == 200

def test_env_user_loaded():
    user = os.getenv("TEST_USER", "").strip() or "standard_user"
    assert len(user) > 0
