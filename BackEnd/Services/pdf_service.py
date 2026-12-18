"""Traduz blocos de texto do PDF e substitui o texto nas mesmas regiões."""

from pathlib import Path

import pymupdf

from Services.translator import translate_english_to_portuguese


def _fit_text(page: pymupdf.Page, rect: pymupdf.Rect, text: str, original_size: float) -> None:
    font_size = max(4.0, min(original_size, rect.height * 0.85))
    while font_size >= 4.0:
        spare_height = page.insert_textbox(
            rect,
            text,
            fontname="helv",
            fontsize=font_size,
            color=(0, 0, 0),
            overlay=True,
        )
        if spare_height >= 0:
            return

        page.add_redact_annot(rect, fill=(1, 1, 1), cross_out=False)
        page.apply_redactions(
            images=pymupdf.PDF_REDACT_IMAGE_NONE,
            graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
        )
        font_size -= 0.5

    raise ValueError("Um bloco traduzido não coube na região original do PDF.")


def translate_pdf(input_path: str | Path, output_path: str | Path) -> int:
    """Traduz cada bloco textual em inglês; retorna o número de blocos traduzidos."""
    source_path = Path(input_path)
    destination_path = Path(output_path)
    if source_path.resolve() == destination_path.resolve():
        raise ValueError("O arquivo de saída deve ser diferente do arquivo de entrada.")

    document = pymupdf.open(source_path)
    translated_count = 0
    try:
        for page in document:
            blocks = [block for block in page.get_text("dict")["blocks"] if block.get("type") == 0]
            replacements = []
            for block in blocks:
                lines = block.get("lines", [])
                text = "\n".join(
                    "".join(span["text"] for span in line.get("spans", []))
                    for line in lines
                ).strip()
                if not text:
                    continue
                rect = pymupdf.Rect(block["bbox"])
                font_size = max(
                    (span["size"] for line in lines for span in line.get("spans", [])),
                    default=10.0,
                )
                replacements.append((rect, text, font_size))

            # Aplica as redações antes das inserções para não remover traduções vizinhas.
            for rect, _, _ in replacements:
                page.add_redact_annot(rect, fill=(1, 1, 1), cross_out=False)
            if replacements:
                page.apply_redactions(
                    images=pymupdf.PDF_REDACT_IMAGE_NONE,
                    graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                )

            for rect, text, font_size in replacements:
                translated_text = translate_english_to_portuguese(text)
                _fit_text(page, rect, translated_text, font_size)
                translated_count += 1

        if translated_count == 0:
            raise ValueError("Nenhum bloco de texto foi encontrado no PDF.")
        destination_path.parent.mkdir(parents=True, exist_ok=True)
        document.save(destination_path, garbage=4, deflate=True)
    finally:
        document.close()

    return translated_count
