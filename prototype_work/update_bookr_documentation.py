from __future__ import annotations

from io import BytesIO
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.shared import Inches
from docx.text.paragraph import Paragraph
from PIL import Image
from pypdf import PdfReader, PdfWriter
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DOCX = ROOT / "Mohammad_wajdi_oweineh.docx"
SOURCE_PDF = ROOT / "Mohammad_wajdi_oweineh.pdf"
SCREENSHOT_DIR = ROOT / "prototype_work" / "prototype_output" / "screenshots"
DOC_OUT_DIR = ROOT / "prototype_work" / "prototype_output" / "docs"
OUTPUT_DOCX = DOC_OUT_DIR / "Bookr_with_prototypes.docx"
OUTPUT_PDF = DOC_OUT_DIR / "Bookr_with_prototypes.pdf"

WIRE_FRAME_PDF_PAGES = [8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 35, 37, 39, 41]


def insert_paragraph_after(paragraph: Paragraph, text: str = "") -> Paragraph:
    new_element = OxmlElement("w:p")
    paragraph._p.addnext(new_element)
    new_paragraph = Paragraph(new_element, paragraph._parent)
    if text:
        run = new_paragraph.add_run(text)
        run.bold = True
    return new_paragraph


def image_paragraphs(document: Document):
    return [paragraph for paragraph in document.paragraphs if paragraph._p.xpath(".//w:drawing")]


def update_docx(screenshots: list[Path]) -> None:
    document = Document(SOURCE_DOCX)
    wireframe_paragraphs = image_paragraphs(document)
    if len(wireframe_paragraphs) != len(screenshots):
        raise RuntimeError(f"Expected {len(screenshots)} wireframe paragraphs, found {len(wireframe_paragraphs)}")

    for paragraph, screenshot in zip(wireframe_paragraphs, screenshots):
        caption = insert_paragraph_after(paragraph, "Prototype Screenshot:")
        caption.alignment = WD_ALIGN_PARAGRAPH.LEFT
        picture_paragraph = insert_paragraph_after(caption)
        picture_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        picture_paragraph.add_run().add_picture(str(screenshot), width=Inches(6.45))

    DOC_OUT_DIR.mkdir(parents=True, exist_ok=True)
    document.save(OUTPUT_DOCX)


def screenshot_pdf_page(page_width: float, page_height: float, screenshot_path: Path):
    image = Image.open(screenshot_path)
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=(page_width, page_height))
    margin_x = 42
    top = 46
    bottom = 34
    pdf.setFont("Helvetica", 10)
    pdf.drawString(margin_x, page_height - 24, "Bookr")
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(margin_x, page_height - top, "Prototype Screenshot:")
    available_w = page_width - margin_x * 2
    available_h = page_height - top - 24 - bottom
    scale = min(available_w / image.width, available_h / image.height)
    draw_w = image.width * scale
    draw_h = image.height * scale
    x = (page_width - draw_w) / 2
    y = bottom + (available_h - draw_h) / 2
    pdf.drawImage(ImageReader(image), x, y, width=draw_w, height=draw_h, preserveAspectRatio=True, mask="auto")
    pdf.showPage()
    pdf.save()
    buffer.seek(0)
    return PdfReader(buffer).pages[0]


def update_pdf(screenshots: list[Path]) -> None:
    reader = PdfReader(str(SOURCE_PDF))
    writer = PdfWriter()
    screenshot_by_page = dict(zip(WIRE_FRAME_PDF_PAGES, screenshots))
    for page_number, page in enumerate(reader.pages, start=1):
        writer.add_page(page)
        screenshot = screenshot_by_page.get(page_number)
        if screenshot:
            writer.add_page(screenshot_pdf_page(float(page.mediabox.width), float(page.mediabox.height), screenshot))
    with OUTPUT_PDF.open("wb") as out:
        writer.write(out)


def main():
    screenshots = sorted(SCREENSHOT_DIR.glob("*.png"))
    if len(screenshots) != 29:
        raise RuntimeError(f"Expected 29 screenshots, found {len(screenshots)}")
    update_docx(screenshots)
    update_pdf(screenshots)
    print(f"Wrote {OUTPUT_DOCX}")
    print(f"Wrote {OUTPUT_PDF}")


if __name__ == "__main__":
    main()
