
import json
import requests

class VastavAIMediaChecker:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.endpoint = "https://api.vastavai.com/v1/media/check"  # Replace with official endpoint

    def check_media(self, media_url: str):
        try:
            headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
            payload = {"url": media_url, "checks": ["deepfake", "manipulation", "provenance"]}
            resp = requests.post(self.endpoint, headers=headers, data=json.dumps(payload), timeout=20)
            if resp.status_code != 200:
                return {"error": f"VastavAI error: {resp.status_code} {resp.text}"}
            return resp.json()
        except Exception as e:
            return {"error": f"Request failed: {e}"}
