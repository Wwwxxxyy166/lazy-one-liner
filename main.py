"""Write the funniest lazy one-liner to /output/entry.txt.

The program is deterministic and self-contained: it uses only the Python
standard library, needs no network access and reads no input files. The
output is exactly one line about being lazy, written as UTF-8 with no
trailing newline, so the file bytes match the approved entry text byte
for byte.
"""

import os

LINE = "I didn't do nothing today — I actively conserved energy for a future me who will also do nothing, efficiently."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
