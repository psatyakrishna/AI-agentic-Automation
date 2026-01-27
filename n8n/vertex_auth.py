import json
import time
import jwt
import requests
from settings import SERVICE_ACCOUNT_FILE

class VertexAuth:
    def __init__(self):
        with open("F:/Projects/AI-agentic-Automation/n8n/n8n-satyam-arts-d556ba9404a9.json") as f:
            self.sa = json.load(f)

        self.access_token = None
        self.expiry = 0

    def get_token(self) -> str:
        now = int(time.time())

        if self.access_token and now < self.expiry:
            return self.access_token

        payload = {
            "iss": self.sa["client_email"],
            "scope": "https://www.googleapis.com/auth/cloud-platform",
            "aud": "https://oauth2.googleapis.com/token",
            "exp": now + 3600,
            "iat": now,
        }

        signed_jwt = jwt.encode(payload, self.sa["private_key"], algorithm="RS256")

        r = requests.post(
            "https://oauth2.googleapis.com/token",
            data={
                "grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
                "assertion": signed_jwt,
            },
        )

        data = r.json()
        self.access_token = data["access_token"]
        self.expiry = now + data["expires_in"] - 60

        return self.access_token
