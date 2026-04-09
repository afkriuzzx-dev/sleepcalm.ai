from sqlalchemy.orm import Session
from app.models.tables import CareTicket, User


def create_ticket(db: Session, user: User, severity: str, summary: str) -> CareTicket:
    ticket = CareTicket(user_id=user.id, severity=severity, summary=summary)
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket
