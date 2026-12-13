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


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
