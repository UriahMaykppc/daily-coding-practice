"""Day 16: file processing.

Count lines, words and characters in a text file.

Run:
    python3 day-16/file_stats.py [path]
"""

import sys
import tempfile
from pathlib import Path


def file_stats(path) -> dict:
    """Return line, word and character counts for a text file."""
    text = Path(path).read_text(encoding="utf-8")
    return {
        "lines": len(text.splitlines()),
        "words": len(text.split()),
        "characters": len(text),
    }


def main() -> None:
    if len(sys.argv) > 1:
        stats = file_stats(sys.argv[1])
        print(f"{sys.argv[1]}: {stats}")
    else:
        with tempfile.NamedTemporaryFile(
            "w", suffix=".txt", delete=False, encoding="utf-8"
        ) as handle:
            handle.write("hello world\nsecond line here\n")
            sample = handle.name
        print(f"sample file: {file_stats(sample)}")


if __name__ == "__main__":
    main()


# Self-tests
with tempfile.NamedTemporaryFile(
    "w", suffix=".txt", delete=False, encoding="utf-8"
) as handle:
    handle.write("hello world\nsecond line here\n")
    sample_path = handle.name
stats = file_stats(sample_path)
assert stats["lines"] == 2
assert stats["words"] == 5
assert stats["characters"] == len("hello world\nsecond line here\n")

with tempfile.NamedTemporaryFile(
    "w", suffix=".txt", delete=False, encoding="utf-8"
) as handle:
    empty_path = handle.name
assert file_stats(empty_path) == {"lines": 0, "words": 0, "characters": 0}
