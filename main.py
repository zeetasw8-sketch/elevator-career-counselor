"""elevator-career-counselor: write one late excuse to entry.txt.

The whole entry is a single sentence: an elevator that paused between
floors to run an unsolicited career check-in. It is late, but the
question it asked was fair, so the rider stayed to answer it.
"""

import os

LINE = (
    "My elevator stopped between floors to ask if I was really sure "
    "about my career choices, and honestly, it deserved an answer."
)

GATE_MIN = 1
GATE_MAX = 160


def output_path() -> str:
    """Where the grader expects the line, honouring the local override."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> None:
    assert "\n" not in LINE, "excuse must stay on one line"
    assert GATE_MIN <= len(LINE) <= GATE_MAX, (
        f"excuse is {len(LINE)} chars, gate is {GATE_MIN}-{GATE_MAX}"
    )
    assert LINE.strip(), "excuse must not be only whitespace"

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    # One-line summary so a local run confirms the gate at a glance.
    print(f"wrote {len(LINE)}/{GATE_MAX}-char one-line excuse to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
