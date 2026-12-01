import os
import sys
import requests

raw_url = os.getenv("BASE_URL", "").strip()
if not raw_url.startswith("http"):
    BASE_URL = "https://www.saucedemo.com"
else:
    BASE_URL = raw_url

try:
    print(f"Memeriksa kesiapan aplikasi di: {BASE_URL}")
    r = requests.get(BASE_URL, timeout=10)
    assert r.status_code == 200, f"Status code tidak valid: {r.status_code}"
    print("Health check BERHASIL! Aplikasi siap diuji.")
except Exception as e:
    print(f"Health check GAGAL! {e}")
    sys.exit(1)
