import hashlib
import os

TEXT = (
    "Rent-a-Shadow Day: borrow a friend's shadow for one minute, "
    "pay rent with one honest compliment, and move out before it moves."
)


EXPECTED_BYTES = 126
EXPECTED_SHA256 = "b7ae47271cd6c8d5b02474cd032575e7647eac9d7f328b13412dc90e2372d26d"


def main():
    data = TEXT.encode("utf-8")
    assert 1 <= len(TEXT) <= 140
    assert len(data) == EXPECTED_BYTES
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
