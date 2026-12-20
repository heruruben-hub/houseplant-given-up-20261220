"""Will on a Brown Leaf.

Entry for the make.fun competition "One Line From a Houseplant That Has
Given Up" (slug:
u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22).

The program writes a single line, spoken by a houseplant that has quietly
given up on its owner and on pretending the windowsill is fine, to
/output/entry.txt as UTF-8. If /output is not writable, it falls back to
out/entry.txt next to this file. Standard library only.
"""

from pathlib import Path

# The entry: one line, 108 characters (limit is 160).
ENTRY = (
    "No, it's fine. Drown me on Tuesday, forget me till Christmas "
    "— I've already written my will on a brown leaf."
)

MAX_CHARS = 160


def validate(text: str) -> str:
    """Check the entry against the competition rules and return it.

    The line must be non-empty, a single line (no CR or LF anywhere),
    free of leading or trailing whitespace, and at most MAX_CHARS
    characters long. Raises ValueError naming the first rule broken.
    """
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no CR/LF)")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    return text


def write_entry(text: str, path: Path) -> Path:
    """Write the line to path as UTF-8 (no trailing newline) and verify
    it by reading it back; raise IOError on any mismatch."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    if written != text:
        raise IOError(f"read-back mismatch for {path}: {written!r}")
    return path


def main() -> None:
    """Validate the line, write it out, and report what happened."""
    line = validate(ENTRY)
    try:
        path = write_entry(line, Path("/output/entry.txt"))
    except OSError:
        path = write_entry(line, Path(__file__).resolve().parent / "out" / "entry.txt")
    print(line)
    print(f"characters: {len(line)}")
    print(f"written to: {path}")


if __name__ == "__main__":
    main()
