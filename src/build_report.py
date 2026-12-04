"""Build the editable policy report from its Markdown source."""

import argparse
from pathlib import Path
import re

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
TOKEN = re.compile(r"(\*\*.+?\*\*|\*[^*]+\*|`[^`]+`|\[[^\]]+\]\([^)]+\)|https?://[^\s]+)")


def hyperlink(paragraph, text, url):
    relation = paragraph.part.relate_to(
        url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True,
    )
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), relation)
    run = OxmlElement("w:r")
    properties = OxmlElement("w:rPr")
    style = OxmlElement("w:rStyle")
    style.set(qn("w:val"), "Hyperlink")
    properties.append(style)
    run.append(properties)
    value = OxmlElement("w:t")
    value.text = text
    run.append(value)
    link.append(run)
    paragraph._p.append(link)


def inline(paragraph, text):
    for token in TOKEN.split(text):
        if not token:
            continue
        if token.startswith("**"):
            paragraph.add_run(token[2:-2]).bold = True
        elif token.startswith("*"):
            paragraph.add_run(token[1:-1]).italic = True
        elif token.startswith("`"):
            paragraph.add_run(token[1:-1])
        elif token.startswith("["):
            match = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", token)
            hyperlink(paragraph, match[1], match[2])
        elif token.startswith("http"):
            hyperlink(paragraph, token, token)
        else:
            paragraph.add_run(token)


def widths(headers):
    if headers[0] == "Study":
        return [.14, .15, .15, .16, .40]
    if headers[0] == "State and outcome":
        return [.40, .20, .20, .20]
    if headers[0] == "Study and state" and "Unemployment" in headers[1]:
        return [.27, .17, .21, .17, .18]
    if headers[0] == "Study and state":
        return [.22, .26, .26, .26]
    if headers[0] == "Study and comparison":
        return [.38, .31, .31]
    if headers[0] == "Comparison state":
        return [.32, .68]
    if headers[0] == "Source situation":
        return [.30, .30, .40]
    if headers[0].startswith("Mortality comparison"):
        return [.64, .18, .18]
    return [.52, .12, .12, .12, .12]


def make_table(document, rows):
    table = document.add_table(rows=1, cols=len(rows[0]))
    table.autofit = False
    fractions = widths(rows[0])
    for column, fraction in zip(table.columns, fractions):
        column.width = Inches(6.5 * fraction)
    properties = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for side in ["top", "left", "bottom", "right", "insideH", "insideV"]:
        border = OxmlElement("w:" + side)
        for key, val in [("val", "single"), ("sz", "4"), ("color", "D9D9D9")]:
            border.set(qn("w:" + key), val)
        borders.append(border)
    properties.append(borders)
    margins = OxmlElement("w:tblCellMar")
    for side in ["top", "left", "bottom", "right"]:
        element = OxmlElement("w:" + side)
        element.set(qn("w:w"), "80")
        element.set(qn("w:type"), "dxa")
        margins.append(element)
    properties.append(margins)
    for i, values in enumerate(rows):
        row = table.rows[0] if i == 0 else table.add_row()
        no_split = OxmlElement("w:cantSplit")
        row._tr.get_or_add_trPr().append(no_split)
        if i == 0:
            row._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
        for j, (cell, value, fraction) in enumerate(zip(row.cells, values, fractions)):
            cell.width = Inches(6.5 * fraction)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            paragraph = cell.paragraphs[0]
            paragraph.style = "Report table"
            paragraph.paragraph_format.keep_with_next = True
            paragraph.alignment = (WD_ALIGN_PARAGRAPH.RIGHT if i > 0 and j > 0 and
                                   re.match(r"^[+-]?\d", value) else WD_ALIGN_PARAGRAPH.LEFT)
            inline(paragraph, value)
            if i == 0:
                shade = OxmlElement("w:shd")
                shade.set(qn("w:fill"), "E9ECEF")
                cell._tc.get_or_add_tcPr().append(shade)
                for run in paragraph.runs:
                    run.bold = True
    return table


def configure(document):
    section = document.sections[0]
    section.page_width, section.page_height = Inches(8.5), Inches(11)
    section.top_margin = section.bottom_margin = Inches(1)
    section.left_margin = section.right_margin = Inches(1)
    for name in ["Normal", "Title", "Subtitle", "Heading 1", "Heading 2", "Caption", "Footer"]:
        style = document.styles[name]
        style.font.name = "Times New Roman"
        style.font.color.rgb = RGBColor(0, 0, 0)
        fonts = style.element.get_or_add_rPr().get_or_add_rFonts()
        for attr in ["asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"]:
            fonts.attrib.pop(qn("w:" + attr), None)
        fonts.set(qn("w:ascii"), "Times New Roman")
        fonts.set(qn("w:hAnsi"), "Times New Roman")
    normal = document.styles["Normal"]
    normal.font.size = Pt(12)
    normal.paragraph_format.line_spacing = 1.1
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.widow_control = True
    for name, size in [("Title", 18), ("Heading 1", 15), ("Heading 2", 12)]:
        style = document.styles[name]
        style.font.size = Pt(size)
        style.font.bold = True
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.space_before = Pt(12 if name != "Title" else 0)
        style.paragraph_format.space_after = Pt(6)
    for border in document.styles["Title"].element.xpath("./w:pPr/w:pBdr/w:bottom"):
        border.set(qn("w:val"), "nil")
    for name, size in [("Report table", 10), ("Report reference", 11), ("Caption", 10.5)]:
        style = document.styles.add_style(name, 1) if name not in document.styles else document.styles[name]
        style.base_style = normal
        style.font.name = "Times New Roman"
        style.font.size = Pt(size)
        style.paragraph_format.line_spacing = 1.05
        style.paragraph_format.space_after = Pt(4)
    document.styles["Report reference"].paragraph_format.left_indent = Inches(.2)
    document.styles["Report reference"].paragraph_format.first_line_indent = Inches(-.2)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer._p.append(field)
    footer.style = document.styles["Footer"]
    document.core_properties.title = "Prescribing restrictions and overdose harm in Florida and Washington"
    document.core_properties.author = "Ciera Simon, Yiran Chen, Haoye Xu, Yihan Chen"


def build(source, output):
    document = Document()
    configure(document)
    lines = source.read_text().splitlines()
    i, references = 0, False
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith("# "):
            document.add_paragraph(line[2:], style="Title")
        elif line.startswith("## "):
            heading = line[3:]
            references = heading == "References"
            paragraph = document.add_paragraph(heading, style="Heading 1")
            if heading == "References" or heading.startswith("Appendix"):
                paragraph.paragraph_format.page_break_before = True
        elif line.startswith("### "):
            document.add_paragraph(line[4:], style="Heading 2")
        elif line.startswith("!["):
            match = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", line)
            image = (source.parent / match[2]).resolve()
            paragraph = document.add_paragraph()
            paragraph.paragraph_format.keep_with_next = True
            paragraph.paragraph_format.space_after = Pt(3)
            drawing = paragraph.add_run().add_picture(str(image), width=Inches(6.5))
            drawing._inline.docPr.set("descr", match[1])
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                values = [v.strip() for v in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", v) for v in values):
                    rows.append(values)
                i += 1
            make_table(document, rows)
            continue
        else:
            style = "Caption" if re.match(r"^(Table|Figure) [A-Z]?\d", line) else (
                "Report reference" if references else "Normal")
            paragraph = document.add_paragraph(style=style)
            inline(paragraph, line)
        i += 1
    output.parent.mkdir(parents=True, exist_ok=True)
    document.save(output)
    print(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / "docs/integrated_report/report.md")
    parser.add_argument("--output", type=Path, default=ROOT / "docs/integrated_report/IDS720_Opioid_Policy.docx")
    args = parser.parse_args()
    build(args.source, args.output)


if __name__ == "__main__":
    main()
