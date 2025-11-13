"""
Simple in-memory session manager.
token -> {user_id, is_guest, created_at}
"""

import time

class SessionManager:
    def __init__(self):
        self.sessions = {}

    def create_session(self, token: str, user_id: str, is_guest: bool = True):
        self.sessions[token] = {
            "user_id": user_id,
            "is_guest": is_guest,
            "created_at": time.time()
        }

    def has_session(self, token: str) -> bool:
        return token in self.sessions

    def get_user_id(self, token: str):
        return self.sessions.get(token, {}).get("user_id")

    def is_guest(self, token: str) -> bool:
        return self.sessions.get(token, {}).get("is_guest", True)

    def invalidate_session(self, token: str):
        if token in self.sessions:
            del self.sessions[token]

    def reset(self):
        self.sessions = {}