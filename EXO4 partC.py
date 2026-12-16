# Part C: Identity Federation

import time

TRUSTED_ISSUERS = {"https://idp.university-a.edu"}
EXPECTED_AUDIENCE = "https://sp.university-b.edu/shared-service"


def create_assertion(
    user_id: str,
    issuer: str,
    audience: str,
    expires_in_seconds: int = 60,
) -> dict:
    """Create a simulated identity assertion."""
    return {
        "user_id": user_id,
        "issuer": issuer,
        "audience": audience,
        "exp": time.time() + expires_in_seconds,
    }


def validate_assertion_at_sp(assertion: dict) -> tuple[bool, str]:
    """Validate issuer, audience, and expiration at University B's SP."""
    issuer = assertion.get("issuer")
    audience = assertion.get("audience")
    exp = assertion.get("exp", 0)

    if issuer not in TRUSTED_ISSUERS:
        return False, f"Rejected: untrusted issuer '{issuer}'."
    if audience != EXPECTED_AUDIENCE:
        return False, f"Rejected: incorrect audience '{audience}'."
    if time.time() > exp:
        return False, "Rejected: assertion has expired."

    return True, f"Accepted: federated access granted for user '{assertion.get('user_id')}'."


print("\n--- Part C: Identity Federation Tests ---")

# Valid assertion from University A for University B's service
valid_assertion = create_assertion(
    user_id="student_a01@university-a.edu",
    issuer="https://idp.university-a.edu",
    audience="https://sp.university-b.edu/shared-service",
    expires_in_seconds=60,
)
print("Valid test:", validate_assertion_at_sp(valid_assertion))

# 1. Unknown issuer
bad_issuer = create_assertion(
    user_id="attacker@unknown.edu",
    issuer="https://idp.unknown-org.edu",
    audience="https://sp.university-b.edu/shared-service",
    expires_in_seconds=60,
)
print("Unknown issuer test:", validate_assertion_at_sp(bad_issuer))

# 2. Incorrect audience
bad_audience = create_assertion(
    user_id="student_a01@university-a.edu",
    issuer="https://idp.university-a.edu",
    audience="https://sp.another-service.edu",
    expires_in_seconds=60,
)
print("Incorrect audience test:", validate_assertion_at_sp(bad_audience))

# 3. Expired assertion
expired_assertion = create_assertion(
    user_id="student_a01@university-a.edu",
    issuer="https://idp.university-a.edu",
    audience="https://sp.university-b.edu/shared-service",
    expires_in_seconds=-5,
)
print("Expired assertion test:", validate_assertion_at_sp(expired_assertion))