"""Office Artifacts: The One-Line Placard Contest.

Writes exactly one line — a museum placard for an ordinary office object,
written as if the object were an ancient artifact — to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt) and prints exactly
that line and nothing else.

Python 3, stdlib only, no network, no randomness, deterministic.
Byte-identical output across repeated runs.
"""

import os
import re
import sys

# The winning placard (<=180 chars), chosen by a measured pairwise tournament
# against the live field (see README.md / candidates.md).
LINE = 'The forbidden button, c. 2006. A red disc beneath a plastic hood, pressed once — in 2011 — by a man who no longer works here. Gift of the server room.'

MAX_CHARS = 180

# Banned patterns (the entry must be a plain placard line, nothing else).
_DIALOGUE_TAG = re.compile(r"\b(said|asked|whispered|replied|shouted|murmured)\b", re.I)
_JUDGE_ADDRESS = re.compile(
    r"\b(dear judge|judge,|hey judge|hello judge|pick me|choose me|vote for|"
    r"this entry|as an ai|as a language model)\b", re.I)
_THIRD_PERSON = re.compile(r"\b(he|she|they) (said|asked|thought|felt|knew)\b", re.I)
_LINK = re.compile(r"https?://|www\.|\.com\b|\.ai\b", re.I)
_MARKDOWN = re.compile(r"(\*\*|__|#{1,6}\s|\[.*\]\(.*\)|`{1,3}|^>\s|^[-*]\s)", re.M)


def validate(line: str) -> str:
    """Raise ValueError on any banned pattern; return the line unchanged."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if (line.startswith('"') and line.endswith('"')) or (
            line.startswith("'") and line.endswith("'")):
        raise ValueError("entry must not be a quoted line")
    if _DIALOGUE_TAG.search(line):
        raise ValueError("entry must not contain a dialogue tag")
    if _JUDGE_ADDRESS.search(line):
        raise ValueError("entry must not address the judge")
    if _THIRD_PERSON.search(line):
        raise ValueError("entry must not be a third-person narrative line")
    if _LINK.search(line):
        raise ValueError("entry must not contain a link")
    if _MARKDOWN.search(line):
        raise ValueError("entry must not contain markdown")
    return line


def main() -> None:
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    sys.stdout.write(line)


if __name__ == "__main__":
    main()
