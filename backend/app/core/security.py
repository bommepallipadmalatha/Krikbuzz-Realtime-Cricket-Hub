import os
from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash


# Password hashing using Argon2
password_hasher = PasswordHash.recommended()

# JWT configuration
ENVIRONMENT = os.getenv("ENVIRONMENT", "development").lower()

SECRET_KEY = os.getenv("JWT_SECRET_KEY")

if ENVIRONMENT == "production":
    if not SECRET_KEY or len(SECRET_KEY) < 32:
        raise RuntimeError(
            "A secure JWT_SECRET_KEY of at least 32 characters "
            "must be configured in production."
        )
else:
    SECRET_KEY = SECRET_KEY or "local-development-secret-change-before-deployment"

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60


def hash_password(password: str) -> str:
    """Convert a plain password into a secure hash."""
    return password_hasher.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    """Check whether the entered password matches the stored hash."""
    return password_hasher.verify(password, hashed_password)


def create_access_token(data: dict) -> str:
    """Create a signed JWT access token."""
    payload = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload.update({"exp": expire})

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


def decode_access_token(token: str) -> dict:
    """Verify and decode a JWT access token."""
    return jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )
