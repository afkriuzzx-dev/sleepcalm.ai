import stripe
from app.core.config import get_settings


def create_checkout(email: str) -> tuple[str, str]:
    settings = get_settings()
    if settings.stripe_secret_key and settings.stripe_price_id:
        stripe.api_key = settings.stripe_secret_key
        session = stripe.checkout.Session.create(
            mode="subscription",
            line_items=[{"price": settings.stripe_price_id, "quantity": 1}],
            success_url=f"{settings.app_base_url}/?paid=1",
            cancel_url=f"{settings.app_base_url}/?canceled=1",
            customer_email=email,
        )
        return session.url, "stripe"
    return f"{settings.app_base_url}/?mock_checkout=1", "mock"
