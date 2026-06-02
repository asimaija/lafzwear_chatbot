# LafzWear Chatbot 🤖👕

> AI-powered customer support for LafzWear — Pakistan's #1 custom shirt brand.

## Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 4.2 |
| AI / LLM | Groq API (LLaMA 3.3 70B) — **Free tier** |
| Knowledge Base | lafzwear.csv (120 FAQ entries) |
| Frontend | Vanilla HTML/CSS/JS — No framework needed |
| Static Files | WhiteNoise |
| Sessions | Django sessions (SQLite) |

---

## Quick Start

### 1. Get a Free Groq API Key
1. Go to https://console.groq.com/
2. Sign up (free)
3. Create an API key

### 2. Setup Project

```bash
# Windows
cd lafzwear_chatbot
python setup.py

# Mac / Linux
cd lafzwear_chatbot
python3 setup.py
```

### 3. Add Your API Key

Open `.env` and fill in:

```env
GROQ_API_KEY=gsk_your_key_here
DJANGO_SECRET_KEY=any-long-random-string
DEBUG=True
```

### 4. Run

```bash
# Windows
venv\Scripts\python manage.py runserver

# Mac/Linux
venv/bin/python manage.py runserver
```

Open: **http://127.0.0.1:8000/**

---

## Project Structure

```
lafzwear_chatbot/
├── lafzwear/               # Django project config
│   ├── settings.py         # All settings (reads from .env)
│   ├── urls.py             # Root URL router
│   └── wsgi.py
│
├── chatbot/                # Main app
│   ├── views.py            # chat_page, chat_api, clear_chat
│   ├── urls.py             # /  /api/chat/  /api/chat/clear/
│   ├── apps.py
│   ├── utils/
│   │   ├── dataset_loader.py   # Loads CSV → system prompt
│   │   └── groq_client.py      # Groq API wrapper
│   └── templates/chatbot/
│       └── chat.html           # Full chat UI (dark gold theme)
│
├── dataset/
│   └── lafzwear.csv        # 120-entry FAQ knowledge base
│
├── logs/
│   └── chatbot.log         # Rotating log file
│
├── static/                 # Static assets
├── .env                    # Your secrets (never commit this!)
├── .env.example            # Template
├── manage.py
├── requirements.txt
└── setup.py                # One-click setup script
```

---

## API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/` | Chat UI |
| POST | `/api/chat/` | Send message, get AI reply |
| POST | `/api/chat/clear/` | Clear conversation history |

### Chat API

**Request:**
```json
POST /api/chat/
{ "message": "What are your shirt prices?" }
```

**Response:**
```json
{ "success": true, "message": "All custom designed shirts are priced at Rs. 1,999...", "error": null }
```

---

## Configuration (`.env`)

| Variable | Default | Description |
|----------|---------|-------------|
| `DJANGO_SECRET_KEY` | — | Required in production |
| `DEBUG` | `True` | Set `False` in production |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1` | Comma-separated hosts |
| `GROQ_API_KEY` | — | **Required** — from console.groq.com |
| `GROQ_MODEL` | `llama-3.3-70b-versatile` | Any Groq model |

---

## Production Deployment

```bash
# Set environment variables
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
DJANGO_SECRET_KEY=very-long-random-secret

# Collect static
python manage.py collectstatic

# Run with gunicorn
pip install gunicorn
gunicorn lafzwear.wsgi:application --bind 0.0.0.0:8000
```
