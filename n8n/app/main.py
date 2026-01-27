# -------- stdlib --------
import logging
from dotenv import load_dotenv

# Load .env BEFORE anything else touches os.getenv
load_dotenv()

# -------- third-party --------
from fastapi import FastAPI
from pydantic import BaseModel

# -------- internal --------
from core.orchestrator import Orchestrator
from config.logging import setup_logging
from app.api.whatsapp import router as whatsapp_router


# -------- logging setup --------
setup_logging()
logger = logging.getLogger(__name__)

# -------- app wiring --------
app = FastAPI()
agent = Orchestrator()

app.include_router(whatsapp_router)


# -------- models --------
class ChatRequest(BaseModel):
    user_id: str
    message: str


# -------- routes --------
@app.post("/chat")
def chat(req: ChatRequest):
    logger.info(f"user_id={req.user_id} message={req.message}")

    reply = agent.handle(req.user_id, req.message)

    logger.info(f"user_id={req.user_id} reply={reply[:120]}")

    return {"reply": reply}


@app.get("/health")
def health():
    return {"status": "ok"}
