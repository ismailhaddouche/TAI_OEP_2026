#!/usr/bin/env python3
"""Entrada anterior para los tres volúmenes de Markdown."""
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from scripts.pdf.todos import main

    raise SystemExit(main(["volumenes", *sys.argv[1:]]))
