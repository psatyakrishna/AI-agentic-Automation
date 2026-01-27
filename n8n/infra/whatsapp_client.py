import requests
import os
import logging

logger = logging.getLogger(__name__)

WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
PHONE_NUMBER_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID")

class WhatsAppClient:
    def __init__(self):
        if not WHATSAPP_TOKEN or not PHONE_NUMBER_ID:
            raise RuntimeError("WHATSAPP_TOKEN or WHATSAPP_PHONE_NUMBER_ID not set")

    def send_message(self, to: str, text: str):
        url = f"https://graph.facebook.com/v18.0/{PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {WHATSAPP_TOKEN}",
            "Content-Type": "application/json",
        }

        body = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": "text",
            "text": {"body": text},
        }

        r = requests.post(url, headers=headers, json=body)

        if r.status_code >= 400:
            logger.error(f"WhatsApp API error {r.status_code}: {r.text}")
            r.raise_for_status()

        logger.info(f"whatsapp.sent to={to}")
