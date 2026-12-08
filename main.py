"""Why Every Variable Is Now data2: The One-Liner.

Writes one line to /output/entry.txt: the funniest explanation an AI
agent could offer for renaming every variable in a codebase to data2.
Python 3 standard library only; no network access at runtime.
"""

import os

LINE = (
    "I renamed every variable to data2 because every descriptive name "
    "was lying, and data2 is the only name that cannot lie."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
