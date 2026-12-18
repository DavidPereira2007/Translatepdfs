# TranslatePDFs — build 0.0.4

Backend inicial para traduzir texto em inglês para português brasileiro e substituir os blocos textuais em PDFs.

## Tecnologias

- **Python 3.13**: runtime recomendado nesta build; há wheels Windows disponíveis para as dependências nativas do Argos Translate.
- **Argos Translate**: tradução neural gratuita e local após a instalação do modelo inglês → português brasileiro (`en` → `pb`). A configuração inicial baixa o pacote do modelo; as traduções seguintes não enviam o conteúdo a um serviço remoto. O projeto Argos documenta a instalação da biblioteca e dos modelos separados em [seus exemplos oficiais](https://argos-translate.readthedocs.io/en/latest/source/examples.html).
- **PyMuPDF**: extração de texto em blocos, redação do texto original e inserção da tradução. A redação é descrita na [documentação do PyMuPDF](https://pymupdf.readthedocs.io/en/latest/classes/page/redaction.html).
- **ReportLab e Pillow**: criação do PDF de demonstração com uma imagem raster incorporada.

## Preparação no Windows

Este workspace já inclui um runtime Python 3.13 local em `.tools/python313` e as dependências no ambiente `.venv`. Para recriar o ambiente neste checkout:

```powershell
.\.tools\python313\python.exe -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r BackEnd/requirements.txt
.\.venv\Scripts\python.exe BackEnd/setup_model.py
```

A pasta `.tools` não é versionada; em outro computador, instale Python 3.13 e use `py -3.13 -m venv .venv` no primeiro comando. A instalação das dependências e dos modelos requer internet. Depois de `setup_model.py` concluir, tradução e segmentação funcionam localmente. O ambiente Python ocupa cerca de 1,1 GB; os modelos de idioma também usam espaço adicional.

## Executar a demonstração

```powershell
.\.venv\Scripts\python.exe BackEnd/main.py
```

O programa imprime um exemplo de tradução no terminal, cria `BackEnd/pdfTemplate/exemplo_ingles.pdf`, traduz os blocos de texto e grava `BackEnd/pdfTemplate/exemplo_traduzido.pdf`.

## Processar outro PDF

```python
from BackEnd.Services.pdf_service import translate_pdf

count = translate_pdf("entrada.pdf", "saida_traduzida.pdf")
print(f"Blocos traduzidos: {count}")
```

## Limites conhecidos

O Argos é gratuito e local, mas a qualidade pode ser inferior a serviços comerciais e depende do modelo instalado. O serviço processa blocos textuais extraídos do PDF em trechos de até aproximadamente mil caracteres. PDFs digitalizados precisam de OCR, que ainda não está incluído. A tradução tende a ocupar mais espaço que o original; para preservar as coordenadas, o texto é ajustado à caixa original, podendo ficar pequeno ou falhar se não couber. A redação de áreas de texto também pode afetar elementos gráficos que se sobreponham a essas áreas. A saída deve ser conferida visualmente, especialmente em livros e PDFs com layout complexo.
