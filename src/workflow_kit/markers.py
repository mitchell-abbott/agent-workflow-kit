"""Strict, byte-preserving managed-block marker utilities."""

from __future__ import annotations

from dataclasses import dataclass

START_MARKER = "<!-- workflow-kit:start -->"
END_MARKER = "<!-- workflow-kit:end -->"


class MarkerError(ValueError):
    """Raised when workflow-kit managed-block markers are malformed."""


@dataclass(frozen=True)
class _MarkerMatch:
    line_no: int
    line_start: int
    marker_start: int
    marker_end: int
    line_end: int
    eol_len: int


def _detect_eol(text: str | None) -> str:
    """Return dominant line ending (`\\r\\n` if present in `text`, else `\\n`)."""
    return "\r\n" if text is not None and "\r\n" in text else "\n"


def _parse_fence_open(line_body: str) -> tuple[str, int] | None:
    """Return `(fence_char, fence_len)` if `line_body` opens a CommonMark fenced code block."""
    stripped = line_body.lstrip(" ")
    if len(line_body) - len(stripped) > 3 or not stripped:
        return None
    ch = stripped[0]
    if ch not in {"`", "~"}:
        return None
    run = 0
    while run < len(stripped) and stripped[run] == ch:
        run += 1
    if run < 3:
        return None
    info = stripped[run:]
    if ch == "`" and "`" in info:
        return None
    return (ch, run)


def _is_fence_close(line_body: str, fence_char: str, fence_len: int) -> bool:
    """Return True if `line_body` closes an active fenced code block."""
    stripped = line_body.lstrip(" ")
    if len(line_body) - len(stripped) > 3 or not stripped or stripped[0] != fence_char:
        return False
    run = 0
    while run < len(stripped) and stripped[run] == fence_char:
        run += 1
    if run < fence_len:
        return False
    return stripped[run:].strip(" \t") == ""


def _scan_markers(text: str) -> tuple[list[_MarkerMatch], list[_MarkerMatch]]:
    """Scan line-by-line for standalone start/end markers outside fenced code blocks."""
    starts: list[_MarkerMatch] = []
    ends: list[_MarkerMatch] = []
    fence: tuple[str, int] | None = None
    offset = 0

    for line_no, raw_line in enumerate(text.splitlines(keepends=True), start=1):
        if raw_line.endswith("\r\n"):
            eol_len = 2
        elif raw_line.endswith(("\n", "\r")):
            eol_len = 1
        else:
            eol_len = 0
        line_body = raw_line[:-eol_len] if eol_len else raw_line
        line_end = offset + len(raw_line)

        if fence is not None:
            if _is_fence_close(line_body, fence[0], fence[1]):
                fence = None
        else:
            opened = _parse_fence_open(line_body)
            if opened is not None:
                fence = opened
            else:
                trimmed = line_body.strip(" \t")
                if trimmed == START_MARKER:
                    m_start = offset + line_body.find(START_MARKER)
                    starts.append(
                        _MarkerMatch(
                            line_no=line_no,
                            line_start=offset,
                            marker_start=m_start,
                            marker_end=m_start + len(START_MARKER),
                            line_end=line_end,
                            eol_len=eol_len,
                        )
                    )
                elif trimmed == END_MARKER:
                    m_start = offset + line_body.find(END_MARKER)
                    ends.append(
                        _MarkerMatch(
                            line_no=line_no,
                            line_start=offset,
                            marker_start=m_start,
                            marker_end=m_start + len(END_MARKER),
                            line_end=line_end,
                            eol_len=eol_len,
                        )
                    )
        offset = line_end

    return starts, ends


def _locate_markers(
    text: str, path_label: str = "<string>"
) -> tuple[_MarkerMatch, _MarkerMatch] | None:
    """Validate standalone markers outside code fences and return `(start, end)` or `None`."""
    starts, ends = _scan_markers(text)

    if len(starts) > 1:
        lines = ", ".join(str(m.line_no) for m in starts)
        raise MarkerError(
            f"{path_label}: duplicate start marker ({START_MARKER}) on lines {lines}"
        )
    if len(ends) > 1:
        lines = ", ".join(str(m.line_no) for m in ends)
        raise MarkerError(
            f"{path_label}: duplicate end marker ({END_MARKER}) on lines {lines}"
        )
    if len(starts) == 1 and len(ends) == 0:
        raise MarkerError(
            f"{path_label}: unclosed start marker ({START_MARKER}) on line {starts[0].line_no}"
        )
    if len(starts) == 0 and len(ends) == 1:
        raise MarkerError(
            f"{path_label}: stray end marker ({END_MARKER}) on line {ends[0].line_no}"
        )
    if not starts and not ends:
        return None

    start_m = starts[0]
    end_m = ends[0]
    if end_m.marker_start < start_m.marker_start:
        raise MarkerError(
            f"{path_label}: reversed markers — end marker on line {end_m.line_no} appears before "
            f"start marker on line {start_m.line_no}"
        )
    return (start_m, end_m)


def validate_markers(text: str, path_label: str = "<string>") -> None:
    """Validate that managed-block markers in `text` are absent or properly paired."""
    _locate_markers(text, path_label=path_label)


def extract_managed_block(text: str, path_label: str = "<string>") -> str | None:
    """Return the body inside the managed block, or `None` if no managed block exists."""
    span = _locate_markers(text, path_label=path_label)
    if span is None:
        return None
    start_m, end_m = span
    inner = text[start_m.line_end : end_m.line_start]
    if inner.endswith("\r\n"):
        inner = inner[:-2]
    elif inner.endswith("\n"):
        inner = inner[:-1]
    return inner


def _format_block(block_body: str, path_label: str, *, eol: str = "\n") -> str:
    if START_MARKER in block_body or END_MARKER in block_body:
        raise MarkerError(
            f"{path_label}: block_body must not itself contain workflow-kit markers"
        )
    normalized = block_body.replace("\r\n", "\n").replace("\r", "\n").strip("\n")
    if normalized:
        body_with_eol = normalized.replace("\n", eol)
        return f"{START_MARKER}{eol}{body_with_eol}{eol}{END_MARKER}"
    return f"{START_MARKER}{eol}{END_MARKER}"


def _strip_trailing_eols_count(text: str) -> tuple[str, int]:
    count = 0
    while True:
        if text.endswith("\r\n"):
            text = text[:-2]
            count += 1
        elif text.endswith("\n"):
            text = text[:-1]
            count += 1
        else:
            break
    return text, count


def _strip_leading_eols_count(text: str) -> tuple[str, int]:
    count = 0
    while True:
        if text.startswith("\r\n"):
            text = text[2:]
            count += 1
        elif text.startswith("\n"):
            text = text[1:]
            count += 1
        else:
            break
    return text, count


def upsert_managed_block(
    existing: str | None,
    block_body: str,
    path_label: str = "<string>",
) -> str:
    """Insert or replace ONLY the workflow-kit managed block while preserving surrounding bytes.

    - If `existing is None`: returns the managed block terminated by a single trailing newline.
    - If markers exist in `existing`: validates them strictly and replaces ONLY the span from
      `START_MARKER` through `END_MARKER`, keeping every byte before and after untouched and
      matching the file's dominant line ending (`\\r\\n` vs `\\n`).
    - If `existing` has no markers: appends a clean blank-line separator plus the managed block
      without modifying any existing lines.
    """
    eol = _detect_eol(existing)
    rendered = _format_block(block_body, path_label=path_label, eol=eol)

    if existing is None:
        return rendered + "\n"

    span = _locate_markers(existing, path_label=path_label)
    if span is not None:
        start_m, end_m = span
        end_cut = end_m.line_end - end_m.eol_len
        return existing[: start_m.line_start] + rendered + existing[end_cut:]

    if existing == "":
        return rendered + "\n"

    if existing.endswith(("\n\n", "\r\n\r\n")):
        sep = ""
    elif existing.endswith(("\r\n", "\n")):
        sep = eol
    else:
        sep = eol + eol
    return existing + sep + rendered + eol


def remove_managed_block(
    existing: str,
    path_label: str = "<string>",
) -> tuple[str, bool]:
    """Strip the workflow-kit managed block cleanly, preserving surrounding user content and EOL.

    Returns `(updated_text, removed)`:
    - `(existing, False)` if no managed block exists.
    - `("", True)` if removing the block leaves the file empty or whitespace-only.
    - Raises `MarkerError` if markers are malformed.
    """
    span = _locate_markers(existing, path_label=path_label)
    if span is None:
        return existing, False

    start_m, end_m = span
    eol = _detect_eol(existing)
    before = existing[: start_m.line_start]
    after = existing[end_m.line_end :]

    if not before.strip() and not after.strip():
        return "", True
    if not after.strip():
        before_trimmed, _ = _strip_trailing_eols_count(before)
        return before_trimmed + eol, True
    if not before.strip():
        after_trimmed, _ = _strip_leading_eols_count(after)
        return after_trimmed, True

    before_trimmed, before_eols = _strip_trailing_eols_count(before)
    after_trimmed, after_eols = _strip_leading_eols_count(after)
    sep = (eol + eol) if (before_eols >= 2 or after_eols >= 1) else eol
    return before_trimmed + sep + after_trimmed, True
