from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.db.session import get_db
from app.models.schemas import CheckoutResponse
from app.models.tables import Subscription, User
from app.services.billing import create_checkout

router = APIRouter(prefix="/api/billing", tags=["billing"])


@router.post("/checkout", response_model=CheckoutResponse)
def checkout(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    url, mode = create_checkout(user.email)
    sub = Subscription(user_id=user.id, tier="premium", provider=mode, status="pending")
    db.add(sub)
    db.commit()
    return CheckoutResponse(checkout_url=url, mode=mode)
