"""
JWT creation and verification helper.
Creates JWT tokens and verifies them.
Stores session info via the SessionManager (in-memory).
"""

import os
from datetime import datetime, timedelta
from jose import jwt, JWTError
from typing import Optional, Dict

from session_manager import SessionManager

# load from env if present, else default for local testing
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production-12345")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60))

session_manager = SessionManager()

def create_access_token(data: Dict[str, str]) -> Dict[str, object]:
    """
    Create JWT access token and register session.
    Returns dict with access_token and token_type (so tests receive access_token).
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    # store session for rate limiting / logout (treat as authenticated user)
    user_id = data.get("sub", "unknown_user")
    session_manager.create_session(token, user_id, is_guest=False)
    return {"access_token": token, "token_type": "bearer", "expires_in": ACCESS_TOKEN_EXPIRE_MINUTES * 60}


def verify_token(token: str) -> Optional[Dict]:
    """
    Verify a JWT token. Return payload dict on valid token, else None.
    (We choose to return None rather than raising to let callers handle 401.)
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None


def create_guest_token() -> Dict[str, object]:
    """
    Create a simple guest token (not a JWT). Stored in session manager.
    Guests have lower quotas.
    """
    import secrets
    token = "guest_" + secrets.token_hex(16)
    session_manager.create_session(token, user_id="guest_user", is_guest=True)
    return {"access_token": token, "token_type": "guest", "expires_in": 60 * 30}
