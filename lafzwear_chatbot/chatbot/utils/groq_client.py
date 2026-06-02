"""
chatbot/utils/groq_client.py
Uses the official Groq Python SDK to avoid Cloudflare blocking.
"""

import logging
from django.conf import settings
from .dataset_loader import get_system_prompt

logger = logging.getLogger('chatbot')

MAX_HISTORY_TURNS = 10


def _trim_history(history: list[dict]) -> list[dict]:
    if len(history) > MAX_HISTORY_TURNS * 2:
        return history[-(MAX_HISTORY_TURNS * 2):]
    return history


def get_groq_response(user_message: str, conversation_history: list[dict]) -> dict:
    """
    Sends message to Groq using the official SDK.
    Returns: {"success": bool, "message": str, "error": str | None}
    """
    api_key = settings.GROQ_API_KEY
    if not api_key:
        logger.error("GROQ_API_KEY is not set")
        return {
            "success": False,
            "message": "I'm having trouble connecting right now. Please contact us on WhatsApp or Instagram @LafzWear.",
            "error": "API key not configured",
        }

    try:
        from groq import Groq

        client = Groq(api_key=api_key)

        trimmed_history = _trim_history(conversation_history)

        messages = [
            {"role": "system", "content": get_system_prompt()},
            *trimmed_history,
            {"role": "user", "content": user_message},
        ]

        response = client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=messages,
            max_tokens=512,
            temperature=0.4,
            top_p=0.9,
        )

        bot_reply = response.choices[0].message.content.strip()
        logger.info("Groq response OK | model=%s | tokens=%s",
                    response.model, response.usage.total_tokens)
        return {"success": True, "message": bot_reply, "error": None}

    except Exception as e:
        logger.error("Groq error: %s", str(e))
        return {
            "success": False,
            "message": "I'm having a little trouble right now. Please try again or contact us on WhatsApp 😊",
            "error": str(e),
        }