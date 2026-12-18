"""Baixa e instala uma única vez o modelo de tradução inglês -> pt-BR."""

import os
from pathlib import Path
import sys

BACKEND_DIR = Path(__file__).resolve().parent
RUNTIME_DIR = BACKEND_DIR / ".runtime"
os.environ.setdefault("XDG_DATA_HOME", str(RUNTIME_DIR / "data"))
os.environ.setdefault("XDG_CACHE_HOME", str(RUNTIME_DIR / "cache"))
os.environ.setdefault("XDG_CONFIG_HOME", str(RUNTIME_DIR / "config"))
os.environ.setdefault("ARGOS_CHUNK_TYPE", "MINISBD")

import argostranslate.package
import argostranslate.translate


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    source = argostranslate.translate.get_language_from_code("en")
    target = argostranslate.translate.get_language_from_code("pb")
    translation = source.get_translation(target) if source and target else None

    if translation is None:
        argostranslate.package.update_package_index()
        package = next(
            (
                candidate
                for candidate in argostranslate.package.get_available_packages()
                if candidate.from_code == "en" and candidate.to_code == "pb"
            ),
            None,
        )
        if package is None:
            raise RuntimeError("Nao ha pacote Argos disponivel para en -> pb.")

        print("Baixando o modelo de traducao en -> pt-BR.")
        argostranslate.package.install_from_path(package.download())
        source = argostranslate.translate.get_language_from_code("en")
        target = argostranslate.translate.get_language_from_code("pb")
        translation = source.get_translation(target) if source and target else None

    if translation is None:
        raise RuntimeError("Nao foi possivel carregar o modelo en -> pb instalado.")

    # Também prepara o modelo MiniSBD usado pelo Argos para segmentar frases.
    sample = translation.translate("This is a local setup check.")
    print(f"Modelo en -> pt-BR pronto. Exemplo: {sample}")


if __name__ == "__main__":
    main()
