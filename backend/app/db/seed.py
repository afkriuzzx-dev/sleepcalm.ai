from sqlalchemy.orm import Session
from app.models.tables import User
from app.core.security import hash_password


def seed_users(db: Session) -> None:
    seeds = [
        ("admin@example.com", "Admin User", "admin", "admin123"),
        ("therapist@example.com", "Therapist User", "therapist", "therapist123"),
    ]

    for email, name, role, password in seeds:
        exists = db.query(User).filter(User.email == email).first()
        if not exists:
            db.add(User(
                email=email,
                full_name=name,
                role=role,
                password_hash=hash_password(password)
            ))
    db.commit()