# Part C:

import hashlib
import hmac
import secrets

ITERATIONS = 100_000


def create_mfa_user(username: str, password: str) -> dict:
    salt = secrets.token_bytes(16)
    pwd_hash = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    return {"username": username, "salt": salt, "hash": pwd_hash}


def check_password(user_record: dict, password: str) -> bool:
    derived = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        user_record["salt"],
        ITERATIONS,
    )
    return hmac.compare_digest(user_record["hash"], derived)


def issue_otp() -> str:
    return f"{secrets.randbelow(1_000_000):06d}"


def authenticate_mfa(user_record: dict, password: str, issued_otp: str, provided_otp: str) -> str:
    """Require both valid password and valid OTP to grant access."""
    password_ok = check_password(user_record, password)
    otp_ok = secrets.compare_digest(provided_otp.strip(), issued_otp)

    if password_ok and otp_ok:
        return "ACCESS GRANTED: Both password and OTP are valid."
    if not password_ok and not otp_ok:
        return "ACCESS DENIED: Both password and OTP are invalid."
    if not password_ok:
        return "ACCESS DENIED: Incorrect password."
    return "ACCESS DENIED: Incorrect OTP."


# Test the three required cases
account = create_mfa_user("student_demo", "CampusPass2026")
otp_for_session = issue_otp()

print("\n--- Part C: MFA Tests ---")
print(f"(Issued OTP for testing: {otp_for_session})")

# Case 1: Correct password + Correct OTP
print("Case 1 (Right pass + Right OTP):", authenticate_mfa(account, "CampusPass2026", otp_for_session, otp_for_session))

# Case 2: Correct password + Incorrect OTP
print("Case 2 (Right pass + Wrong OTP):", authenticate_mfa(account, "CampusPass2026", otp_for_session, "000000"))

# Case 3: Incorrect password + Correct OTP
print("Case 3 (Wrong pass + Right OTP):", authenticate_mfa(account, "WrongPass", otp_for_session, otp_for_session))