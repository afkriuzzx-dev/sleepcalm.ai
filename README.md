# Sleep Calm Premium AI

A professional production-style starter for an AI sleep and anxiety support product.

## What this version adds
- JWT auth with signup/login
- role-based users (`user`, `admin`, `therapist`)
- richer sleep profile + care tickets
- admin dashboard APIs
- multilingual response templates (`en`, `hi`)
- browser voice input/output support
- therapist handoff workflow
- Stripe checkout session endpoint (real or mock mode)
- safer coaching system with escalation guardrails
- Docker + local dev instructions

## Important safety note
This app is a wellness support product, not a medical diagnosis system and not an emergency service.
It includes crisis language detection and escalation messaging, but it should not claim to replace licensed care.

## Quick start

### 1) Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 2) Open app
Visit:
```text
http://localhost:8000
```

## Demo accounts
If you run the seeded DB, the backend creates:
- admin@example.com / Admin@123
- therapist@example.com / Therapist@123

## Environment variables
See `backend/.env.example`

## Real integrations
### Stripe
Set in `.env`:
```env
STRIPE_SECRET_KEY=sk_test_xxx
STRIPE_PRICE_ID=price_xxx
APP_BASE_URL=http://localhost:8000
```
Without Stripe keys, checkout falls back to a mock payment URL for demo use.

### OpenAI-compatible LLM
Set:
```env
OPENAI_API_KEY=your_key
OPENAI_MODEL=gpt-4.1-mini
```
If omitted, the app uses the internal rule-based coach.

## Main folders
- `backend/app/api` – routes
- `backend/app/core` – settings, auth
- `backend/app/db` – DB setup + seed
- `backend/app/models` – SQLAlchemy models + Pydantic schemas
- `backend/app/services` – coaching, safety, billing, i18n, therapist workflow
- `frontend/` – professional single-page app dashboard

## Features status
### Working now
- signup/login
- profile save
- chat
- plan generation
- admin metrics
- therapist handoff tickets
- mock/real Stripe checkout bootstrap
- voice input/output in supported browsers
- Hindi/English interface switching

### Scaffolded for expansion
- WhatsApp/SMS reminders
- real therapist assignment engine
- EMR integration
- native mobile wrapper
- advanced analytics pipeline
- RAG knowledge base

## Suggested production upgrades
- PostgreSQL + Alembic migrations
- Redis queues
- secure secrets manager
- rate limiting and audit logs
- Sentry / OpenTelemetry
- stronger moderation + red-team review
- encrypted PHI/PII handling if moving into regulated care
