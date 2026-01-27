from twilio.rest import Client
import os
import logging

logger = logging.getLogger(__name__)

TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_FROM = os.getenv("TWILIO_WHATSAPP_FROM")

class TwilioWhatsAppClient:
    def __init__(self):
        if not TWILIO_ACCOUNT_SID or not TWILIO_AUTH_TOKEN or not TWILIO_WHATSAPP_FROM:
            raise RuntimeError("Twilio env vars not set")

        self.client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        self.from_number = TWILIO_WHATSAPP_FROM

    def send_message(self, to: str, text: str):
        msg = self.client.messages.create(
            from_=self.from_number,
            to=f"whatsapp:{to}",
            body=text
        )
        logger.info(f"twilio.sent sid={msg.sid} to={to}")
