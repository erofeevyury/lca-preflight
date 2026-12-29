"""Split a Markdown or plain-text study into sections, tables and sentences."""

from __future__ import annotations

import re
from bisect import bisect_right
from dataclasses import dataclass

_HEADING = re.compile(r"(#{1,6})[ \t]+(.+)")
_PLAIN_HEADING = re.compile(
    r"[ \t]{0,3}(?:\d+(?:\.\d+)*\.?[ \t]+)?"
    r"(abstract|summary|introduction|methods?|methodology|materials and methods|goal and scope|inventory"
    r"|impact assessment|results(?: and discussion)?|interpretation|discussion|conclusions?|references)"
    r"[ \t]*:?[ \t]*",
    re.IGNORECASE,
)
_SEPARATOR_CELL = re.compile(r":?-+:?")
_LIST_ITEM = re.compile(r"[ \t]*(?:[-*+]|\d{1,2}[.)])[ \t]+")
_FRONT_KEY = re.compile(r"[A-Za-z][\w-]{0,30}:[ \t]*(?:[|>][+-]?)?")
# Every repeat is bounded or cannot overlap the next, so a long run of spaces stays fast.
CAPTION = re.compile(
    r"[ \t]{0,8}(?:[>#]{1,6}[ \t]{0,8})?[*_]{0,3}[ \t]{0,3}(Table|Tab\.|Figure|Fig\.)[ \t]{1,4}"
    r"(S?\d{1,4}(?:\.\d{1,4})?[a-z]?)(?=[ \t]{0,8}[.:|*_)—–]|[ \t]{1,8}-[ \t]|[ \t]*$)",
    re.IGNORECASE,
)
_SENTENCE_END = re.compile(r"[.!?][\"”')\]]*[ \t]+(?=[\"“(\[*_]*[A-Z0-9])")
_ABBREVIATION = re.compile(
    r"(?:\b(?:e\.g|i\.e|fig|figs|eq|eqs|ref|refs|al|vs|approx|ca|cf|no|dr|prof|sect)|\b[A-Z])\.$",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class Row:
    line: int
    cells: tuple[str, ...]


@dataclass(frozen=True)
class Table:
    line: int
    label: str  # "Table 2", or "table at line 12" without a caption
    caption: str
    header: tuple[str, ...]
    rows: tuple[Row, ...]


@dataclass(frozen=True)
class Sentence:
    line: int
    section: str
    text: str


@dataclass(frozen=True)
class Document:
    raw: str
    lines: tuple[str, ...]  # with HTML comments blanked; same line numbers as the file
    comments: tuple[tuple[int, str], ...]
    sections: tuple[str, ...]  # the section title of every line
    headings: tuple[int, ...]  # line numbers of headings
    tables: tuple[Table, ...]
    sentences: tuple[Sentence, ...]

    def section_of(self, line: int) -> str:
        return self.sections[line - 1]

    def in_section(self, line: int, *words: str) -> bool:
        title = self.section_of(line).lower()
        return any(word in title for word in words)

    @property
    def visible(self) -> str:
        return "\n".join(self.lines)


def split_row(line: str) -> tuple[str, ...]:
    body = line.strip()
    body = body[1:] if body.startswith("|") else body
    body = body[:-1] if body.endswith("|") and not body.endswith("\\|") else body
    return tuple(cell.strip().replace("\\|", "|") for cell in re.split(r"(?<!\\)\|", body))


def _is_separator(line: str) -> bool:
    cells = split_row(line)
    return "|" in line and all(_SEPARATOR_CELL.fullmatch(cell) for cell in cells)


def _find_caption(lines: list[str], start: int, end: int) -> tuple[str, str]:
    """Look for a table caption just above, then just below, lines[start:end]."""
    above = [line for line in lines[max(0, start - 4) : start] if line.strip()][::-1]
    below = [line for line in lines[end : end + 4] if line.strip()]
    for group in (above, below):
        for line in group[:2]:
            if "|" in line:
                break
            match = CAPTION.match(line)
            if match and match[1].lower().startswith("tab"):
                return f"Table {match[2]}", line.strip()
    return f"table at line {start + 1}", ""


def _tables(lines: list[str]) -> tuple[list[Table], set[int]]:
    tables: list[Table] = []
    used: set[int] = set()
    index = 0
    while index < len(lines) - 1:
        if "|" not in lines[index] or not _is_separator(lines[index + 1]):
            index += 1
            continue
        end = index + 2
        while end < len(lines) and "|" in lines[end] and lines[end].strip():
            end += 1
        label, caption = _find_caption(lines, index, end)
        rows = tuple(Row(n + 1, split_row(lines[n])) for n in range(index + 2, end))
        tables.append(Table(index + 1, label, caption, split_row(lines[index]), rows))
        used.update(range(index, end))
        index = end
    return tables, used


def _split_sentences(text: str) -> list[tuple[int, str]]:
    """(offset, sentence) pairs, not splitting after common abbreviations and initials."""
    pieces, start = [], 0
    for match in _SENTENCE_END.finditer(text):
        head = text[max(start, match.start() - 15) : match.start() + 1]
        if _ABBREVIATION.search(head):
            continue
        pieces.append((start, text[start : match.end()].strip()))
        start = match.end()
    pieces.append((start, text[start:].strip()))
    return [(offset, sentence) for offset, sentence in pieces if sentence]


def _split_comments(raw: str) -> tuple[list[tuple[int, str]], str]:
    """The HTML comments with their line numbers, and the text with each replaced by its line breaks."""
    comments: list[tuple[int, str]] = []
    kept: list[str] = []
    position, line = 0, 1
    start = raw.find("<!--")
    while start >= 0:
        end = raw.find("-->", start + 4)
        if end < 0:
            break
        line += raw.count("\n", position, start)
        inside = raw[start + 4 : end]
        comments.append((line, " ".join(inside.split())))
        kept += [raw[position:start], "\n" * inside.count("\n")]
        line += inside.count("\n")
        position = end + 3
        start = raw.find("<!--", position)
    kept.append(raw[position:])
    return comments, "".join(kept)


def _front_matter(lines: list[str]) -> dict[int, str]:
    """The lines of a YAML block at the top, mapped to "Abstract" for its abstract and to "" otherwise.

    Converters such as pandoc keep a paper's abstract there, so it must count as a summary.
    """
    if not lines or lines[0].strip() != "---":
        return {}
    end = next((i for i in range(1, min(len(lines), 200)) if lines[i].strip() in {"---", "..."}), 0)
    found: dict[int, str] = {}
    section = ""
    for number in range(end + 1 if end else 0):
        if not lines[number][:1].isspace() and lines[number].strip():
            section = "Abstract" if lines[number].split(":")[0].strip().lower() == "abstract" else ""
        found[number] = section
    return found


def parse(raw: str) -> Document:
    comments, visible = _split_comments(raw)
    lines = visible.split("\n")
    tables, table_lines = _tables(lines)

    front = _front_matter(lines)
    sections: list[str] = []
    headings: list[int] = []
    current = ""
    for number, line in enumerate(lines):
        if number in front:
            sections.append(front[number])
            continue
        heading = _HEADING.fullmatch(line.rstrip())
        plain = _PLAIN_HEADING.fullmatch(line)
        if number not in table_lines and (heading or plain):
            title = heading[2] if heading else plain[1]  # type: ignore[index]
            current = re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", title.strip(" *_#"))
            headings.append(number + 1)
        sections.append(current)

    sentences: list[Sentence] = []
    block: list[int] = []

    def flush() -> None:
        if not block:
            return
        parts: list[str] = []
        starts: list[int] = []
        length = 0
        for number in block:
            starts.append(length)
            key = _FRONT_KEY.match(lines[number]) if number in front else None
            parts.append(lines[number][key.end() if key else 0 :].strip() + " ")
            length += len(parts[-1])
        for offset, sentence in _split_sentences("".join(parts)):
            line = block[bisect_right(starts, offset) - 1] + 1
            sentences.append(Sentence(line, sections[block[0]], sentence))
        block.clear()

    for number, line in enumerate(lines):
        key = _FRONT_KEY.match(line) if number in front else None
        skip = number in front and (line.strip() in {"---", "..."} or (key and not line[key.end() :].strip()))
        if not line.strip() or skip or number in table_lines or number + 1 in headings:
            flush()
            continue
        if _LIST_ITEM.match(line) or (number in front and not line[:1].isspace()):
            flush()
        block.append(number)
    flush()
    return Document(
        raw=raw,
        lines=tuple(lines),
        comments=tuple(comments),
        sections=tuple(sections),
        headings=tuple(headings),
        tables=tuple(tables),
        sentences=tuple(sentences),
    )
