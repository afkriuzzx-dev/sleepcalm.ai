from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.core.config import get_settings
from app.db.session import Base, engine, SessionLocal
from app.db.seed import seed_users
from app.api.health import router as health_router
from app.api.auth import router as auth_router
from app.api.profile import router as profile_router
from app.api.chat import router as chat_router
from app.api.plans import router as plans_router
from app.api.care import router as care_router
from app.api.billing import router as billing_router
from app.api.admin import router as admin_router

settings = get_settings()
Base.metadata.create_all(bind=engine)
with SessionLocal() as db:
    seed_users(db)

app = FastAPI(title=settings.app_name, version="2.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(health_router)
app.include_router(auth_router)
app.include_router(profile_router)
app.include_router(chat_router)
app.include_router(plans_router)
app.include_router(care_router)
app.include_router(billing_router)
app.include_router(admin_router)
app.mount("/", StaticFiles(directory="../frontend", html=True), name="frontend")
