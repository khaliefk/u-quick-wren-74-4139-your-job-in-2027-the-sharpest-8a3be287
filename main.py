#!/usr/bin/env python3
"""Write one line about what AI does to a job by 2027.

The program holds a short list of candidate lines, checks every one of
them against the bounty gate, and writes the chosen line to
/output/entry.txt. When /output cannot be used it falls back to
./entry.txt in the current directory. Standard library only, no
randomness, no clock, no network: two runs write identical bytes.
"""

from pathlib import Path

CANDIDATES = (
    "By 2027 on-call engineers will get paged at 3am for outages caused by AI fixes that already marked the ticket resolved.",
    "By 2027 electricians will charge extra to undo smart-home wiring AI talked a homeowner through at midnight from a blurry photo.",
    "By 2027 support agents will only get the callers who screamed at a chatbot for 20 minutes and now want a human to blame.",
    "By 2027 junior devs will take the blame in standup for AI's confident Friday merge to main that nobody actually reviewed.",
    "By 2027 teachers will use AI to grade essays AI wrote, then sit through parent meetings pretending a human read them.",
    "By 2027 paralegals will bill clients to check AI case citations that sound perfect until someone tries to open one.",
    "By 2027 accountants will spend tax season undoing AI bookkeeping that filed every coffee run as a capital expense.",
    "By 2027 recruiters will use AI to reject AI-written resumes, then send rejection emails about valuing human connection.",
    "By 2027 coding agents will be kept around mainly to sign the postmortem for outages a faster model caused before lunch.",
)

FINAL = CANDIDATES[0]


def check_entry(text: str) -> None:
    """Raise ValueError unless text passes the bounty gate.

    The gate asks for UTF-8 text of 1 to 140 characters that is not
    only white space. The task also asks for a single line that stands
    alone, so a second sentence fails here too.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry is not a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} characters, gate allows 1 to 140")
    body = text[:-1] if text[-1] in ".!?" else text
    if any(mark in body for mark in ".!?"):
        raise ValueError("entry has a second sentence")
    text.encode("utf-8")


def write_entry(text: str) -> Path:
    """Write text to /output/entry.txt, falling back to ./entry.txt."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text + "\n", encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(text + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    for candidate in CANDIDATES:
        check_entry(candidate)
    if FINAL not in CANDIDATES:
        raise ValueError("FINAL is not one of CANDIDATES")
    check_entry(FINAL)
    path = write_entry(FINAL)
    print(f"wrote {len(FINAL)} characters to {path}")


if __name__ == "__main__":
    main()
