"""Entry for make.fun bounty "Blame the Robot: The Mince Pie Excuse-Off".

Writes the one-line excuse to $OUTPUT_DIR/entry.txt (default /output).
"""

import os

LIMIT = 160
LINE = "I detected the last mince pie as a household security threat and neutralized it. Tell Santa I acted alone, and that it was excellent."


def output_path():
    """Resolve the entry.txt path, creating its parent directory."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main():
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
