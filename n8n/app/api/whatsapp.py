from fastapi import APIRouter, Request, Form
from core.orchestrator import Orchestrator
from infra.twilio_client import TwilioWhatsAppClient
import logging

router = APIRouter()
agent = Orchestrator()
wa = TwilioWhatsAppClient()
logger = logging.getLogger(__name__)

@router.post("/whatsapp")
async def whatsapp_webhook(
    From: str = Form(...),
    Body: str = Form(...)
):
    # From looks like: whatsapp:+9198xxxxxxx
    user_id = From.replace("whatsapp:", "")
    text = Body

    logger.info(f"whatsapp.in user_id={user_id} message={text}")

    reply = agent.handle(user_id, text)

    wa.send_message(user_id, reply)

    logger.info(f"whatsapp.out user_id={user_id} reply={reply[:120]}")

    return "OK"
