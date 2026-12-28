"""Wi-Fi drops at 99 percent: the router's excuse.

Writes one line to /output/entry.txt: the router claims
the last percent is loading elsewhere and frames the
drop as a cliffhanger the user somehow asked for.
"""
import os

ENTRY = (
    "At 99% I am legally a cliffhanger: the last percent "
    "is loading in another building, please hold while I "
    "pretend this was your idea."
)
MAX_CHARS = 180  # gate: 1-180 characters, one line


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry length out of range")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
