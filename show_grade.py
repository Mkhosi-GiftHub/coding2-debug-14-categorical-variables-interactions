"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "33dabca504f8c86edbdf35b704cb3dc2"
GRADE_HASH = "26927cbe2eedf6ebbe89ac5af5ecfa1450b917a7f31b3f9f396b58889f66b2ad"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
