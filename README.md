# Django AI Meeting Assistant

A Django REST Framework backend starter for organizing meetings, storing transcript segments, and tracking action items, with a service boundary for AI summaries.

## Features
- JWT authentication
- Meeting CRUD
- Transcript segment storage with timestamps and speaker labels
- Action item tracking and assignment
- Baseline extractive summary service (no external AI key required)
- PostgreSQL-ready configuration (SQLite by default)

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

API endpoints:
- `/api/token/`, `/api/token/refresh/`
- `/api/meetings/`
- `/api/segments/`
- `/api/action-items/`
- `POST /api/meetings/{id}/summarize/`

## AI integration
The current summarizer is a simple sentence-selection baseline. Connect a transcription provider and an LLM through `meetings/services.py`; keep provider keys in environment variables and add evaluation before using generated notes operationally.

## Status
Starter implementation. Audio transcription, provider integrations, background jobs, and production hardening are roadmap items. Run tests and review privacy/retention requirements before production use.
