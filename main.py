"""Wi-Fi Drops at 99 Percent: the router's one-line excuse.

Writes the excuse to /output/entry.txt for the judge, and echoes it
to stdout so a local run shows exactly what was entered.
"""

import os

LINE = (
    "I stopped at 99% because the last percent is load-bearing: "
    "remove it and this household has to make eye contact and "
    "talk to each other."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the rules."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line is {len(line)} characters, limit is 180")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be a single line")
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> str:
    """Write the excuse as UTF-8 text, creating the folder if needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def main() -> None:
    line = validate(LINE)
    try:
        written = write_entry(line)
    except OSError:
        # Local runs may not be allowed to create /output; the grader can.
        written = write_entry(line, os.path.join(os.getcwd(), "entry.txt"))
    print(line)
    print(f"({len(line)} characters, written to {written})")


if __name__ == "__main__":
    main()
