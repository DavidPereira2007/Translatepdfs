"""Serviços da aplicação TranslatePDFs."""

import os
from pathlib import Path


BACKEND_DIR = Path(__file__).resolve().parents[1]
RUNTIME_DIR = BACKEND_DIR / ".runtime"
os.environ.setdefault("XDG_DATA_HOME", str(RUNTIME_DIR / "data"))
os.environ.setdefault("XDG_CACHE_HOME", str(RUNTIME_DIR / "cache"))
os.environ.setdefault("XDG_CONFIG_HOME", str(RUNTIME_DIR / "config"))
os.environ.setdefault("ARGOS_CHUNK_TYPE", "MINISBD")
