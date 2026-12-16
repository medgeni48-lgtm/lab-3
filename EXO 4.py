# Part B: Local SSO Simulation

import secrets
import time

TEST_USERS = {
    "alice": "CampusPass123",
}

# Active sessions: token -> {"username": str, "expires_at": float}
active_sessions = {}


def idp_login(username: str, password: str, ttl_seconds: int = 30) -> str | None:
    """Authenticate test user at IdP and return a session token."""
    if TEST_USERS.get(username) != password:
        return None

    token = secrets.token_urlsafe(16)
    active_sessions[token] = {
        "username": username,
        "expires_at": time.time() + ttl_seconds,
    }
    return token


def verify_session(token: str | None) -> str | None:
    """Return username if token exists and has not expired; otherwise None."""
    if not token:
        return None
    session = active_sessions.get(token)
    if not session:
        return None
    if time.time() > session["expires_at"]:
        return None
    return session["username"]


def moodle_service(token: str | None) -> str:
    user = verify_session(token)
    if not user:
        return "Moodle: ACCESS DENIED (missing, invalid, or expired token)."
    return f"Moodle: ACCESS GRANTED for '{user}'."


def library_portal_service(token: str | None) -> str:
    user = verify_session(token)
    if not user:
        return "Library Portal: ACCESS DENIED (missing, invalid, or expired token)."
    return f"Library Portal: ACCESS GRANTED for '{user}'."


print("--- Part B: Local SSO Tests ---")
sso_token = idp_login("alice", "CampusPass123", ttl_seconds=2)

# 1. Access both services with valid token
print(moodle_service(sso_token))
print(library_portal_service(sso_token))

# 2. Missing and invalid tokens
print(moodle_service(None))
print(library_portal_service("invalid_token_xyz"))

# 3. Expired token (wait 3 seconds)
time.sleep(3)
print(moodle_service(sso_token))
print(library_portal_service(sso_token))