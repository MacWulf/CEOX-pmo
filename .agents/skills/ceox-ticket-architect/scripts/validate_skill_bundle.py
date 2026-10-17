#!/usr/bin/env python3
"""Validate the four-skill CEOX bundle and its supported local dependencies.

Markdown support is intentionally bounded to single-line inline links/images
with simple labels of the form `[label](target)` (including balanced
parentheses, angle-bracket destinations and optional titles). Anchor support
covers ATX/Setext headings and raw HTML elements with quoted `id`/`name`
attributes. Heading slugs lowercase text, unescape HTML entities and backslash
escapes, reduce Markdown links/images to labels and code spans to contents,
remove basic emphasis markers and HTML tags, strip punctuation, convert
whitespace to hyphens, and suffix duplicate slugs with `-1`, `-2`, etc. This is
a bounded parser, not a full Markdown renderer. Reference-style links,
autolinks, HTML `href` attributes, unquoted HTML anchors, nested labels and
renderer-specific extensions are not parsed. Fenced code, simple top-level
indented code blocks, and inline code are excluded from Markdown link scanning;
HTML comments are excluded from link, anchor and dependency scanning.
basic relative `.json`/`.py` paths in inline code are checked as local
dependencies. Local paths and fragments are URL-decoded; external HTTP links
are not fetched.
"""

from __future__ import annotations

import argparse
import html
import re
import string
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit

EXPECTED = (
    "ceox-business-analyst",
    "ceox-jira-governance",
    "ceox-ticket-architect",
    "ceox-ticket-writer",
)
FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
LINK_START = re.compile(r"!?(?:\[[^\]\n]*\])\(")
FENCE_START = re.compile(r"^ {0,3}(`{3,}|~{3,})")
BACKTICK_RUN = re.compile(r"(?<!`)(?P<ticks>`+)(?!`)")
LOCAL_HELPER = re.compile(
    r"(?<![A-Za-z0-9_./<>$-])"
    r"(?P<path>(?:\.{1,2}/)?(?:[A-Za-z0-9_.-]+/)*[A-Za-z0-9_.-]+\.(?:json|py))"
    r"(?:#[A-Za-z0-9_.-]+)?",
    re.IGNORECASE,
)
AUTOLINK_URI = re.compile(r"[A-Za-z][A-Za-z0-9.+-]{1,31}:[^<>\s]*\Z")
AUTOLINK_EMAIL = re.compile(r"[^<>\s@]+@[^<>\s@]+\.[^<>\s@]+\Z")
ATX_HEADING = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+|$)(.*?)\s*$")
SETEXT_HEADING = re.compile(r"^ {0,3}(=+|-+)[ \t]*$")
THEMATIC_BREAK = re.compile(
    r"^ {0,3}(?:(?:\*[ \t]*){3,}|(?:-[ \t]*){3,}|(?:_[ \t]*){3,})$"
)
LIST_ITEM = re.compile(
    r"^(?P<indent> {0,3})(?P<marker>[-+*]|\d{1,9}[.)])"
    r"(?=[ \t]|\r?\n|\Z)(?P<spaces>[ \t]*)"
)
BLOCK_HTML_TAGS = frozenset(
    "address article aside base basefont blockquote body caption center col colgroup "
    "dd details dialog dir div dl dt fieldset figcaption figure footer form frame "
    "frameset h1 h2 h3 h4 h5 h6 head header hr html iframe legend li link main menu "
    "menuitem meta noframes ol optgroup option p param search section source summary "
    "table tbody td tfoot th thead title tr track ul".split()
)
RAW_TEXT_HTML_TAGS = frozenset({"script", "style", "textarea"})
RAW_TEXT_HTML_BLOCK_TAGS = RAW_TEXT_HTML_TAGS | {"pre"}
HTML_ATTRIBUTE_NAME = re.compile(r"[A-Za-z_:][A-Za-z0-9_.:-]*")


@dataclass(frozen=True)
class MarkdownLink:
    target: str
    line: int
    is_image: bool = False


@dataclass(frozen=True)
class ListIndentation:
    character_offset: int
    visual_column: int


@dataclass
class BundleAudit:
    errors: list[str]
    link_count: int
    reference_count: int
    reachable_reference_count: int
    helper_dependency_count: int


def audit_bundle(root: Path) -> BundleAudit:
    root = root.resolve()
    skill_root = root / ".agents" / "skills"
    package_dirs = tuple(skill_root / name for name in EXPECTED)
    errors: list[str] = []

    if not skill_root.is_dir():
        return BundleAudit(["Missing .agents/skills directory"], 0, 0, 0, 0)

    actual_ceox = {
        directory.name for directory in skill_root.glob("ceox-*") if directory.is_dir()
    }
    for unexpected in sorted(actual_ceox - set(EXPECTED)):
        errors.append(f"Unexpected CEOX skill directory: {unexpected}")
    for missing in sorted(set(EXPECTED) - actual_ceox):
        errors.append(f"Missing CEOX skill directory: {missing}")

    skill_root_resolved = skill_root.resolve()
    package_roots_list: list[Path] = []
    valid_package_dirs: set[Path] = set()
    for directory in package_dirs:
        resolved = directory.resolve()
        if not _is_within(resolved, skill_root_resolved):
            errors.append(f"Skill directory leaves bundle: {directory.relative_to(root)}")
            continue
        package_roots_list.append(resolved)
        valid_package_dirs.add(directory)
    package_roots = tuple(package_roots_list)
    entrypoints: list[Path] = []
    markdown_files: list[Path] = []
    for directory in package_dirs:
        if directory not in valid_package_dirs or not directory.is_dir():
            continue
        manifest = directory / "SKILL.md"
        if not manifest.is_file():
            errors.append(f"Missing skill manifest: {manifest.relative_to(root)}")
        else:
            entrypoints.append(manifest.resolve())
            try:
                content = manifest.read_text(encoding="utf-8")
            except (OSError, UnicodeError) as exc:
                errors.append(f"Cannot read skill manifest {manifest.relative_to(root)}: {exc}")
            else:
                frontmatter = FRONTMATTER.match(content)
                if not frontmatter:
                    errors.append(f"No YAML frontmatter: {manifest.relative_to(root)}")
                else:
                    name = re.search(r"(?m)^name:\s*(\S.*?)\s*$", frontmatter.group(1))
                    description = re.search(
                        r"(?m)^description:\s*(\S.*?)\s*$", frontmatter.group(1)
                    )
                    if not name or name.group(1).strip("'\"") != directory.name:
                        errors.append(f"Skill name mismatch: {manifest.relative_to(root)}")
                    if not description or not description.group(1).strip("'\""):
                        errors.append(
                            f"Missing skill description: {manifest.relative_to(root)}"
                        )

        try:
            markdown_files.extend(sorted(directory.rglob("*.md")))
        except OSError as exc:
            errors.append(f"Cannot enumerate skill directory {directory}: {exc}")

    anchors_by_file: dict[Path, set[str]] = {}
    contents: dict[Path, str] = {}
    graph: dict[Path, set[Path]] = {}
    helper_targets: set[Path] = set()
    link_count = 0
    known_markdown = {path.resolve() for path in markdown_files if path.is_file()}

    for source in markdown_files:
        source_resolved = source.resolve()
        if not any(_is_within(source_resolved, package_root) for package_root in package_roots):
            errors.append(f"Markdown source leaves skill bundle: {source}")
            continue
        try:
            body = source.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"Cannot read Markdown file {source.relative_to(root)}: {exc}")
            continue
        contents[source_resolved] = body
        anchors_by_file[source_resolved] = _heading_anchors(body)
        graph[source_resolved] = set()

    for source in markdown_files:
        source_resolved = source.resolve()
        body = contents.get(source_resolved)
        if body is None:
            continue
        clean, code_spans = _document_text(body)
        for link in _extract_links(clean):
            try:
                parsed = urlsplit(link.target.strip())
            except ValueError:
                link_count += 1
                errors.append(
                    f"Malformed Markdown link target {link.target}: "
                    f"{source.relative_to(root)}:{link.line}"
                )
                continue
            if parsed.scheme or parsed.netloc or not link.target.strip() or link.target.strip().startswith("$"):
                continue

            link_count += 1
            decoded_path = unquote(parsed.path)
            destination = (
                (source.parent / decoded_path).resolve()
                if decoded_path
                else source_resolved
            )
            if destination.suffix.lower() in {".json", ".py"}:
                helper_targets.add(destination)
            if not any(_is_within(destination, package_root) for package_root in package_roots):
                errors.append(
                    f"Link leaves skill bundle: {link.target}: "
                    f"{source.relative_to(root)}:{link.line}"
                )
                continue
            if not destination.is_file():
                errors.append(
                    f"Broken local link {link.target}: {source.relative_to(root)}:{link.line}"
                )
                continue
            if destination.suffix.lower() == ".md" and destination in known_markdown:
                if not link.is_image:
                    graph[source_resolved].add(destination)
                fragment = unquote(parsed.fragment)
                if fragment and fragment not in anchors_by_file.get(destination, set()):
                    errors.append(
                        f"Missing anchor #{fragment} in {destination.relative_to(root)} "
                        f"from {source.relative_to(root)}:{link.line}"
                    )

        package_root = _owning_package(source_resolved, package_roots)
        for snippet in code_spans:
            for match in LOCAL_HELPER.finditer(snippet):
                raw_path = match.group("path")
                target, outside = _resolve_helper(
                    raw_path, source, root, package_root, package_roots
                )
                helper_targets.add(target)
                if outside:
                    errors.append(
                        f"Dependency leaves skill bundle: {raw_path}: "
                        f"{source.relative_to(root)}"
                    )
                elif not target.is_file():
                    errors.append(
                        f"Missing local JSON/Python dependency {raw_path}: "
                        f"{source.relative_to(root)}"
                    )

    reachable: set[Path] = set()
    pending = list(entrypoints)
    while pending:
        current = pending.pop()
        if current in reachable:
            continue
        reachable.add(current)
        pending.extend(graph.get(current, ()) - reachable)

    references = {
        path.resolve()
        for path in markdown_files
        if path.is_file() and "references" in path.parts
    }
    unreachable = sorted(references - reachable, key=str)
    for path in unreachable:
        errors.append(f"Unreachable reference from skill entrypoints: {path.relative_to(root)}")

    return BundleAudit(
        errors=errors,
        link_count=link_count,
        reference_count=len(references),
        reachable_reference_count=len(references & reachable),
        helper_dependency_count=len(helper_targets),
    )


def validate_bundle(root: Path) -> tuple[list[str], int]:
    """Compatibility wrapper retained for existing callers and unit tests."""
    audit = audit_bundle(root)
    return audit.errors, audit.link_count


def _document_text(content: str) -> tuple[str, list[str]]:
    content = _strip_frontmatter(content)
    without_fences = _strip_fenced_code(content)
    without_comments = _strip_html_comments(without_fences)
    without_raw_blocks = _mask_raw_html_blocks(without_comments)
    without_blocks = _strip_indented_code(without_raw_blocks)
    attribute_masked = _mask_html_tag_attributes(without_blocks)
    return _mask_inline_code(attribute_masked)


def _strip_fenced_code(content: str) -> str:
    result: list[str] = []
    fence_char: str | None = None
    fence_length = 0
    fence_quote_depth = 0
    fence_list_indent = 0
    list_indents: list[ListIndentation] = []
    list_quote_depth: int | None = None
    paragraph_open = False
    inline_code_ranges = [(start, end) for start, end, _span in _inline_code_spans(content)]
    in_html_comment = False
    raw_text_tag: str | None = None
    line_offset = 0
    for line in content.splitlines(keepends=True):
        current_line_offset = line_offset
        line_offset += len(line)
        markdown_line, quote_depth = _strip_blockquote_prefixes(
            line.expandtabs(4)
        )
        if quote_depth != list_quote_depth:
            list_indents.clear()
            paragraph_open = False
            list_quote_depth = quote_depth
        line_indent = len(markdown_line) - len(markdown_line.lstrip(" "))
        blank = not markdown_line.strip()

        if raw_text_tag is not None:
            in_html_comment, raw_text_tag = _advance_html_comment_state(
                line,
                current_line_offset,
                False,
                raw_text_tag,
                inline_code_ranges,
            )
            result.append(line)
            continue

        if fence_char is not None and (
            quote_depth < fence_quote_depth
            or (fence_list_indent and not blank and line_indent < fence_list_indent)
        ):
            fence_char = None
            fence_length = 0
            fence_quote_depth = 0
            fence_list_indent = 0

        if fence_char is not None:
            fence_line = markdown_line
            if fence_list_indent and line_indent >= fence_list_indent:
                fence_offset = _indent_offset_for_column(
                    markdown_line, fence_list_indent
                ).character_offset
                fence_line = markdown_line[fence_offset:]
            closing = re.match(
                rf"^ {{0,3}}{re.escape(fence_char)}{{{fence_length},}}[ \t]*(?:\r?\n)?$",
                fence_line,
            )
            if closing and quote_depth == fence_quote_depth:
                fence_char = None
                fence_length = 0
                fence_quote_depth = 0
                fence_list_indent = 0
            result.append("\n" if line.endswith("\n") else "")
            continue

        if in_html_comment:
            in_html_comment, raw_text_tag = _advance_html_comment_state(
                line, current_line_offset, True, None, inline_code_ranges
            )
            result.append(line)
            continue

        had_list_context = bool(list_indents)
        while (
            list_indents
            and not blank
            and line_indent < list_indents[-1].visual_column
        ):
            list_indents.pop()
        container = (
            _indent_offset_for_column(
                markdown_line, list_indents[-1].visual_column
            )
            if list_indents and line_indent >= list_indents[-1].visual_column
            else ListIndentation(0, 0)
        )
        container_indent = container.character_offset
        list_line = markdown_line[container_indent:] if container_indent else markdown_line
        marker = LIST_ITEM.match(list_line)
        noninterrupting_marker = _is_noninterrupting_list_marker(
            marker, list_line, paragraph_open, had_list_context
        )
        if noninterrupting_marker:
            marker = None
        if marker:
            content = _list_item_content_start(marker, container.visual_column)
            item_indent = ListIndentation(
                container_indent + content.character_offset,
                content.visual_column,
            )
            if list_indents and container.visual_column == list_indents[-1].visual_column:
                if item_indent.visual_column > list_indents[-1].visual_column:
                    list_indents.append(item_indent)
                else:
                    list_indents[-1] = item_indent
            else:
                list_indents.append(item_indent)
            fence_line = list_line[content.character_offset:]
            opener_list_indent = item_indent.visual_column
        else:
            fence_line = list_line
            opener_list_indent = container.visual_column

        match = FENCE_START.match(fence_line)
        if match:
            if (
                match.group(1)[0] == "`"
                and "`" in fence_line[match.end() :]
            ):
                match = None
        if match:
            fence_char = match.group(1)[0]
            fence_length = len(match.group(1))
            fence_quote_depth = quote_depth
            fence_list_indent = opener_list_indent
            result.append("\n" if line.endswith("\n") else "")
            paragraph_open = False
        else:
            result.append(line)
            in_html_comment, raw_text_tag = _advance_html_comment_state(
                line, current_line_offset, False, None, inline_code_ranges
            )
            if not noninterrupting_marker:
                paragraph_open = (
                    not blank
                    and not bool(ATX_HEADING.match(fence_line))
                    and not bool(SETEXT_HEADING.match(fence_line))
                    and not bool(THEMATIC_BREAK.match(fence_line))
                )
    return "".join(result)


def _strip_indented_code(content: str) -> str:
    result: list[str] = []
    in_code = False
    previous_blank = True
    previous_paragraph = False
    list_indents: list[ListIndentation] = []
    list_quote_depth: int | None = None
    for line in content.splitlines(keepends=True):
        markdown_line, quote_depth = _strip_blockquote_prefixes(
            line.expandtabs(4)
        )
        if quote_depth != list_quote_depth:
            list_indents.clear()
            if list_quote_depth is not None:
                in_code = False
                previous_blank = True
                previous_paragraph = False
            list_quote_depth = quote_depth
        line_indent = len(markdown_line) - len(markdown_line.lstrip(" "))
        blank = not markdown_line.strip()
        had_list_context = bool(list_indents)
        while (
            list_indents
            and not blank
            and line_indent < list_indents[-1].visual_column
        ):
            list_indents.pop()
        container = (
            _indent_offset_for_column(
                markdown_line, list_indents[-1].visual_column
            )
            if list_indents and line_indent >= list_indents[-1].visual_column
            else ListIndentation(0, 0)
        )
        container_indent = container.character_offset
        list_line = markdown_line[container_indent:] if container_indent else markdown_line
        marker = LIST_ITEM.match(list_line)
        noninterrupting_marker = _is_noninterrupting_list_marker(
            marker, list_line, previous_paragraph, had_list_context
        )
        if noninterrupting_marker:
            marker = None
        if marker:
            in_code = False
            previous_blank = True
            previous_paragraph = False
            content = _list_item_content_start(marker, container.visual_column)
            item_indent = ListIndentation(
                container_indent + content.character_offset,
                content.visual_column,
            )
            if list_indents and container.visual_column == list_indents[-1].visual_column:
                if item_indent.visual_column > list_indents[-1].visual_column:
                    list_indents.append(item_indent)
                else:
                    list_indents[-1] = item_indent
            else:
                list_indents.append(item_indent)
            code_line = list_line[content.character_offset:]
        else:
            code_line = list_line
        blank = not code_line.strip()
        indented = code_line.startswith("    ") or code_line.startswith("\t")
        if indented and (in_code or previous_blank or not previous_paragraph):
            in_code = True
            result.append("\n" if line.endswith("\n") else "")
        else:
            in_code = False
            result.append(line)
        if noninterrupting_marker:
            previous_blank = False
            previous_paragraph = True
        elif blank:
            previous_blank = True
            previous_paragraph = False
        elif not indented or not in_code:
            previous_blank = False
            previous_paragraph = not bool(ATX_HEADING.match(code_line)) and not bool(
                SETEXT_HEADING.match(code_line)
            ) and not bool(THEMATIC_BREAK.match(code_line))
        else:
            previous_paragraph = False
    return "".join(result)


def _strip_html_comments(content: str) -> str:
    """Mask HTML comments while preserving line positions and inline code."""
    masked = list(content)
    raw_text_tags: dict[int, tuple[int, str]] = {}
    html_tags: dict[int, int] = {}
    for start, end, _attributes_start, is_closing in _html_tag_ranges(content):
        html_tags[start] = end
        if is_closing:
            continue
        name_match = re.match(r"<[A-Za-z][A-Za-z0-9:-]*", content[start:end])
        if name_match:
            name = name_match.group(0)[1:].lower()
            if name in RAW_TEXT_HTML_TAGS:
                raw_text_tags[start] = (end, name)
    for match in re.finditer(
        r"<(script|style|textarea)(?=\s|/?>|$)", content, re.IGNORECASE
    ):
        start = match.start()
        if start not in raw_text_tags and not _has_odd_backslash_escape(
            content, start
        ):
            raw_text_tags[start] = (match.end(), match.group(1).lower())
    cursor = 0
    while cursor < len(content):
        if content.startswith("<!--", cursor) and not _has_odd_backslash_escape(
            content, cursor
        ):
            closing = content.find("-->", cursor + 4)
            end = len(content) if closing == -1 else closing + 3
            for index in range(cursor, end):
                if masked[index] not in "\r\n":
                    masked[index] = " "
            cursor = end
            continue

        opening = BACKTICK_RUN.match(content, cursor)
        if opening:
            if not _has_odd_backslash_escape(content, opening.start()):
                closing = _find_backtick_closer(content, opening.end(), len(opening.group()))
                if closing:
                    cursor = closing.end()
                    continue
            cursor = opening.end()
            continue
        raw_tag = raw_text_tags.get(cursor)
        if raw_tag:
            end, name = raw_tag
            closing = re.search(
                rf"</{re.escape(name)}\s*>", content[end:], re.IGNORECASE
            )
            cursor = end + closing.end() if closing else len(content)
            continue
        tag_end = html_tags.get(cursor)
        if tag_end is not None:
            cursor = tag_end
            continue
        cursor += 1
    return "".join(masked)


def _advance_html_comment_state(
    line: str,
    line_offset: int,
    in_comment: bool,
    raw_text_tag: str | None,
    inline_code_ranges: list[tuple[int, int]],
) -> tuple[bool, str | None]:
    cursor = 0
    html_tags = {
        start: (end, is_closing, name)
        for start, end, _attributes_start, is_closing in _html_tag_ranges(line)
        if (
            name_match := re.match(
                r"</?([A-Za-z][A-Za-z0-9:-]*)", line[start:end]
            )
        )
        and (name := name_match.group(1).lower())
    }
    while cursor < len(line):
        if raw_text_tag:
            closing = re.search(
                rf"</{re.escape(raw_text_tag)}\s*>", line[cursor:], re.IGNORECASE
            )
            if closing is None:
                return in_comment, raw_text_tag
            cursor += closing.end()
            raw_text_tag = None
            continue

        if in_comment:
            closing = line.find("-->", cursor)
            if closing == -1:
                return True, None
            cursor = closing + 3
            in_comment = False
            continue

        protected = next(
            (
                end
                for start, end in inline_code_ranges
                if start <= line_offset + cursor < end
            ),
            None,
        )
        if protected is not None:
            cursor = min(len(line), protected - line_offset)
            continue

        tag = html_tags.get(cursor)
        if tag:
            end, is_closing, name = tag
            if not is_closing and name in RAW_TEXT_HTML_TAGS:
                raw_text_tag = name
            cursor = end
            continue

        if line.startswith("<!--", cursor) and not _has_odd_backslash_escape(
            line, cursor
        ):
            closing = line.find("-->", cursor + 4)
            if closing == -1:
                return True, None
            cursor = closing + 3
            continue

        raw_opener = re.match(
            r"<(script|style|textarea)(?=\s|/?>|$)", line[cursor:], re.IGNORECASE
        )
        if raw_opener and not _has_odd_backslash_escape(line, cursor):
            raw_text_tag = raw_opener.group(1).lower()
            cursor += raw_opener.end()
            continue

        cursor += 1
    return in_comment, raw_text_tag


def _mask_inline_code(content: str) -> tuple[str, list[str]]:
    code_spans: list[str] = []
    output: list[str] = []
    cursor = 0
    for start, end, span in _inline_code_spans(content):
        output.append(content[cursor:start])
        code_spans.append(span)
        output.append(re.sub(r"[^\n]", " ", content[start:end]))
        cursor = end
    output.append(content[cursor:])
    return "".join(output), code_spans


def _has_odd_backslash_escape(content: str, position: int) -> bool:
    count = 0
    before = position - 1
    while before >= 0 and content[before] == "\\":
        count += 1
        before -= 1
    return count % 2 == 1


def _find_backtick_closer(content: str, position: int, tick_count: int) -> re.Match[str] | None:
    cursor = position
    while match := BACKTICK_RUN.search(content, cursor):
        if len(match.group()) == tick_count:
            return match
        cursor = match.end()
    return None


def _inline_code_spans(content: str) -> list[tuple[int, int, str]]:
    spans: list[tuple[int, int, str]] = []
    cursor = 0
    while opening := BACKTICK_RUN.search(content, cursor):
        if _has_odd_backslash_escape(content, opening.start()):
            cursor = opening.end()
            continue
        closing = _find_backtick_closer(content, opening.end(), len(opening.group()))
        if closing is None:
            cursor = opening.end()
            continue
        spans.append((opening.start(), closing.end(), content[opening.end():closing.start()]))
        cursor = closing.end()
    return spans


def _extract_links(content: str) -> list[MarkdownLink]:
    links: list[MarkdownLink] = []
    cursor = 0
    while match := LINK_START.search(content, cursor):
        link_start = match.start()
        is_image = content[link_start] == "!"
        if _has_odd_backslash_escape(content, link_start):
            if content[link_start] == "!":
                link_start += 1
                is_image = False
            else:
                cursor = match.start() + 1
                continue

        parsed = _parse_link_destination(content, match.end())
        if parsed is None:
            cursor = match.end()
            continue
        target, end = parsed
        target = _unescape_markdown_destination(target)
        line = content.count("\n", 0, link_start) + 1
        links.append(MarkdownLink(target=target, line=line, is_image=is_image))
        cursor = end
    return links


def _unescape_markdown_destination(destination: str) -> str:
    output: list[str] = []
    cursor = 0
    while cursor < len(destination):
        if (
            destination[cursor] == "\\"
            and cursor + 1 < len(destination)
            and destination[cursor + 1] in string.punctuation
        ):
            output.append(destination[cursor + 1])
            cursor += 2
        else:
            output.append(destination[cursor])
            cursor += 1
    return html.unescape("".join(output))


def _parse_link_destination(content: str, position: int) -> tuple[str, int] | None:
    cursor = position
    while cursor < len(content) and content[cursor] in " \t":
        cursor += 1
    if cursor >= len(content) or content[cursor] in "\r\n":
        return None

    if content[cursor] == "<":
        start = cursor + 1
        cursor = start
        while cursor < len(content):
            if content[cursor] == "\\":
                cursor += 2
                continue
            if content[cursor] == ">":
                target = content[start:cursor]
                return _finish_link_title(content, cursor + 1, target)
            cursor += 1
        return None

    start = cursor
    depth = 0
    while cursor < len(content):
        char = content[cursor]
        if char == "\\":
            cursor += 2
            continue
        if char == "(":
            depth += 1
        elif char == ")":
            if depth == 0:
                return content[start:cursor], cursor + 1
            depth -= 1
        elif char in " \t\r\n" and depth == 0:
            return _finish_link_title(content, cursor, content[start:cursor])
        cursor += 1
    return None


def _finish_link_title(
    content: str, position: int, target: str
) -> tuple[str, int] | None:
    cursor = position
    while cursor < len(content) and content[cursor] in " \t":
        cursor += 1
    if cursor < len(content) and content[cursor] == ")":
        return target, cursor + 1
    if cursor < len(content) and content[cursor] in "'\"(":
        opener = content[cursor]
        closer = ")" if opener == "(" else opener
        cursor += 1
        depth = 1 if opener == "(" else 0
        while cursor < len(content):
            if content[cursor] == "\\":
                cursor += 2
                continue
            if opener == "(" and content[cursor] == "(":
                depth += 1
            elif content[cursor] == closer:
                if opener != "(" or depth == 1:
                    cursor += 1
                    break
                depth -= 1
            cursor += 1
        while cursor < len(content) and content[cursor] in " \t":
            cursor += 1
        if cursor < len(content) and content[cursor] == ")":
            return target, cursor + 1
    return None


def _heading_anchors(content: str) -> set[str]:
    content = _strip_frontmatter(content)
    without_fences = _strip_fenced_code(content)
    without_comments = _strip_html_comments(without_fences)
    without_raw_blocks = _mask_raw_html_blocks(without_comments)
    without_blocks = _strip_indented_code(without_raw_blocks)
    anchor_source = _mask_raw_html_blocks(
        without_comments, mask_element_blocks=False
    )
    visible, _code_spans = _mask_inline_code(
        _strip_indented_code(anchor_source)
    )
    anchors = _html_anchor_values(visible)
    raw_lines = _mask_multiline_code_spans(without_blocks).splitlines()
    lines: list[str] = []
    quote_depths: list[int] = []
    list_contexts: list[tuple[int, ...]] = []
    noninterrupting_markers: list[bool] = []
    list_indents: list[ListIndentation] = []
    list_item_ids: list[int] = []
    next_list_item_id = 0
    list_quote_depth: int | None = None
    paragraph_open = False
    for original in raw_lines:
        line, quote_depth = _strip_blockquote_prefixes(original.expandtabs(4))
        if quote_depth != list_quote_depth:
            list_indents.clear()
            list_item_ids.clear()
            paragraph_open = False
            list_quote_depth = quote_depth
        indent = len(line) - len(line.lstrip(" "))
        had_list_context = bool(list_indents)
        if line.strip():
            while list_indents and indent < list_indents[-1].visual_column:
                list_indents.pop()
                list_item_ids.pop()
        container = (
            _indent_offset_for_column(line, list_indents[-1].visual_column)
            if list_indents and indent >= list_indents[-1].visual_column
            else ListIndentation(0, 0)
        )
        container_indent = container.character_offset
        list_line = line[container_indent:] if container_indent else line
        marker = LIST_ITEM.match(list_line)
        noninterrupting_marker = _is_noninterrupting_list_marker(
            marker, list_line, paragraph_open, had_list_context
        )
        if noninterrupting_marker:
            marker = None
        if marker:
            content = _list_item_content_start(marker, container.visual_column)
            item_indent = ListIndentation(
                container_indent + content.character_offset,
                content.visual_column,
            )
            if list_indents and container.visual_column == list_indents[-1].visual_column:
                if item_indent.visual_column > list_indents[-1].visual_column:
                    list_indents.append(item_indent)
                    list_item_ids.append(next_list_item_id)
                else:
                    list_indents[-1] = item_indent
                    list_item_ids[-1] = next_list_item_id
            else:
                list_indents.append(item_indent)
                list_item_ids.append(next_list_item_id)
            next_list_item_id += 1
            line = list_line[content.character_offset:]
        else:
            line = list_line
        lines.append(line)
        quote_depths.append(quote_depth)
        list_contexts.append(tuple(list_item_ids))
        noninterrupting_markers.append(noninterrupting_marker)
        if not noninterrupting_marker:
            paragraph_open = (
                bool(line.strip())
                and not bool(ATX_HEADING.match(line))
                and not bool(SETEXT_HEADING.match(line))
                and not bool(THEMATIC_BREAK.match(line))
            )

    headings: list[str] = []

    for index, line in enumerate(lines):
        quote_depth = quote_depths[index]
        setext = SETEXT_HEADING.match(line)
        if setext and not noninterrupting_markers[index]:
            paragraph: list[str] = []
            previous_index = index - 1
            while previous_index >= 0:
                previous = lines[previous_index]
                previous_quote_depth = quote_depths[previous_index]
                previous = previous.strip()
                if (
                    previous_quote_depth != quote_depth
                    or list_contexts[previous_index] != list_contexts[index]
                    or not previous
                    or ATX_HEADING.match(previous)
                    or (
                        SETEXT_HEADING.match(previous)
                        and not noninterrupting_markers[previous_index]
                    )
                    or THEMATIC_BREAK.match(previous)
                ):
                    break
                paragraph.insert(0, previous)
                previous_index -= 1
            if paragraph:
                headings.append(" ".join(paragraph))
            continue

        atx = ATX_HEADING.match(line)
        if atx:
            text = re.sub(r"[ \t]+#+[ \t]*$", "", atx.group(2)).strip()
            headings.append(text)

    seen: set[str] = set()
    for heading in headings:
        base = _github_slug(heading)
        candidate = base
        suffix = 1
        while candidate in seen:
            candidate = f"{base}-{suffix}"
            suffix += 1
        seen.add(candidate)
        if candidate:
            anchors.add(candidate)
    return anchors


def _mask_multiline_code_spans(content: str) -> str:
    output: list[str] = []
    cursor = 0
    for start, end, span in _inline_code_spans(content):
        if "\n" not in span:
            continue
        output.append(content[cursor:start])
        output.append(re.sub(r"[^\n]", " ", content[start:end]))
        cursor = end
    output.append(content[cursor:])
    return "".join(output)


def _html_anchor_values(content: str) -> set[str]:
    anchors: set[str] = set()
    raw_text_tag: str | None = None
    tags = _html_tag_ranges(content)
    complete_ranges = [
        (start, end) for start, end, _attributes_start, _is_closing in tags
    ]
    for match in re.finditer(
        r"<(script|style|textarea)(?=\s|/?>|$)", content, re.IGNORECASE
    ):
        if not _has_odd_backslash_escape(content, match.start()) and not any(
            start <= match.start() < end for start, end in complete_ranges
        ):
            tags.append((match.start(), match.end(), match.end(), False))
    tags.sort(key=lambda tag: tag[0])
    for start, end, attributes_start, is_closing in tags:
        name_match = re.match(r"</?([A-Za-z][A-Za-z0-9:-]*)", content[start:end])
        name = name_match.group(1).lower() if name_match else ""
        if raw_text_tag:
            if is_closing and name == raw_text_tag:
                raw_text_tag = None
            continue
        if not is_closing:
            anchors.update(
                _quoted_anchor_attributes(
                    content, attributes_start, end - 1, allow_name=name == "a"
                )
            )
            if name in RAW_TEXT_HTML_TAGS:
                raw_text_tag = name
    return anchors


def _mask_raw_html_blocks(
    content: str, *, mask_element_blocks: bool = True
) -> str:
    output: list[str] = []
    in_block = False
    block_quote_depth = 0
    block_list_indent = 0
    close_tag: str | None = None
    close_marker: str | None = None
    paragraph_open = False
    list_indents: list[ListIndentation] = []
    list_quote_depth: int | None = None
    for line in content.splitlines(keepends=True):
        markdown_line, quote_depth = _strip_blockquote_prefixes(
            line.expandtabs(4)
        )
        if quote_depth != list_quote_depth:
            list_indents.clear()
            if list_quote_depth is not None:
                paragraph_open = False
            list_quote_depth = quote_depth
        line_indent = len(markdown_line) - len(markdown_line.lstrip(" "))
        blank = not markdown_line.strip()
        if in_block:
            if quote_depth < block_quote_depth or (
                block_list_indent and not blank and line_indent < block_list_indent
            ):
                in_block = False
                close_tag = None
                close_marker = None
                paragraph_open = False
                block_list_indent = 0
            elif blank and close_tag is None and close_marker is None:
                output.append(line)
                in_block = False
                close_tag = None
                close_marker = None
                block_list_indent = 0
                paragraph_open = False
                continue
            else:
                output.append(re.sub(r"[^\r\n]", " ", line))
                block_line = (
                    markdown_line[
                        _indent_offset_for_column(
                            markdown_line, block_list_indent
                        ).character_offset :
                    ]
                    if block_list_indent and line_indent >= block_list_indent
                    else markdown_line
                )
                if close_tag and re.search(
                    rf"</{re.escape(close_tag)}\s*>", block_line, re.IGNORECASE
                ):
                    in_block = False
                    close_tag = None
                    block_list_indent = 0
                    paragraph_open = False
                elif close_marker and close_marker in block_line:
                    in_block = False
                    close_marker = None
                    block_list_indent = 0
                    paragraph_open = False
                continue

        if blank:
            output.append(line)
            paragraph_open = False
            continue

        had_list_context = bool(list_indents)
        while list_indents and line_indent < list_indents[-1].visual_column:
            list_indents.pop()
        container = (
            _indent_offset_for_column(
                markdown_line, list_indents[-1].visual_column
            )
            if list_indents and line_indent >= list_indents[-1].visual_column
            else ListIndentation(0, 0)
        )
        container_indent = container.character_offset
        list_line = markdown_line[container_indent:] if container_indent else markdown_line
        marker = LIST_ITEM.match(list_line)
        noninterrupting_marker = _is_noninterrupting_list_marker(
            marker, list_line, paragraph_open, had_list_context
        )
        if noninterrupting_marker:
            marker = None
        if marker:
            content = _list_item_content_start(marker, container.visual_column)
            item_indent = ListIndentation(
                container_indent + content.character_offset,
                content.visual_column,
            )
            if list_indents and container.visual_column == list_indents[-1].visual_column:
                if item_indent.visual_column > list_indents[-1].visual_column:
                    list_indents.append(item_indent)
                else:
                    list_indents[-1] = item_indent
            else:
                list_indents.append(item_indent)
            paragraph_open = False
            block_line = list_line[content.character_offset:]
            opener_list_indent = item_indent.visual_column
        else:
            block_line = list_line
            opener_list_indent = container.visual_column

        indent = len(block_line) - len(block_line.lstrip(" "))
        marker_text = block_line[indent:]
        close_marker = None
        if indent <= 3:
            if marker_text.startswith("<?"):
                close_marker = "?>"
            elif marker_text.startswith("<![CDATA["):
                close_marker = "]]>"
            elif re.match(r"<![A-Z]", marker_text):
                close_marker = ">"
        if close_marker:
            block_quote_depth = quote_depth
            block_list_indent = opener_list_indent
            in_block = True
            close_tag = None
            paragraph_open = False
            output.append(re.sub(r"[^\r\n]", " ", line))
            if close_marker in marker_text:
                in_block = False
                close_marker = None
                block_list_indent = 0
            continue

        raw_text_opener = (
            re.match(
                r"<(script|pre|style|textarea)(?=\s|/?>|$)",
                marker_text,
                re.IGNORECASE,
            )
            if mask_element_blocks and indent <= 3
            else None
        )
        if raw_text_opener:
            name = raw_text_opener.group(1).lower()
            block_quote_depth = quote_depth
            block_list_indent = opener_list_indent
            in_block = True
            close_tag = name
            close_marker = None
            paragraph_open = False
            output.append(re.sub(r"[^\r\n]", " ", line))
            if re.search(rf"</{re.escape(name)}\s*>", marker_text, re.IGNORECASE):
                in_block = False
                close_tag = None
                block_list_indent = 0
            continue

        block_tag_scanning = mask_element_blocks and indent <= 3
        block_tags = _html_tag_ranges(marker_text) if block_tag_scanning else []
        block_tag_name = (
            re.match(r"</?([A-Za-z][A-Za-z0-9:-]*)", marker_text)
            if block_tag_scanning
            else None
        )
        complete_block_tag = bool(block_tags and block_tags[0][0] == 0)
        incomplete_bare_block_tag = bool(
            block_tag_name
            and block_tag_scanning
            and not block_tags
            and not marker_text[block_tag_name.end() :].strip()
        )
        if (
            block_tag_name
            and block_tag_name.group(1).lower() in BLOCK_HTML_TAGS
            and (complete_block_tag or incomplete_bare_block_tag)
        ):
            block_quote_depth = quote_depth
            block_list_indent = opener_list_indent
            in_block = True
            close_tag = None
            close_marker = None
            paragraph_open = False
            output.append(re.sub(r"[^\r\n]", " ", line))
            continue

        tags = _html_tag_ranges(block_line) if mask_element_blocks and indent <= 3 else []
        if tags and tags[0][0] == indent:
            start, end, _attributes_start, is_closing = tags[0]
            name_match = re.match(
                r"</?([A-Za-z][A-Za-z0-9:-]*)", block_line[start:]
            )
            name = name_match.group(1).lower() if name_match else ""
            is_block_tag = name in BLOCK_HTML_TAGS or (
                not is_closing and name in RAW_TEXT_HTML_BLOCK_TAGS
            )
            is_standalone_tag = not block_line[end:].strip()
            if is_block_tag or (is_standalone_tag and not paragraph_open):
                block_quote_depth = quote_depth
                block_list_indent = opener_list_indent
                in_block = True
                close_tag = (
                    name if not is_closing and name in RAW_TEXT_HTML_BLOCK_TAGS else None
                )
                close_marker = None
                paragraph_open = False
                output.append(re.sub(r"[^\r\n]", " ", line))
                if close_tag and re.search(
                    rf"</{re.escape(close_tag)}\s*>", block_line, re.IGNORECASE
                ):
                    in_block = False
                    close_tag = None
                    block_list_indent = 0
                continue

        output.append(line)
        if not noninterrupting_marker:
            paragraph_open = (
                not bool(ATX_HEADING.match(block_line))
                and not bool(SETEXT_HEADING.match(block_line))
                and not bool(THEMATIC_BREAK.match(block_line))
            )
    return "".join(output)


def _html_tag_ranges(content: str) -> list[tuple[int, int, int, bool]]:
    ranges: list[tuple[int, int, int, bool]] = []
    cursor = 0
    while cursor < len(content):
        start = content.find("<", cursor)
        if start == -1:
            break
        if _has_odd_backslash_escape(content, start):
            cursor = start + 1
            continue
        autolink_end = _markdown_autolink_end(content, start)
        if autolink_end is not None:
            cursor = autolink_end
            continue
        tag_name = re.match(r"</?[A-Za-z][A-Za-z0-9:-]*", content[start:])
        if not tag_name:
            cursor = start + 1
            continue

        is_closing = content[start + 1] == "/"
        name_end = start + tag_name.end()
        allowed_boundary = " \t\r\n>" if is_closing else " \t\r\n/>"
        if name_end < len(content) and content[name_end] not in allowed_boundary:
            cursor = start + 1
            continue
        attributes_start = start + tag_name.end()
        end = attributes_start
        quote: str | None = None
        while end < len(content):
            char = content[end]
            if quote:
                if char == quote:
                    quote = None
            elif char in "'\"":
                quote = char
            elif char == ">" or char == "<":
                break
            end += 1
        if end >= len(content) or content[end] != ">" or quote:
            cursor = start + 1
            continue

        if not _valid_html_tag_attributes(
            content, attributes_start, end, is_closing=is_closing
        ):
            cursor = end + 1
            continue
        ranges.append((start, end + 1, attributes_start, is_closing))
        cursor = end + 1
    return ranges


def _valid_html_tag_attributes(
    content: str, start: int, end: int, *, is_closing: bool
) -> bool:
    """Check the CommonMark HTML tag attribute syntax within a parsed tag."""
    cursor = start
    if is_closing:
        return not content[cursor:end].strip()

    while cursor < end:
        whitespace_start = cursor
        while cursor < end and content[cursor].isspace():
            cursor += 1
        if cursor == end:
            return True
        if cursor == whitespace_start:
            return False
        if content[cursor] == "/":
            cursor += 1
            while cursor < end and content[cursor].isspace():
                cursor += 1
            return cursor == end

        attribute = HTML_ATTRIBUTE_NAME.match(content, cursor, end)
        if attribute is None:
            return False
        cursor = attribute.end()
        attribute_end = cursor
        while cursor < end and content[cursor].isspace():
            cursor += 1
        if cursor == end:
            return True
        if content[cursor] != "=":
            cursor = attribute_end
            continue

        cursor += 1
        while cursor < end and content[cursor].isspace():
            cursor += 1
        if cursor == end:
            return False
        if content[cursor] in "\"'":
            quote = content[cursor]
            cursor += 1
            while cursor < end and content[cursor] != quote:
                cursor += 1
            if cursor == end:
                return False
            cursor += 1
            continue

        value_start = cursor
        while (
            cursor < end
            and not content[cursor].isspace()
            and content[cursor] not in "\"'=<>`"
        ):
            cursor += 1
        if cursor == value_start:
            return False
    return True


def _markdown_autolink_end(content: str, start: int) -> int | None:
    if start >= len(content) or content[start] != "<":
        return None
    end = content.find(">", start + 1)
    if end == -1:
        return None
    destination = content[start + 1 : end]
    if AUTOLINK_URI.fullmatch(destination) or AUTOLINK_EMAIL.fullmatch(destination):
        return end + 1
    return None


def _remove_html_tags(content: str) -> str:
    output: list[str] = []
    cursor = 0
    for start, end, _attributes_start, _is_closing in _html_tag_ranges(content):
        output.append(content[cursor:start])
        cursor = end
    output.append(content[cursor:])
    return "".join(output)


def _mask_html_tag_attributes(content: str) -> str:
    masked = list(content)
    for start, end, attributes_start, _is_closing in _html_tag_ranges(content):
        if (
            attributes_start >= end - 1
            or not content[attributes_start].isspace()
            or "=" not in content[attributes_start : end - 1]
        ):
            continue
        for index in range(start, end):
            if masked[index] not in "\r\n":
                masked[index] = " "
    return "".join(masked)


def _quoted_anchor_attributes(
    content: str, start: int, end: int, *, allow_name: bool = True
) -> set[str]:
    anchors: set[str] = set()
    cursor = start
    while cursor < end:
        while cursor < end and (content[cursor].isspace() or content[cursor] == "/"):
            cursor += 1
        name_start = cursor
        while cursor < end and content[cursor] not in "\t\r\n =/>\"'":
            cursor += 1
        if cursor == name_start:
            cursor += 1
            continue
        name = content[name_start:cursor].lower()
        while cursor < end and content[cursor].isspace():
            cursor += 1
        if cursor >= end or content[cursor] != "=":
            continue
        cursor += 1
        while cursor < end and content[cursor].isspace():
            cursor += 1
        if cursor >= end or content[cursor] not in "'\"":
            while cursor < end and not content[cursor].isspace():
                cursor += 1
            continue
        delimiter = content[cursor]
        cursor += 1
        value_start = cursor
        while cursor < end and content[cursor] != delimiter:
            cursor += 1
        if cursor >= end:
            break
        if name == "id" or (name == "name" and allow_name):
            anchors.add(html.unescape(content[value_start:cursor]))
        cursor += 1
    return anchors


def _strip_blockquote(line: str) -> str:
    return _strip_blockquote_prefixes(line)[0]


def _strip_blockquote_prefixes(line: str) -> tuple[str, int]:
    depth = 0
    while True:
        match = re.match(r"^ {0,3}>[ \t]?", line)
        if not match:
            return line, depth
        line = line[match.end() :]
        depth += 1


def _strip_frontmatter(content: str) -> str:
    frontmatter = FRONTMATTER.match(content)
    if not frontmatter:
        return content
    prefix = content[: frontmatter.end()]
    masked_prefix = "".join(char if char in "\r\n" else " " for char in prefix)
    return masked_prefix + content[frontmatter.end() :]


def _list_item_content_start(
    match: re.Match[str], base_column: int = 0
) -> ListIndentation:
    spaces = match.group("spaces")
    marker_column = (
        base_column + len(match.group("indent")) + len(match.group("marker"))
    )
    padding_columns = _visual_column_after(spaces, marker_column) - marker_column
    padding = spaces if padding_columns <= 4 else spaces[:1]
    padding_end_column = _visual_column_after(padding, marker_column)
    return ListIndentation(
        character_offset=len(match.group("indent"))
        + len(match.group("marker"))
        + len(padding),
        visual_column=padding_end_column,
    )


def _visual_column_after(text: str, column: int = 0) -> int:
    for char in text:
        if char == "\t":
            column += 4 - column % 4
        else:
            column += 1
    return column


def _indent_offset_for_column(line: str, target_column: int) -> ListIndentation:
    offset = 0
    column = 0
    while offset < len(line) and line[offset] in " \t" and column < target_column:
        char = line[offset]
        column = _visual_column_after(char, column)
        offset += 1
    return ListIndentation(character_offset=offset, visual_column=column)


def _is_noninterrupting_list_marker(
    marker: re.Match[str] | None,
    line: str,
    paragraph_open: bool,
    has_list_context: bool,
) -> bool:
    if marker is None or not paragraph_open:
        return False
    if has_list_context:
        return False
    if not line[marker.end() :].strip():
        return True
    value = marker.group("marker")
    return value[0].isdigit() and int(value[:-1]) != 1


def _github_slug(heading: str) -> str:
    text = heading
    code_spans = {}
    protected: list[str] = []
    cursor = 0
    for index, (start, end, span) in enumerate(_inline_code_spans(text)):
        token = f"\ue000{index}\ue001"
        protected.append(text[cursor:start])
        protected.append(token)
        code_spans[token] = span
        cursor = end
    if code_spans:
        protected.append(text[cursor:])
        text = "".join(protected)
    text = re.sub(r"\[([^\]]+)\]\[[^\]]*\]", r"\1", text)
    text = _markdown_labels_for_slug(text)
    text = re.sub(r"`+(.+?)`+", r"\1", text)
    text = _remove_html_tags(text)
    text = html.unescape(text)
    text = re.sub(r"(?<![\w])__([^\n]+?)__(?![\w])", r"\1", text)
    text = re.sub(r"(?<![\w])_([^\n]+?)_(?![\w])", r"\1", text)
    text = re.sub(r"\\(.)", r"\1", text)
    for token, span in code_spans.items():
        text = text.replace(token, span)

    punctuation = set(string.punctuation) - {"-", "_"}
    cleaned = []
    for char in text.lower():
        if char in punctuation:
            continue
        if unicodedata.category(char).startswith("P") and char not in {"-", "_"}:
            continue
        cleaned.append(char)
    return re.sub(r"\s+", "-", "".join(cleaned).strip())


def _markdown_labels_for_slug(text: str) -> str:
    output: list[str] = []
    cursor = 0
    search_from = 0
    while match := LINK_START.search(text, search_from):
        if _has_odd_backslash_escape(text, match.start()) and text[match.start()] != "!":
            search_from = match.start() + 1
            continue
        parsed = _parse_link_destination(text, match.end())
        if parsed is None:
            search_from = match.end()
            continue
        _target, end = parsed
        token = match.group(0)
        label_start = 2 if token.startswith("!") else 1
        output.append(text[cursor : match.start()])
        output.append(token[label_start:-2])
        cursor = end
        search_from = end
    output.append(text[cursor:])
    return "".join(output)


def _resolve_helper(
    raw_path: str,
    source: Path,
    root: Path,
    package_root: Path,
    package_roots: tuple[Path, ...],
) -> tuple[Path, bool]:
    decoded = unquote(raw_path)
    relative = Path(decoded)
    candidates = [(source.parent / relative).resolve()]
    if not relative.is_absolute() and not decoded.startswith(("./", "../")):
        candidates.append((package_root / relative).resolve())
    for candidate in candidates:
        if candidate.is_file():
            return candidate, not any(
                _is_within(candidate, allowed) for allowed in package_roots
            )

    repository_candidate = (root / relative).resolve()
    if repository_candidate.is_file() and not any(
        _is_within(repository_candidate, allowed) for allowed in package_roots
    ):
        return repository_candidate, True
    return candidates[0], not any(
        _is_within(candidates[0], allowed) for allowed in package_roots
    )


def _owning_package(source: Path, package_roots: tuple[Path, ...]) -> Path:
    for package_root in package_roots:
        if _is_within(source, package_root):
            return package_root
    return source.parent


def _is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
    except ValueError:
        return False
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[4],
        help="repository root containing .agents/skills (defaults to this skill's repository)",
    )
    args = parser.parse_args()
    audit = audit_bundle(args.root)
    if audit.errors:
        print(
            f"STRUCTURAL FAIL: {len(audit.errors)} issue(s), "
            f"{audit.link_count} local Markdown link(s) checked"
        )
        for error in audit.errors:
            print(f" - {error}")
        return 1
    print(
        f"STRUCTURAL PASS: {len(EXPECTED)} CEOX skill manifests; "
        f"{audit.link_count} local Markdown link(s) checked; "
        f"{audit.reachable_reference_count}/{audit.reference_count} reference file(s) "
        f"reachable; {audit.helper_dependency_count} local JSON/Python dependency target(s) checked"
    )
    print("Semantic/runtime behavior was not evaluated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
