"""AI Coworker One-Liner Sprint entry.

Writes one deterministic line to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable (local runs).
"""

import os

LINE = "The model is ready. The access request is on approver 4 of 7."


def main() -> None:
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        fallback = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
