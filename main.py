"""Print the expired-session notice, rewritten to hurt.

Writes exactly one line (well under the 199-character cap) to
/output/entry.txt, falling back to ./entry.txt when /output is not
writable (local runs outside the grader sandbox).
"""

import os

LINE = (
    "Your session expired the second you hit Submit. Please log in "
    "again and recreate, from memory, the masterpiece we just cremated."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
