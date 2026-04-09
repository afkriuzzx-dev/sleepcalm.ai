from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.core.security import require_roles
from app.db.session import get_db
from app.models.schemas import AdminMetrics
from app.models.tables import User, ConversationMessage, CareTicket, Subscription

router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.get("/metrics", response_model=AdminMetrics)
def metrics(db: Session = Depends(get_db), _=Depends(require_roles("admin"))):
    total_users = db.query(func.count(User.id)).scalar() or 0
    total_messages = db.query(func.count(ConversationMessage.id)).scalar() or 0
    open_tickets = db.query(func.count(CareTicket.id)).filter(CareTicket.status == "open").scalar() or 0
    premium_users = db.query(func.count(Subscription.id)).filter(Subscription.tier == "premium").scalar() or 0
    return AdminMetrics(
        total_users=total_users,
        total_messages=total_messages,
        open_tickets=open_tickets,
        premium_users=premium_users,
    )
