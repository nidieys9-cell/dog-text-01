#!/usr/bin/env python3
"""Write a one-line text from a dog to its owner to the entry file.

The competition wants exactly one line of text (at most 160
characters) in /output/entry.txt.  Two environment variables can
redirect the destination for local testing:

* ENTRY_OUTPUT     -- exact path of the file to write
* MAKEFUN_OUTPUT_DIR -- directory that should receive entry.txt
"""

import os
import sys
import tempfile
from pathlib import Path

TEXT = (
    "I only ate the corner of your left shoe, not the right, because "
    "I'm not a monster. The right one is for emergencies."
)

MAX_LENGTH = 160


def check_line(text):
    """Raise ValueError unless *text* satisfies every entry rule."""
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_LENGTH}")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for ch in text:
        code = ord(ch)
        if code > 127:
            raise ValueError(f"entry must be pure ASCII, found {ch!r}")
        if code < 32 or code == 127:
            raise ValueError(f"entry contains a control character: {code}")


def _env_path(name):
    """Return the env var *name* as a path string, or None if unset.

    CI systems sometimes export a variable as blank or padded with
    spaces; treating "   " as a literal filename would silently write
    the entry to a file named with spaces in the working directory
    instead of falling back to the next destination rule.
    """
    raw = os.environ.get(name)
    if raw is None:
        return None
    cleaned = raw.strip()
    return cleaned or None


def destination():
    """Resolve where entry.txt should go, honouring the env overrides."""
    exact = _env_path("ENTRY_OUTPUT")
    if exact:
        return Path(exact)
    out_dir = _env_path("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def sync_directory(directory):
    """Best-effort fsync of *directory* so a rename inside it is durable.

    Fsyncing the file alone does not guarantee the directory entry
    created by os.replace survives a crash; syncing the parent
    directory closes that gap.  Some filesystems reject directory
    fsync, and durability is a bonus here rather than a requirement,
    so failures are ignored instead of failing the whole entry.
    """
    try:
        dir_fd = os.open(directory, os.O_RDONLY)
    except OSError:
        return
    try:
        os.fsync(dir_fd)
    except OSError:
        pass
    finally:
        os.close(dir_fd)


def verify_written(target, expected):
    """Read *target* back and confirm it holds exactly *expected*.

    This guards against truncated writes and against anything (an
    editor, a stray newline, a different encoding) quietly changing
    the bytes after the atomic rename.
    """
    actual = target.read_bytes()
    if actual != expected:
        raise ValueError(
            f"verification failed: {target} holds {len(actual)} bytes, "
            f"expected {len(expected)} bytes matching the entry line"
        )
    decoded = actual.decode("ascii")
    check_line(decoded)
    if decoded.count("\n") != 0:
        raise ValueError("verification failed: entry file is not one line")
    return decoded


def main():
    check_line(TEXT)
    target = destination()
    if target.is_dir():
        # Fail with a clear message up front instead of letting
        # os.replace raise a bare IsADirectoryError after the temp
        # file has already been written.
        raise ValueError(f"entry destination is a directory: {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = TEXT.encode("ascii")  # deliberately no trailing newline
    # Write to a sibling temp file first, then rename over the target
    # so a reader never sees a half-written entry.
    fd, tmp_name = tempfile.mkstemp(
        dir=str(target.parent), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp creates the file mode 0600; the entry should be
        # readable by whatever process collects /output afterwards.
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
        sync_directory(target.parent)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    verify_written(target, payload)
    print(f"Wrote and verified {len(TEXT)} characters in {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
