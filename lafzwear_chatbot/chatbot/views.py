"""
chatbot/views.py
Handles the chat UI page and the AJAX chat API endpoint.
"""

import json
import logging
from django.http import JsonResponse, HttpRequest
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt

from .utils.groq_client import get_groq_response

logger = logging.getLogger('chatbot')

# ─── Session key ─────────────────────────────────────────────────────────────
SESSION_KEY = 'lw_chat_history'
MAX_SESSION_TURNS = 20   # keep last 20 turns in session


def chat_page(request: HttpRequest):
    """Renders the main chat UI."""
    return render(request, 'chatbot/chat.html')


@require_http_methods(["POST"])
@csrf_exempt   # CSRF handled via fetch header in production; swap for proper CSRF in prod
def chat_api(request: HttpRequest):
    """
    POST /api/chat/
    Body: {"message": "..."}
    Returns: {"success": bool, "message": "...", "error": "..."}
    """
    try:
        body = json.loads(request.body)
        user_message = body.get('message', '').strip()
    except (json.JSONDecodeError, AttributeError):
        return JsonResponse({'success': False, 'message': 'Invalid request.'}, status=400)

    if not user_message:
        return JsonResponse({'success': False, 'message': 'Message cannot be empty.'}, status=400)

    if len(user_message) > 1000:
        return JsonResponse({'success': False,
                             'message': 'Message too long. Please keep it under 1000 characters.'}, status=400)

    # Load conversation history from session
    history: list[dict] = request.session.get(SESSION_KEY, [])

    logger.info("Chat request | session=%s | message=%s", request.session.session_key, user_message[:80])

    # Call Groq
    result = get_groq_response(user_message, history)

    if result['success']:
        # Update session history
        history.append({"role": "user",      "content": user_message})
        history.append({"role": "assistant", "content": result['message']})
        # Trim to last MAX_SESSION_TURNS pairs
        if len(history) > MAX_SESSION_TURNS * 2:
            history = history[-(MAX_SESSION_TURNS * 2):]
        request.session[SESSION_KEY] = history
        request.session.modified = True

    return JsonResponse(result)


@require_http_methods(["POST"])
@csrf_exempt
def clear_chat(request: HttpRequest):
    """POST /api/chat/clear/  — Clears conversation history from session."""
    request.session.pop(SESSION_KEY, None)
    logger.info("Chat cleared | session=%s", request.session.session_key)
    return JsonResponse({'success': True, 'message': 'Conversation cleared.'})
