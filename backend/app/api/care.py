from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.security import get_current_user, require_roles
from app.db.session import get_db
from app.models.schemas import CareTicketOut
from app.models.tables import CareTicket, User
from app.services.tickets import create_ticket

router = APIRouter(prefix="/api/care", tags=["care"])


@router.post("/handoff")
def handoff(summary: dict, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ticket = create_ticket(db, user, severity=summary.get("severity", "normal"), summary=summary.get("summary", "Requested support"))
    return {"message": "Handoff created", "ticket_id": ticket.id}


@router.get("/tickets", response_model=list[CareTicketOut])
def list_tickets(db: Session = Depends(get_db), _=Depends(require_roles("admin", "therapist"))):
    tickets = db.query(CareTicket).order_by(CareTicket.created_at.desc()).all()
    return tickets
