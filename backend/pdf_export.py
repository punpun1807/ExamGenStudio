"""Printable exam and answer-key PDFs with Vietnamese text."""
import io
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether


def font_name():
    if "ExamFont" in pdfmetrics.getRegisteredFontNames():
        return "ExamFont"
    candidates = [Path("C:/Windows/Fonts/arial.ttf"), Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
                  Path("/Library/Fonts/Arial.ttf"), Path("/System/Library/Fonts/Supplemental/Arial.ttf")]
    for path in candidates:
        if path.is_file():
            pdfmetrics.registerFont(TTFont("ExamFont", str(path)))
            return "ExamFont"
    raise ValueError("Không tìm thấy phông Arial hoặc DejaVu Sans để xuất PDF tiếng Việt.")


def export_pdf(exam, key=False, code=None):
    font = font_name()
    versions = exam["result"]["versions"]
    if code:
        versions = [v for v in versions if v["code"] == code]
        if not versions:
            raise ValueError("Mã đề không tồn tại.")
    out = io.BytesIO()
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=42, rightMargin=42, topMargin=40, bottomMargin=40)
    normal = ParagraphStyle("body", fontName=font, fontSize=10, leading=15, spaceAfter=5)
    heading = ParagraphStyle("heading", parent=normal, fontSize=16, leading=22, alignment=TA_CENTER,
                             textColor=colors.HexColor("#123361"), spaceAfter=12)
    story = []
    for i, version in enumerate(versions):
        if i:
            story.append(PageBreak())
        title = ("ĐÁP ÁN" if key else "ĐỀ TRẮC NGHIỆM") + " · MÃ " + version["code"]
        story += [Paragraph(escape(title), heading), Paragraph(escape(exam["title"]), normal), Spacer(1, 8)]
        if not key:
            story += [Paragraph("Họ tên ____________________________  Mã SV __________________", normal), Spacer(1, 8)]
        for j, q in enumerate(version["questions"], 1):
            if key:
                story.append(Paragraph(f"Câu {j} · {chr(65 + q['correct'])}", normal))
            else:
                options = "<br/>".join(f"{chr(65+k)}. {escape(str(v))}" for k, v in enumerate(q["options"]))
                story.append(KeepTogether([Paragraph(f"Câu {j}. {escape(q['question'])}<br/>{options}", normal),
                                           Spacer(1, 5)]))
    doc.build(story)
    return out.getvalue()
