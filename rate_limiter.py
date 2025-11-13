"""
Simple in-memory rate limiter.
User limit: 10 requests per window (test expects 10).
Guest limit: 5 requests per window.
Window: 60 seconds.
"""

import time

class RateLimiter:
    def __init__(self, guest_limit=5, user_limit=10, window_seconds=60):
        self.guest_limit = guest_limit
        self.user_limit = user_limit
        self.window_seconds = window_seconds
        self.store = {}  # token -> {"count": n, "window_start": ts}

    def _get_limit(self, is_guest: bool):
        return self.guest_limit if is_guest else self.user_limit

    def check_and_consume(self, token: str, is_guest: bool = True):
        """
        Check current window and consume one allowance if allowed.
        Returns (allowed: bool, remaining: int)
        """
        now = time.time()
        rec = self.store.get(token)
        limit = self._get_limit(is_guest)

        if not rec:
            self.store[token] = {"count": 1, "window_start": now}
            return True, limit - 1

        window_start = rec["window_start"]
        if now - window_start > self.window_seconds:
            # reset window
            self.store[token] = {"count": 1, "window_start": now}
            return True, limit - 1

        # still in same window
        if rec["count"] >= limit:
            return False, 0
        rec["count"] += 1
        remaining = limit - rec["count"]
        return True, remaining

    def reset(self):
        """Reset limiter store - useful for tests."""
        self.store = {}
