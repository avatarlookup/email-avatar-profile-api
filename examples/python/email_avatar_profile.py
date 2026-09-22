import os

import requests

api_key = os.environ["AVATARLOOKUP_API_KEY"]
base_url = os.getenv("API_BASE_URL", "https://avatarlookup.com")
identifier = os.getenv("IDENTIFIER", "alex.kim@gmail.com")
batch = os.getenv("MODE", "single") == "batch"
path = "/api/v1/batch-check" if batch else "/api/v1/check"
payload = {"service_type": "email_avatar_profile", "identifiers": [identifier, "user@yandex.ru"]} if batch else {"service_type": "email_avatar_profile", "identifier": identifier}

response = requests.post(
    f"{base_url}{path}", headers={"X-API-Key": api_key}, json=payload, timeout=60
)
response.raise_for_status()
print(response.json())
