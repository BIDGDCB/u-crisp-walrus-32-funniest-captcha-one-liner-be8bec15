"""Entry for u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.

A one-liner CAPTCHA joke written to /output/entry.txt. Structure: system
voice ("Verification accepted"), the insult ("alleged human"), the reversal
(the bus schedule is worse at buses than you are), and a deadpan expiry
("nine minutes" — specific enough to sound like a real session timeout).
The assert enforces the 200-character limit before writing.

Design note (revision): the semicolon is load-bearing — it keeps the expiry
in the same flat system voice instead of letting it read as a separate
punchline, and "alleged" does the character work in one word: the machine
accepts the answer while still doubting the person who gave it.
"""
import os

ENTRY = 'Verification accepted, alleged human: you found every bus, which is more than our bus schedule has ever done; trust expires in nine minutes.'
LIMIT = 200

def main() -> None:
    # Write ENTRY verbatim with no trailing newline, so the file content is
    # exactly the one-liner whose length was just checked.
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
