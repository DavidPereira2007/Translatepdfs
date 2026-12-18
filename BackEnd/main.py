"""Demonstra tradução de texto e substituição em PDF (build 0.0.4)."""

from pathlib import Path
import sys

from Services.pdf_service import translate_pdf
from Services.pdf_template import create_template
from Services.translator import translate_english_to_portuguese


BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_PATH = BASE_DIR / "pdfTemplate" / "exemplo_ingles.pdf"
OUTPUT_PATH = BASE_DIR / "pdfTemplate" / "exemplo_traduzido.pdf"
SOURCE_TEXT = "This is a simple example of a PDF document."


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    create_template(TEMPLATE_PATH)
    translated_text = translate_english_to_portuguese(SOURCE_TEXT)
    print(f"Original: {SOURCE_TEXT}")
    print(f"Tradução: {translated_text}")

    translated_blocks = translate_pdf(TEMPLATE_PATH, OUTPUT_PATH)
    print(f"Blocos traduzidos no PDF: {translated_blocks}")
    print(f"PDF traduzido salvo em: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
