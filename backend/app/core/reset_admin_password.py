
from getpass import getpass

from app.database.connection import SessionLocal
from app.models.user import User
from app.core.security import hash_password


def reset_admin_password():
    email = input("Admin email: ").strip().lower()
    new_password = getpass("Enter new password (minimum 12 characters): ")
    confirm_password = getpass("Confirm new password: ")

    if len(new_password) < 12:
        print("Error: Password must contain at least 12 characters.")
        return

    if new_password != confirm_password:
        print("Error: Passwords do not match.")
        return

    db = SessionLocal()

    try:
        admin = db.query(User).filter(
            User.email == email,
            User.role == "admin"
        ).first()

        if admin is None:
            print("Admin account not found.")
            return

        admin.password_hash = hash_password(new_password)
        db.commit()

        print("Admin password reset successfully!")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    reset_admin_password()
