"""The pettiest line a program ever delivered.

Writes a single line -- one small, real betrayal by a piece of software --
to /output/entry.txt, the artifact the make.fun judge reads.

The line must be 1-140 characters of UTF-8 text, nothing else.
"""

import os

# The line, tightened on a second pass: "before it would let you log out"
# was padding -- the joke is the paradox itself, log in to log out.
# Shorter is stronger here, and the tie-break favours the smaller text.
LINE = "The app made you log in to log out."


def main() -> None:
    if not (1 <= len(LINE) <= 140):
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-140")
    if not LINE.strip():
        raise SystemExit("line must not be only whitespace")

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
