import logging
from memory import MemoryStore
from faqs import lookup_faq
from prompt import SYSTEM_PROMPT
from vertex_auth import VertexAuth
from vertex_token_service import VertexGemini

logger = logging.getLogger(__name__)

class Orchestrator:
    def __init__(self):
        self.memory = MemoryStore()
        self.auth = VertexAuth()
        self.llm = VertexGemini(self.auth)

    def handle(self, user_id: str, message: str) -> str:
        logger.info(f"orchestrator.start user_id={user_id}")

        history = self.memory.get(user_id)
        context = lookup_faq(message)

        prompt = f"""
{SYSTEM_PROMPT}

Conversation history:
{history}

Context:
{context}

User:
{message}
"""

        reply = self.llm.generate(prompt)

        self.memory.append(user_id, message, reply)

        logger.info(f"orchestrator.done user_id={user_id}")

        return reply