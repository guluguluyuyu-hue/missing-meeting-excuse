#!/usr/bin/env python3
"""Write the missing-meeting excuse to /output/entry.txt, self-checking the gate."""

import os

ENTRY = (
    "Sorry, I remembered the meeting perfectly, just at the exact "
    "moment it ended, which felt very on brand."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert "\t" not in ENTRY, "entry must not contain tabs"
    assert "  " not in ENTRY, "entry must not contain double spaces"
    assert 1 <= len(ENTRY) <= 150, f"entry must be 1-150 chars, got {len(ENTRY)}"
    assert len(ENTRY.split()) <= 20, (
        f"entry must be at most 20 words, got {len(ENTRY.split())}"
    )
    # One sentence only: a single terminal period and no other sentence
    # punctuation hiding inside the line.
    assert ENTRY.endswith("."), "entry must end with a period"
    assert not any(c in ENTRY[:-1] for c in ".!?"), "entry must be one sentence"
    # Printable ASCII only: catches control chars / stray unicode, and keeps
    # char count equal to byte count so the 150 gate cannot be gamed by encoding.
    assert all(32 <= ord(c) <= 126 for c in ENTRY), "entry must be printable ASCII"
    data = ENTRY.encode("utf-8")  # raises if not encodable as UTF-8
    assert len(data) == len(ENTRY), "byte length must match char length"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Round-trip check: what landed on disk must be exactly the entry,
    # with no added newline or truncation.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == data, "written file must match entry exactly"
    print(
        f"wrote /output/entry.txt ({len(ENTRY)} chars, "
        f"{len(ENTRY.split())} words): {ENTRY}"
    )


if __name__ == "__main__":
    main()
