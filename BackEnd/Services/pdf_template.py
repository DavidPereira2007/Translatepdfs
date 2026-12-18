"""Cria um PDF pequeno para demonstrar a substituição de texto."""

from pathlib import Path

from PIL import Image, ImageDraw
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas


def create_template(output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    pdf = canvas.Canvas(str(output_path), pagesize=letter)
    pdf.setTitle("TranslatePDFs - English sample")
    illustration = Image.new("RGB", (96, 96), (31, 72, 122))
    ImageDraw.Draw(illustration).ellipse((22, 22, 74, 74), fill=(255, 255, 255))
    pdf.drawImage(ImageReader(illustration), 54, 690, width=48, height=48)
    pdf.setFillColorRGB(0, 0, 0)
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(120, 710, "Translation example")
    pdf.setFont("Helvetica", 12)
    pdf.drawString(54, 650, "This is a simple example of a PDF document.")
    pdf.drawString(54, 625, "The blue square is an illustration that should remain unchanged.")
    pdf.save()
