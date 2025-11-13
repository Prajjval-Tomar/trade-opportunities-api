from fastapi import FastAPI, Request, Depends, HTTPException, status
from fastapi.responses import JSONResponse
import os
from dotenv import load_dotenv
from datetime import datetime
from security import create_access_token, create_guest_token, verify_token, session_manager
from rate_limiter import RateLimiter
from ai_analysis import analyze_sector  

load_dotenv()

app = FastAPI(title="Trade Opportunities API", version="1.0.0")

# In-memory managers
rate_limiter = RateLimiter()  # user_limit=10 by default
sessions = session_manager  


# -----------------------------
# Middleware: extract token and apply rate limiting (when token provided)
# -----------------------------
@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    """
    Middleware tries to read Authorization header, and if a token is present,
    applies rate limiting using RateLimiter and SessionManager.
    If token missing we don't apply per-token rate limit (but analyze route will require auth).
    """
    auth = request.headers.get("authorization")
    token = None
    is_guest = True

    if auth and auth.lower().startswith("bearer "):
        token = auth.split(" ", 1)[1].strip()
        # figure out if token is JWT
        payload = verify_token(token)
        if payload:
            # authenticated user
            is_guest = False
        else:
            # could be guest token; check session manager
            if sessions.has_session(token):
                is_guest = sessions.is_guest(token)
            else:
                # token invalid -> return 401 early
                return JSONResponse(status_code=401, content={"detail": "Invalid token"})

        # apply rate limiting
        allowed, remaining = rate_limiter.check_and_consume(token, is_guest=is_guest)
        if not allowed:
            return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"})

        # attach rate limit info in request.state for handlers to use
        request.state.rate_limit_remaining = remaining
        request.state.token = token
        request.state.is_guest = is_guest

    # proceed normally (no token -> some endpoints may still require auth)
    response = await call_next(request)
    return response

# Root, health, auth endpoints-
@app.get("/")
async def root():
    return {
        "message": "Welcome to Trade Opportunities API",
        "version": "1.0.0",
        "description": "Analyze market data and get trade opportunity insights",
        "endpoints": {
            "docs": "/docs",
            "login": "POST /auth/login",
            "guest_login": "POST /auth/guest",
            "logout": "GET /auth/logout",
            "analyze": "GET /analyze/{sector}",
            "health": "GET /health",
        },
    }


@app.get("/health")
async def health(request: Request):
    ts = datetime.utcnow().isoformat()
    return {"status": "healthy", "timestamp": ts, "service": "Trade Opportunities API"}


@app.post("/auth/guest")
async def auth_guest():
    """Create guest session token (in-memory)."""
    return create_guest_token()


@app.post("/auth/login")
async def auth_login(payload: dict):
    """
    Accept JSON body with username and password.
    For this assignment, we use a simple hard-coded credential for tests:
      username: testuser
      password: testpass123
    """
    username = payload.get("username")
    password = payload.get("password")
    if not username or not password:
        raise HTTPException(status_code=400, detail="Missing username or password")

    if username == "testuser" and password == "testpass123":
        token = create_access_token({"sub": username})
        return token
    else:
        raise HTTPException(status_code=401, detail="Invalid username or password")


@app.get("/auth/logout")
async def auth_logout(request: Request):
    """
    Invalidate session token.
    The client must send Authorization: Bearer <token>
    """
    auth = request.headers.get("authorization")
    if not auth or not auth.lower().startswith("bearer "):
        raise HTTPException(status_code=401, detail="Missing Authorization header")

    token = auth.split(" ", 1)[1].strip()
    if sessions.has_session(token):
        sessions.invalidate_session(token)
        return {"detail": "Logged out"}
    else:
        raise HTTPException(status_code=401, detail="Invalid token")

# Analyze endpoint (Gemini + DuckDuckGo)
@app.get("/analyze/{sector}")
async def analyze(sector: str, request: Request):
    """
    Analyze a sector using DuckDuckGo data and Gemini AI.
    Requires Authorization header (middleware validated token).
    """
    token = getattr(request.state, "token", None)
    if not token:
        raise HTTPException(status_code=401, detail="Authentication required")

    if not sector or len(sector) < 2:
        raise HTTPException(status_code=400, detail="Sector name too short")

    analysis = await analyze_sector(sector)

    return {
        "sector": analysis["sector"],
        "ai_summary": analysis["ai_summary"],
        "news": analysis["market_news"],
        "rate_limit_remaining": getattr(request.state, "rate_limit_remaining", None)
    }
