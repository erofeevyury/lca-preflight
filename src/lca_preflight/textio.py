"""Read input files safely and show their text safely."""

from __future__ import annotations

import unicodedata
from pathlib import Path

from .errors import InputError

MAX_BYTES = 2_000_000
CONVERT_HINT = "Save it as Markdown or plain text first, for example: pandoc study.docx -t gfm -o study.md"


def read_text(path: Path) -> str:
    """Return the file as UTF-8 text with ``\\n`` line ends, or raise InputError."""
    if not path.exists():
        raise InputError(f"{path}: no such file")
    if not path.is_file():
        raise InputError(f"{path}: not a file")
    size = path.stat().st_size
    if size > MAX_BYTES:
        raise InputError(f"{path}: {size} bytes is over the limit of {MAX_BYTES} bytes")
    data = path.read_bytes()
    if data.startswith(b"%PDF"):
        raise InputError(f"{path}: PDF files are not read. Use the Word or LaTeX source. {CONVERT_HINT}")
    if data.startswith(b"PK\x03\x04") or b"\x00" in data:
        raise InputError(f"{path}: this is not a text file. {CONVERT_HINT}")
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise InputError(f"{path}: not UTF-8 (first bad byte at position {error.start})") from error
    if not text.strip():
        raise InputError(f"{path}: the file is empty")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def printable(text: str, limit: int = 160) -> str:
    """One line, without control or invisible characters, cut to ``limit``.

    Study text is untrusted: this stops it from moving the cursor or hiding output.
    """
    kept = "".join(
        " " if char.isspace() else char
        for char in text
        if char.isspace() or unicodedata.category(char) not in {"Cc", "Cf", "Cs", "Co", "Cn"}
    )
    kept = " ".join(kept.split())
    return kept if len(kept) <= limit else kept[: limit - 1].rstrip() + "…"
