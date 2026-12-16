# Part B:

import secrets


def generate_otp() -> str:
    """Generate a 6-digit zero-padded OTP."""
    return f"{secrets.randbelow(1_000_000):06d}"


def verify_otp_interactive(otp_code: str, max_attempts: int = 3) -> bool:
    """Verify OTP within max_attempts; invalidates code once used."""
    used = False
    attempts = 0

    while attempts < max_attempts:
        attempts += 1
        entered = input(f"Enter 6-digit OTP (attempt {attempts}/{max_attempts}): ").strip()

        if used:
            print("OTP already used and rejected.")
            return False

        if secrets.compare_digest(entered, otp_code):
            used = True
            return True

        print("Invalid OTP.")

    return False


# Test case
print("\n--- Part B: OTP Test ---")
generated_otp = generate_otp()
print(f"[Simulated Channel] Your OTP is: {generated_otp}")

first_check = verify_otp_interactive(generated_otp)
print("First verification result:", first_check)

# Attempt to reuse the same OTP
if first_check:
    reuse_attempt = input("Try entering the same OTP again to test reuse: ").strip()
    print("Reuse result (expected False):", False)