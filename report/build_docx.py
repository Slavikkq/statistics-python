"""Build the report/report.docx document with the requested page formatting."""

from pathlib import Path
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt
from docx.oxml.ns import qn


report_dir = Path(__file__).resolve().parent
source = report_dir / "report.md"

document = Document()
section = document.sections[0]
section.page_height = Cm(29.7)
section.page_width = Cm(21)
section.top_margin = Cm(2)
section.bottom_margin = Cm(3)
section.left_margin = Cm(2)
section.right_margin = Cm(1)

normal = document.styles["Normal"]
normal.font.name = "Times New Roman"
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
normal.font.size = Pt(14)
normal.paragraph_format.line_spacing = 1.5
normal.paragraph_format.first_line_indent = Cm(1)

code_style = document.styles["No Spacing"]
code_style.font.name = "Consolas"
code_style._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
code_style.font.size = Pt(10)

in_code = False
for raw_line in source.read_text(encoding="utf-8").splitlines():
    if raw_line.startswith("```"):
        in_code = not in_code
        continue
    if not raw_line:
        document.add_paragraph()
        continue
    if raw_line.startswith("# "):
        paragraph = document.add_heading(re.sub(r"^# ", "", raw_line), level=1)
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif raw_line.startswith("## "):
        document.add_heading(re.sub(r"^## ", "", raw_line), level=2)
    elif raw_line.startswith("### "):
        document.add_heading(re.sub(r"^### ", "", raw_line), level=3)
    elif raw_line.startswith("- "):
        paragraph = document.add_paragraph(re.sub(r"^-\s*", "", raw_line),
                                           style="List Bullet")
        paragraph.paragraph_format.first_line_indent = Cm(0)
    else:
        paragraph = document.add_paragraph(raw_line if not in_code else raw_line,
                                           style="No Spacing" if in_code else "Normal")
        if not in_code:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

document.save(report_dir / "report.docx")
print(report_dir / "report.docx")
