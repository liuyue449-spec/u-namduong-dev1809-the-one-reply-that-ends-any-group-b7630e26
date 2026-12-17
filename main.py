"""The One Reply That Ends Any Group-Chat Argument — make.fun entry.

Writes a single message (25 words or fewer) to /output/entry.txt.
Revised draft (v2): v1 spelled the penalty out in a full sentence,
which read like a rulebook; v2 compresses it into a mock-official
ruling with three escalating costs — host, pay, explain the thread
to Grandma — so the cheapest move for everyone is silence. The
"Court adjourned" closer makes any follow-up message self-incriminating.
"""

import os

ENTRY = (
    "Final ruling: next message = you host, you pay, and you explain "
    "this thread to Grandma. Court adjourned."
)


def validate(text: str) -> None:
    """Fail loudly rather than submit an entry the gate would reject."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} chars, gate allows 280")
    if len(text.split()) > 25:
        raise ValueError(f"entry is {len(text.split())} words, limit is 25")
    if "\n" in text:
        raise ValueError("entry must be a single message")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
