"""Entry for u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.

A one-liner CAPTCHA joke written to /output/entry.txt. Structure: system
voice ("Verification accepted"), the insult ("alleged human"), the reversal
(the bus schedule is worse at buses than you are), and a deadpan expiry
("nine minutes" — specific enough to sound like a real session timeout).
The assert enforces the 200-character limit before writing.
"""
import os

ENTRY = 'Verification accepted, alleged human: you found every bus, which is more than our bus schedule has ever done; trust expires in nine minutes.'
LIMIT = 200

def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
