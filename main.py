"""Entry for u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15: writes the judged text to /output/entry.txt."""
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
