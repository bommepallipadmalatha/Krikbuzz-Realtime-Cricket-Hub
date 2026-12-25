
import os
from getpass import getpass

from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.models.user import User
from app.core.security import hash_password


def create_admin():
    print("\n=== Krikbuzz Live Admin Setup ===")

    name = input("Enter admin name: ").strip()
    email = input("Enter admin email: ").strip().lower()
    password = getpass("Enter admin password (minimum 12 characters): ")

    if not name or len(name) < 2:
        print("Error: Enter a valid name.")
        return

    if not email or "@" not in email:
        print("Error: Enter a valid email.")
        return

    if len(password) < 12:
        print("Error: Password must contain at least 12 characters.")
        return

    db: Session = SessionLocal()

    try:
        existing_user = db.query(User).filter(
            User.email == email
        ).first()

        if existing_user:
            print("Error: This email is already registered.")
            print("No account role was changed.")
            return

        admin = User(
            name=name,
            email=email,
            password_hash=hash_password(password),
            role="admin"
        )

        db.add(admin)
        db.commit()

        print("\nAdmin account created successfully!")
        print("Email:", email)
        print("Role: admin")

    except Exception:
        db.rollback()
        print("Unable to create admin account.")
        raise

    finally:
        db.close()


if __name__ == "__main__":
    create_admin()
