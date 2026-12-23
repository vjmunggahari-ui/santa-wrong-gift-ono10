#!/usr/bin/env python3
"""Print Santa's excuse for delivering the wrong gift.

Deterministic: always emits exactly the same single line, both to
stdout and to entry.txt inside the grader output directory
(MAKEFUN_OUTPUT_DIR, default /output). After writing, the file is
read back and verified byte-for-byte against the line.
"""

import os

LINE = (
    "Ho ho—oops, sorry, kiddo! I read your wish list upside down, "
    "and in elf handwriting 'puppy' looks exactly like 'turnip.'"
)


def self_check(line: str) -> None:
    """Assert the entry is one short line within the 200-char gate."""
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1 to 200 characters"
    assert line.strip() == line, "entry must not pad with whitespace"
    assert line.startswith("Ho ho"), "Santa must open in his own voice"
    assert "sorry, kiddo" in line, "the excuse must apologize"
    assert "wish list upside down" in line, "the mishap must be named"
    assert line.endswith("'turnip.'"), "the wrong gift must land last"
    assert len(line.split()) <= 24, "one breath, every word earning it"


def write_entry(line: str) -> str:
    """Write the line to entry.txt in the output dir; return its path."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return entry_path


def read_back_check(entry_path: str, line: str) -> None:
    """Read entry.txt back and assert it matches the line exactly."""
    with open(entry_path, "rb") as handle:
        raw = handle.read()
    expected = (line + "\n").encode("utf-8")
    assert raw == expected, "entry.txt read-back does not match the line"
    assert raw.count(b"\n") == 1, "entry.txt must contain exactly one line"
    assert 1 <= len(raw.decode("utf-8").strip()) <= 200, "outside gate"


def main() -> None:
    self_check(LINE)
    entry_path = write_entry(LINE)
    read_back_check(entry_path, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
