# -*- coding: utf-8 -*-
"""Convert a simple Markdown note (the c-note format) to a Word document.

Usage:
    python make_note_docx.py <input.md> <output.docx>

Supports: H1/H2/H3, blockquotes, fenced code, pipe tables, bullet and
numbered lists, paragraphs, inline code, bold and markdown links.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

HEADER_COLOR = RGBColor(0x1F, 0x3A, 0x5F)
SOURCE_COLOR = RGBColor(0x59, 0x59, 0x59)
INLINE_RE = re.compile(r"(`[^`]+`|\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\))")


def set_rfonts(rpr, name: str) -> None:
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), name)
    rfonts.set(qn("w:hAnsi"), name)
    rfonts.set(qn("w:eastAsia"), name)


def set_run_font(run, name: str, size: float, bold: bool = False, color=None) -> None:
    run.font.name = name
    set_rfonts(run._element.get_or_add_rPr(), name)
    run.font.size = Pt(size)
    run.bold = bold
    if color is not None:
        run.font.color.rgb = color


def add_run(paragraph, text: str, name: str, size: float, bold: bool = False, color=None):
    run = paragraph.add_run(text)
    set_run_font(run, name, size, bold, color)
    return run


def add_inline(paragraph, text: str, name: str = "宋体", size: float = 11, bold: bool = False, color=None) -> None:
    """Render inline markdown (code, bold, links); links keep only their label."""
    pos = 0
    for match in INLINE_RE.finditer(text):
        if match.start() > pos:
            add_run(paragraph, text[pos:match.start()], name, size, bold, color)
        token = match.group(0)
        if token.startswith("`"):
            add_run(paragraph, token[1:-1], "Consolas", max(size - 0.5, 8), bold, color)
        elif token.startswith("**"):
            add_run(paragraph, token[2:-2], name, size, True, color)
        else:
            label = token[1:token.index("]")]
            add_run(paragraph, label, name, size, bold, color)
        pos = match.end()
    if pos < len(text):
        add_run(paragraph, text[pos:], name, size, bold, color)


def add_heading(doc, level: int, text: str) -> None:
    paragraph = doc.add_heading(level=level)
    if level == 0:
        add_inline(paragraph, text, "微软雅黑", 22, True, HEADER_COLOR)
    elif level == 1:
        add_inline(paragraph, text, "微软雅黑", 16, True, HEADER_COLOR)
    else:
        add_inline(paragraph, text, "微软雅黑", 13, True, HEADER_COLOR)


def add_code_block(doc, lines: list[str]) -> None:
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.left_indent = Pt(12)
    paragraph.paragraph_format.space_before = Pt(6)
    paragraph.paragraph_format.space_after = Pt(6)
    for index, line in enumerate(lines):
        run = add_run(paragraph, line, "Consolas", 10.5)
        if index != len(lines) - 1:
            run.add_break()


def split_row(line: str) -> list[str]:
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|"):
        text = text[:-1]
    return [cell.strip() for cell in text.split("|")]


def is_table_separator(line: str) -> bool:
    return bool(re.match(r"^\s*\|?\s*:?-{3,}", line))


def is_table_start(lines: list[str], index: int) -> bool:
    return (
        lines[index].lstrip().startswith("|")
        and index + 1 < len(lines)
        and is_table_separator(lines[index + 1])
    )


def is_special_start(lines: list[str], index: int) -> bool:
    line = lines[index]
    return (
        not line.strip()
        or line.startswith("```")
        or line.lstrip().startswith("#")
        or line.lstrip().startswith(">")
        or re.match(r"^\s*[-*+]\s+", line) is not None
        or re.match(r"^\s*\d+\.\s+", line) is not None
        or is_table_start(lines, index)
    )


def add_table(doc, header: list[str], rows: list[list[str]]) -> None:
    table = doc.add_table(rows=1, cols=len(header))
    table.style = "Table Grid"
    for cell, text in zip(table.rows[0].cells, header):
        paragraph = cell.paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_inline(paragraph, text, "微软雅黑", 11, True)
    for row in rows:
        cells = table.add_row().cells
        for cell, text in zip(cells, row):
            add_inline(cell.paragraphs[0], text, "宋体", 11)


def convert(markdown_path: Path, output_path: Path) -> None:
    lines = markdown_path.read_text(encoding="utf-8-sig").splitlines()
    doc = Document()

    normal = doc.styles["Normal"]
    normal.font.name = "宋体"
    normal.font.size = Pt(11)
    set_rfonts(normal.element.get_or_add_rPr(), "宋体")

    index = 0
    if lines and lines[0].strip() == "---":
        index = 1
        while index < len(lines) and lines[index].strip() != "---":
            index += 1
        index += 1

    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if not stripped or stripped == "---":
            index += 1
            continue

        if line.startswith("```"):
            index += 1
            code_lines: list[str] = []
            while index < len(lines) and not lines[index].startswith("```"):
                code_lines.append(lines[index])
                index += 1
            index += 1
            add_code_block(doc, code_lines)
            continue

        if line.lstrip().startswith("#"):
            match = re.match(r"^\s*(#{1,3})\s+(.*)$", line)
            if match:
                add_heading(doc, len(match.group(1)) - 1, match.group(2).strip())
                index += 1
                continue

        if line.lstrip().startswith(">"):
            paragraph = doc.add_paragraph()
            add_inline(paragraph, line.lstrip()[1:].strip(), "宋体", 10, False, SOURCE_COLOR)
            index += 1
            continue

        if is_table_start(lines, index):
            header = split_row(lines[index])
            index += 2
            rows: list[list[str]] = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                rows.append(split_row(lines[index]))
                index += 1
            add_table(doc, header, rows)
            continue

        bullet = re.match(r"^\s*[-*+]\s+(.*)$", line)
        if bullet:
            paragraph = doc.add_paragraph(style="List Bullet")
            add_inline(paragraph, bullet.group(1).strip())
            index += 1
            continue

        numbered = re.match(r"^\s*\d+\.\s+(.*)$", line)
        if numbered:
            paragraph = doc.add_paragraph(style="List Number")
            add_inline(paragraph, numbered.group(1).strip())
            index += 1
            continue

        paragraph_lines = [stripped]
        index += 1
        while index < len(lines) and not is_special_start(lines, index):
            paragraph_lines.append(lines[index].strip())
            index += 1
        paragraph = doc.add_paragraph()
        add_inline(paragraph, " ".join(paragraph_lines))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_path)


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python make_note_docx.py <input.md> <output.docx>", file=sys.stderr)
        return 2
    markdown_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])
    convert(markdown_path, output_path)
    print(f"saved: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
