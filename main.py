"""Write the make.fun "One Line Excuse" competition entry.

Contract
--------
* Output path: ``$MAKEFUN_OUTPUT_DIR/entry.txt``; when the environment
  variable is unset or empty, ``/output/entry.txt`` is used.
* The output directory is created (recursively) if it does not exist.
* The file contains ``ENTRY_TEXT`` as UTF-8, with no trailing newline and
  no newline translation, so the bytes are identical on every platform.
* ``ENTRY_TEXT`` is 163 characters, within the 200-character cap.
* Exits 0 on success; a filesystem error propagates as a non-zero exit.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "It works on my machine — at 9:01 the CEO double-clicked, prod lacked the "
    "env var living only in final_v2_REAL.env, so congratulations: my laptop "
    "is production now."
)

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def entry_path() -> Path:
    """Return the destination file, honouring MAKEFUN_OUTPUT_DIR."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(output_dir) / OUTPUT_FILENAME


def main() -> None:
    """Create the output directory and write the entry exactly once."""
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
