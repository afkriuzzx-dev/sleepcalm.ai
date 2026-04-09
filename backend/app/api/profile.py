from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.db.session import get_db
from app.models.schemas import ProfilePayload
from app.models.tables import SleepProfile, User

router = APIRouter(prefix="/api/profile", tags=["profile"])


@router.get("")
def get_profile(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(SleepProfile).filter(SleepProfile.user_id == user.id).first()
    return {
        "user": {"full_name": user.full_name, "email": user.email, "language": user.language, "role": user.role},
        "profile": {
            "sleep_hours": getattr(profile, "sleep_hours", None),
            "bedtime": getattr(profile, "bedtime", None),
            "wake_time": getattr(profile, "wake_time", None),
            "issue_type": getattr(profile, "issue_type", None),
            "caffeine": getattr(profile, "caffeine", None),
            "stress_level": getattr(profile, "stress_level", None),
            "notes": getattr(profile, "notes", None),
        },
    }


@router.post("")
def upsert_profile(payload: ProfilePayload, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(SleepProfile).filter(SleepProfile.user_id == user.id).first()
    if not profile:
        profile = SleepProfile(user_id=user.id)
        db.add(profile)
    for field, value in payload.model_dump().items():
        if field == "language":
            user.language = value or user.language
        elif value is not None:
            setattr(profile, field, value)
    db.commit()
    return {"message": "Profile saved"}
