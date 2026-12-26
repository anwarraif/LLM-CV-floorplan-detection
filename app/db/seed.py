"""
Seed script: creates the first admin user.
Run with: python -m app.db.seed  (from backend/ directory)
"""
import os
import uuid
from datetime import datetime
from sqlalchemy import select
from app.db.database import SessionLocal
from app.db.models import User
from app.middleware.auth import hash_password

def _required_env(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit(f"[Seed] Environment variable {name} is required")
    return value


ADMIN_NAME = "System Admin"
ADMIN_ROLE = "admin"


def seed():
    admin_email = _required_env("ADMIN_EMAIL")
    admin_password = _required_env("ADMIN_PASSWORD")
    print("[Seed] Connecting to database...")
    db = SessionLocal()
    try:
        existing = db.execute(select(User).where(User.email == admin_email)).scalar_one_or_none()

        if existing:
            print(f"[Seed] Admin user already exists: {admin_email}")
            return

        admin = User(
            id=uuid.uuid4(),
            email=admin_email,
            password_hash=hash_password(admin_password),
            full_name=ADMIN_NAME,
            role=ADMIN_ROLE,
            is_active=True,
            created_at=datetime.utcnow(),
        )
        db.add(admin)
        db.commit()
        print(f"[Seed] Admin user created: {admin_email}")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
