"""Build one Word file per folder_v2 article."""

from __future__ import annotations

import pathlib
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
WORD_DIR = ROOT / "word"
IMAGE_DIR = ROOT / "images"
PNG_CACHE = WORD_DIR / "_png"

ARTICLES = [
    ("how-i-use-grok-build.md", "Pillar"),
    ("install-grok-build.md", "C1"),
    ("grok-build-plan-mode.md", "C2"),
    ("grok-build-subagents.md", "C3"),
    ("grok-build-headless-ci.md", "C4"),
    ("build-landing-page-with-grok-build.md", "C5"),
    ("grok-build-for-business.md", "C6"),
]

SLUG_TO_DOCX = {name.replace(".md", ""): name.replace(".md", ".docx") for name, _ in ARTICLES}

INLINE_RE = re.compile(
    r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|<u>.*?</u>|\[[^\]]+\]\([^)]+\))"
)
IMAGE_RE = re.compile(r"^!\[([^\]]*)\]\(([^)]+)\)$")
HEADING_RE = re.compile(r"^(#{1,3})\s+(.*)$")
UL_RE = re.compile(r"^-\s+(.*)$")
OL_RE = re.compile(r"^(\d+)\.\s+(.*)$")
TABLE_ROW_RE = re.compile(r"^\|(.+)\|$")
INSERT_RE = re.compile(r"^`<Insert image here: .+>`$")
LINK_RE = re.compile(r"^\[([^\]]+)\]\(([^)]+)\)$")


def set_run_font(run, name="Calibri", size=11, bold=False, italic=False, underline=False, color=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.underline = underline
    if color is not None:
        run.font.color.rgb = color


def shade_cell(cell, hex_color: str) -> None:
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    shd.set(qn("w:val"), "clear")
    tcPr.append(shd)


def set_cell_border(cell) -> None:
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        element = OxmlElement(f"w:{edge}")
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), "4")
        element.set(qn("w:color"), "D6D3D1")
        tcBorders.append(element)
    tcPr.append(tcBorders)


def add_hyperlink(paragraph, text: str, url: str, size=11, bold=False, italic=False, underline=True):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rStyle = OxmlElement("w:rStyle")
    rStyle.set(qn("w:val"), "Hyperlink")
    rPr.append(rStyle)
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "1D4ED8")
    rPr.append(color)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single" if underline else "none")
    rPr.append(u)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(size * 2))
    rPr.append(sz)
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), "Calibri")
    rFonts.set(qn("w:hAnsi"), "Calibri")
    rPr.append(rFonts)
    if bold:
        b = OxmlElement("w:b")
        rPr.append(b)
    if italic:
        i = OxmlElement("w:i")
        rPr.append(i)
    new_run.append(rPr)
    text_elem = OxmlElement("w:t")
    text_elem.set(qn("xml:space"), "preserve")
    text_elem.text = text
    new_run.append(text_elem)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def resolve_href(href: str) -> str:
    if href.startswith("http://") or href.startswith("https://"):
        return href
    slug = href.strip().lstrip("./")
    if slug.endswith(".html"):
        slug = slug[:-5]
    if slug in SLUG_TO_DOCX:
        return SLUG_TO_DOCX[slug]
    return href


def add_inline(paragraph, text: str, size=11, base_bold=False, base_italic=False) -> None:
    parts = INLINE_RE.split(text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = paragraph.add_run(part[2:-2])
            set_run_font(run, size=size, bold=True, italic=base_italic)
        elif part.startswith("*") and part.endswith("*") and not part.startswith("**"):
            run = paragraph.add_run(part[1:-1])
            set_run_font(run, size=size, bold=base_bold, italic=True)
        elif part.startswith("`") and part.endswith("`"):
            run = paragraph.add_run(part[1:-1])
            set_run_font(run, name="Consolas", size=size - 1, bold=base_bold, italic=base_italic)
            run.font.color.rgb = RGBColor(0x1C, 0x19, 0x17)
        elif part.startswith("<u>") and part.endswith("</u>"):
            inner = part[3:-4]
            add_inline_underlined(paragraph, inner, size=size, base_bold=base_bold, base_italic=base_italic)
        else:
            link = LINK_RE.match(part)
            if link:
                add_hyperlink(
                    paragraph,
                    link.group(1),
                    resolve_href(link.group(2)),
                    size=size,
                    bold=base_bold,
                    italic=base_italic,
                )
            else:
                run = paragraph.add_run(part)
                set_run_font(run, size=size, bold=base_bold, italic=base_italic)


def add_inline_underlined(paragraph, text: str, size=11, base_bold=False, base_italic=False) -> None:
    parts = INLINE_RE.split(text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = paragraph.add_run(part[2:-2])
            set_run_font(run, size=size, bold=True, italic=base_italic, underline=True)
        elif part.startswith("*") and part.endswith("*"):
            run = paragraph.add_run(part[1:-1])
            set_run_font(run, size=size, bold=base_bold, italic=True, underline=True)
        else:
            run = paragraph.add_run(part)
            set_run_font(run, size=size, bold=base_bold, italic=base_italic, underline=True)


def png_for(webp_name: str) -> pathlib.Path:
    PNG_CACHE.mkdir(parents=True, exist_ok=True)
    src = IMAGE_DIR / pathlib.Path(webp_name).name
    dest = PNG_CACHE / (src.stem + ".png")
    if not dest.exists() or dest.stat().st_mtime < src.stat().st_mtime:
        with Image.open(src) as im:
            im.convert("RGB").save(dest, "PNG")
    return dest


def add_table(doc: Document, rows: list[list[str]], header=True) -> None:
    table = doc.add_table(rows=len(rows), cols=len(rows[0]))
    table.autofit = True
    for r_idx, row in enumerate(rows):
        for c_idx, value in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.text = ""
            p = cell.paragraphs[0]
            add_inline(p, value.strip(), size=10, base_bold=(header and r_idx == 0))
            set_cell_border(cell)
            if header and r_idx == 0:
                shade_cell(cell, "E7E5E4")
            elif c_idx == 0:
                shade_cell(cell, "F5F5F4")
    doc.add_paragraph()


def parse_table(lines: list[str], start: int) -> tuple[list[list[str]], int]:
    rows = []
    i = start
    while i < len(lines) and TABLE_ROW_RE.match(lines[i].strip()):
        raw = lines[i].strip()
        cells = [c.strip() for c in raw.strip("|").split("|")]
        if not all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in cells):
            rows.append(cells)
        i += 1
    return rows, i


def configure_doc(doc: Document) -> None:
    section = doc.sections[0]
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)
    style.font.color.rgb = RGBColor(0x1C, 0x19, 0x17)
    pf = style.paragraph_format
    pf.space_after = Pt(8)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = 1.15


def add_heading_styled(doc: Document, text: str, level: int) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16 if level > 1 else 0)
    p.paragraph_format.space_after = Pt(8)
    sizes = {1: 22, 2: 16, 3: 13}
    add_inline(p, text, size=sizes.get(level, 13), base_bold=True)
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT


def add_note(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(10)
    run = p.add_run(text)
    set_run_font(run, size=10, italic=True, color=RGBColor(0x57, 0x53, 0x4E))


def render_markdown(doc: Document, markdown_text: str) -> None:
    lines = markdown_text.replace("\r\n", "\n").split("\n")
    i = 0
    in_code = False
    code_lines: list[str] = []
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            if in_code:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.4)
                run = p.add_run("\n".join(code_lines))
                set_run_font(run, name="Consolas", size=9)
                in_code = False
                code_lines = []
            else:
                in_code = True
            i += 1
            continue
        if in_code:
            code_lines.append(line)
            i += 1
            continue

        if not stripped or stripped == "---" or stripped.startswith("<!--"):
            i += 1
            continue
        if INSERT_RE.match(stripped):
            i += 1
            continue

        heading = HEADING_RE.match(stripped)
        if heading:
            add_heading_styled(doc, heading.group(2), len(heading.group(1)))
            i += 1
            continue

        if TABLE_ROW_RE.match(stripped):
            rows, i = parse_table(lines, i)
            if rows:
                add_table(doc, rows)
            continue

        image = IMAGE_RE.match(stripped)
        if image:
            alt, src = image.group(1), image.group(2)
            png = png_for(src)
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run()
            run.add_picture(str(png), width=Inches(6.3))
            cap = doc.add_paragraph()
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_inline(cap, alt, size=9, base_italic=True)
            i += 1
            continue

        ul = UL_RE.match(stripped)
        if ul:
            p = doc.add_paragraph(style="List Bullet")
            add_inline(p, ul.group(1))
            i += 1
            continue

        ol = OL_RE.match(stripped)
        if ol:
            p = doc.add_paragraph(style="List Number")
            add_inline(p, ol.group(2))
            i += 1
            continue

        p = doc.add_paragraph()
        add_inline(p, stripped)
        i += 1


def split_article(text: str) -> tuple[str, str, str]:
    copy_match = re.search(r"<!-- COPY START -->(.*)<!-- COPY END -->", text, re.S)
    copy = copy_match.group(1).strip() if copy_match else text
    before = text.split("<!-- COPY START -->")[0].strip()
    after = text.split("<!-- COPY END -->")[-1].strip() if "<!-- COPY END -->" in text else ""
    return before, copy, after


def build_one(md_name: str, label: str) -> pathlib.Path:
    source = (ROOT / md_name).read_text(encoding="utf-8")
    before, copy, after = split_article(source)
    doc = Document()
    configure_doc(doc)

    kicker = doc.add_paragraph()
    run = kicker.add_run(f"{label}  ·  Word review copy  ·  folder_v2")
    set_run_font(run, size=10, italic=True, color=RGBColor(0x57, 0x53, 0x4E))
    add_note(
        doc,
        "Figures are labeled illustrations, not live product screenshots. "
        "Author name and CTA contact remain [NEEDS INPUT].",
    )

    render_markdown(doc, before)
    doc.add_page_break()
    add_heading_styled(doc, "Article copy", 2)
    render_markdown(doc, copy)

    if after:
        doc.add_page_break()
        add_heading_styled(doc, "Appendix: schema, fact-check, QC", 2)
        render_markdown(doc, after)

    out = WORD_DIR / md_name.replace(".md", ".docx")
    doc.save(out)
    return out


def main() -> None:
    WORD_DIR.mkdir(exist_ok=True)
    written = []
    for md_name, label in ARTICLES:
        written.append(build_one(md_name, label))
    print("Wrote:")
    for path in written:
        print(f"  {path} ({path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
