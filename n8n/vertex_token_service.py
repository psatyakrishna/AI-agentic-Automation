import requests
from settings import PROJECT_ID, REGION

class VertexGemini:
    def __init__(self, auth):
        self.auth = auth

    def generate(self, prompt: str) -> str:
        token = self.auth.get_token()

        url = (
            f"https://{REGION}-aiplatform.googleapis.com/v1/"
            f"projects/{PROJECT_ID}/locations/{REGION}/"
            "publishers/google/models/gemini-2.5-flash:generateContent"
        )

        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }

        body = {
            "contents": [
                {
                    "role": "user",
                    "parts": [{"text": prompt}],
                }
            ]
        }

        r = requests.post(url, headers=headers, json=body)
        r.raise_for_status()

        data = r.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]
