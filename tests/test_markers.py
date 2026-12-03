"""Unit tests for strict, byte-preserving managed-block markers."""

from __future__ import annotations

import pytest

from workflow_kit.markers import (
    END_MARKER,
    START_MARKER,
    MarkerError,
    extract_managed_block,
    remove_managed_block,
    upsert_managed_block,
    validate_markers,
)


def test_upsert_creates_new_block_when_existing_is_none() -> None:
    result = upsert_managed_block(None, "## Rules\n- Keep it clean")
    assert result == f"{START_MARKER}\n## Rules\n- Keep it clean\n{END_MARKER}\n"


def test_upsert_appends_with_blank_line_when_markers_absent_preserving_existing_lines() -> None:
    existing = "# My Project\nCustom line without trailing newline"
    result = upsert_managed_block(existing, "Managed line")
    assert result.startswith(existing + "\n\n" + START_MARKER + "\n")
    assert result.endswith(f"Managed line\n{END_MARKER}\n")

    existing_nl = "# My Project\nLine 2\n"
    result_nl = upsert_managed_block(existing_nl, "Managed line")
    assert result_nl == f"{existing_nl}\n{START_MARKER}\nManaged line\n{END_MARKER}\n"

    existing_blank = "# My Project\n\n"
    result_blank = upsert_managed_block(existing_blank, "Managed line")
    assert result_blank == f"{existing_blank}{START_MARKER}\nManaged line\n{END_MARKER}\n"


def test_upsert_replaces_only_managed_span_preserving_surrounding_bytes_and_crlf() -> None:
    prefix = "Header line 1\r\nHeader line 2\r\n\r\n"
    suffix = "\r\nFooter untouched   \r\nTrailing notes\r\n"
    original = f"{prefix}{START_MARKER}\nold body\n{END_MARKER}{suffix}"

    updated = upsert_managed_block(original, "new body\nsecond line", path_label="AGENTS.md")
    assert updated.startswith(prefix)
    assert updated.endswith(suffix)
    assert updated == f"{prefix}{START_MARKER}\r\nnew body\r\nsecond line\r\n{END_MARKER}{suffix}"
    assert "\n" not in updated.replace("\r\n", "")


def test_upsert_is_strictly_idempotent() -> None:
    first = upsert_managed_block("# Custom header\n", "Line A\nLine B", path_label="CLAUDE.md")
    second = upsert_managed_block(first, "Line A\nLine B", path_label="CLAUDE.md")
    assert second == first


def test_extract_managed_block_returns_inner_body_or_none() -> None:
    assert extract_managed_block("# Plain file without markers\n") is None
    doc = f"before\n{START_MARKER}\nalpha\nbeta\n{END_MARKER}\nafter\n"
    assert extract_managed_block(doc) == "alpha\nbeta"


@pytest.mark.parametrize(
    ("bad_text", "expected_fragment"),
    [
        (f"line1\n{START_MARKER}\nno close here\n", "AGENTS.md: unclosed start marker"),
        (f"line1\nline2\n{END_MARKER}\n", "AGENTS.md: stray end marker"),
        (f"{END_MARKER}\nmiddle\n{START_MARKER}\n", "AGENTS.md: reversed markers"),
        (
            f"{START_MARKER}\na\n{START_MARKER}\nb\n{END_MARKER}\n",
            "AGENTS.md: duplicate start marker",
        ),
        (
            f"{START_MARKER}\na\n{END_MARKER}\n{END_MARKER}\n",
            "AGENTS.md: duplicate end marker",
        ),
    ],
)
def test_malformed_markers_raise_marker_error_with_filename_and_line_numbers(
    bad_text: str,
    expected_fragment: str,
) -> None:
    with pytest.raises(MarkerError) as exc_info:
        validate_markers(bad_text, path_label="AGENTS.md")
    msg = str(exc_info.value)
    assert expected_fragment in msg
    assert any(ch.isdigit() for ch in msg)

    with pytest.raises(MarkerError):
        upsert_managed_block(bad_text, "replacement", path_label="AGENTS.md")

    with pytest.raises(MarkerError):
        upsert_managed_block(None, f"nested {START_MARKER}", path_label="AGENTS.md")


def test_upsert_append_preserves_crlf_double_newline_without_extra_blank_line() -> None:
    existing = "# Header\r\nLine 2\r\n\r\n"
    result = upsert_managed_block(existing, "Managed line\nSecond line")
    assert result == f"{existing}{START_MARKER}\r\nManaged line\r\nSecond line\r\n{END_MARKER}\r\n"
    assert "\n" not in result.replace("\r\n", "")

    single_crlf = "# Header\r\nLine 2\r\n"
    result_single = upsert_managed_block(single_crlf, "Managed line")
    assert result_single == f"{single_crlf}\r\n{START_MARKER}\r\nManaged line\r\n{END_MARKER}\r\n"
    assert "\n" not in result_single.replace("\r\n", "")


def test_remove_managed_block_strips_block_preserving_surrounding_eol_and_handles_empty_and_absent() -> None:
    # Absent block returns original untouched with removed=False
    plain = "# User Rules\nKeep me.\n"
    assert remove_managed_block(plain) == (plain, False)

    # Standalone managed block becomes empty string
    only_block = upsert_managed_block(None, "Line A\nLine B")
    assert remove_managed_block(only_block) == ("", True)

    # Header + block round-trips back to header (LF and CRLF)
    with_header_lf = upsert_managed_block("# Header\nKeep.\n", "Managed")
    assert remove_managed_block(with_header_lf) == ("# Header\nKeep.\n", True)

    with_header_crlf = upsert_managed_block("# Header\r\nKeep.\r\n", "Managed")
    assert remove_managed_block(with_header_crlf) == ("# Header\r\nKeep.\r\n", True)

    # Block + footer strips leading blank lines cleanly
    with_footer = f"{START_MARKER}\nManaged\n{END_MARKER}\n\n# Footer\nEnd.\n"
    assert remove_managed_block(with_footer) == ("# Footer\nEnd.\n", True)

    # Header + block + footer collapses extra blank lines at splice boundary (LF and CRLF)
    middle_lf = f"# Header\n\n{START_MARKER}\nManaged\n{END_MARKER}\n\n# Footer\n"
    assert remove_managed_block(middle_lf) == ("# Header\n\n# Footer\n", True)

    middle_crlf = f"# Header\r\n\r\n{START_MARKER}\r\nManaged\r\n{END_MARKER}\r\n\r\n# Footer\r\n"
    cleaned_crlf, removed_crlf = remove_managed_block(middle_crlf)
    assert removed_crlf is True
    assert cleaned_crlf == "# Header\r\n\r\n# Footer\r\n"
    assert "\n" not in cleaned_crlf.replace("\r\n", "")

    # Tight splice without blank lines stays tight
    tight = f"Line 1\n{START_MARKER}\nManaged\n{END_MARKER}\nLine 2\n"
    assert remove_managed_block(tight) == ("Line 1\nLine 2\n", True)

    # Malformed markers still raise MarkerError
    with pytest.raises(MarkerError):
        remove_managed_block(f"{START_MARKER}\nunclosed\n", path_label="AGENTS.md")


def test_markers_ignore_inline_prose_and_fenced_code_blocks() -> None:
    prose_and_fences = (
        "# Repo Docs\n\n"
        f"Workflow kit wraps blocks between `{START_MARKER}` and `{END_MARKER}` inline.\n\n"
        "```markdown\n"
        f"{START_MARKER}\n"
        "example inside backtick fence\n"
        f"{END_MARKER}\n"
        "```\n\n"
        "   ~~~~html\n"
        f"{START_MARKER}\n"
        "unclosed example inside tilde fence\n"
        "   ~~~~\n\n"
        "````markdown\n"
        "```text\n"
        f"{END_MARKER}\n"
        "```\n"
        "````\n"
    )
    # No standalone markers outside fences -> valid and extract returns None
    validate_markers(prose_and_fences, path_label="AGENTS.md")
    assert extract_managed_block(prose_and_fences) is None
    assert remove_managed_block(prose_and_fences) == (prose_and_fences, False)

    # Upsert appends cleanly without tripping over prose or fenced examples
    appended = upsert_managed_block(prose_and_fences, "Real managed body", path_label="AGENTS.md")
    assert extract_managed_block(appended) == "Real managed body"

    # Replacing updates only the real managed block and keeps fenced examples untouched
    updated = upsert_managed_block(appended, "Updated managed body", path_label="AGENTS.md")
    assert extract_managed_block(updated) == "Updated managed body"
    assert "example inside backtick fence" in updated
    assert "unclosed example inside tilde fence" in updated

    # Removal restores the original prose and fenced examples byte-for-byte
    stripped, removed = remove_managed_block(updated, path_label="AGENTS.md")
    assert removed is True
    assert stripped == prose_and_fences

    # Standalone markers with horizontal whitespace outside fences are recognized
    spaced = f"Header\n  {START_MARKER}  \nbody\n\t{END_MARKER}\t\nFooter\n"
    assert extract_managed_block(spaced) == "body"
    assert remove_managed_block(spaced) == ("Header\nFooter\n", True)
