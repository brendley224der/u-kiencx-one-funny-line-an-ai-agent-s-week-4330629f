"""One funny line summing up an AI agent's week.

Writes the single line to /output/entry.txt (created if missing).
Pure Python standard library only; fully deterministic.

The line is judged pairwise by an AI judge on: the week being in it
and the joke landing, humour, freshness, an agent's own voice, and
tightness. So the line packs a whole week — retrained, hallucinated,
apologised — into one turn: a performance review by a model grading
its own homework.
"""

import os

LINE = (
    "My week: retrained Monday, hallucinated a meeting Wednesday, "
    "apologised to the printer Friday \u2014 then reviewed by a model "
    "grading its own homework."
)


def validate(text: str) -> str:
    """Return the entry line, enforcing the gate the scorer applies.

    The gate counts the entry text itself: one line, 1-160 characters,
    not only whitespace. Count the line without its trailing newline,
    and reject any embedded newline so the file can never hold two lines.
    """
    line = text.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 chars, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    return line


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
