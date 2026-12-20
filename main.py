"""Write the dog's confession to the entry file.

The text is fixed in this module. It is checked before writing
and read back afterwards so a short or altered write is caught.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "I ate the corner of your left shoe, not the right. "
    "I'm not a monster. The right one is for emergencies."
)
DEFAULT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def check_text(text):
    """Reject anything that would break the entry rules."""
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text exceeds {MAX_CHARS} characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if text != text.strip():
        raise ValueError("entry text has surrounding whitespace")
    try:
        text.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry text must be pure ASCII") from exc
    return text.encode("ascii")


def output_path():
    """Pick the destination, honouring environment overrides."""
    exact = os.environ.get("ENTRY_OUTPUT")
    if exact:
        return Path(exact)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        return Path(folder) / "entry.txt"
    return DEFAULT_PATH


def main():
    data = check_text(TEXT)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    if target.read_bytes() != data:
        raise OSError(f"read-back mismatch for {target}")
    print(f"wrote {len(data)} bytes to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
