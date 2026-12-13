"""AI Coworker One-Liner Sprint.

Writes the single coworker line to /output/entry.txt: a daily
reminder is scheduled for the office plant, and the plant dies
fully informed.
"""

import os

ENTRY = (
    "My AI coworker scheduled a daily reminder to water the "
    "office plant. The plant died fully informed."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 120


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-120 chars, not blank."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-120")
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    line = check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
