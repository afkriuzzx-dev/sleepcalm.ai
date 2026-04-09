from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.db.session import get_db
from app.models.schemas import PlanResponse
from app.models.tables import SleepProfile, User
from app.services.coach import plan_summary

router = APIRouter(prefix="/api/plans", tags=["plans"])


@router.get("/today", response_model=PlanResponse)
def generate_plan(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    profile = db.query(SleepProfile).filter(SleepProfile.user_id == user.id).first()
    summary, routine, emergency = plan_summary(profile, user.language)
    return PlanResponse(summary=summary, routine=routine, emergency_note=emergency)
