# Part A:

import hashlib
import hmac
import secrets

ITERATIONS = 100_000


def create_user(username: str, password: str) -> dict:
    """Create a user record storing only a random salt and PBKDF2-HMAC-SHA256 hash."""
    salt = secrets.token_bytes(16)
    pwd_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS,
    )
    return {
        "username": username,
        "salt": salt,
        "hash": pwd_hash,
    }


def verify_password(user_record: dict, candidate_password: str) -> bool:
    """Verify candidate password using constant-time comparison."""
    candidate_hash = hashlib.pbkdf2_hmac(
        "sha256",
        candidate_password.encode("utf-8"),
        user_record["salt"],
        ITERATIONS,
    )
    return hmac.compare_digest(user_record["hash"], candidate_hash)


# Test cases
user_db = create_user("alice_test", "TestPass123!")

print("--- Part A: Password Tests ---")
print("Correct password:", verify_password(user_db, "TestPass123!"))
print("Incorrect password:", verify_password(user_db, "WrongPass999!"))