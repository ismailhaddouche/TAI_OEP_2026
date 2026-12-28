"""Lanzador: llama a un generador independiente por cada PDF solicitado."""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

from .programa import ROOT, MODALIDADES_SUPUESTOS, nombre_pdf_supuestos
PDFS = {
    "apuntes": "Apuntes-TAI-2026.pdf",
    "flashcards": "Flashcards-TAI-2026.pdf",
    "tests": "Tests-TAI-2026.pdf",
    **{f"supuestos-{m}": nombre_pdf_supuestos(m) for m in MODALIDADES_SUPUESTOS},
    "resumenes": "Resumenes-TAI-2026.pdf",
}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("grupo", nargs="?", choices=("todos", *PDFS, "supuestos", "volumenes"),
                        default="todos", help="Qué generar (por defecto, los seis PDF).")
    parser.add_argument("--directorio-salida", "--salida", type=Path,
                        default=ROOT / "dist", help="Carpeta de destino.")
    parser.add_argument("--sin-nota-portada", action="store_true",
                        help="Omitir el subtítulo de la portada.")
    parser.add_argument("--autor", help="Firma para Apuntes, Tests y Supuestos.")
    parser.add_argument("--chromium", help="Ejecutable de Chromium para Apuntes, Tests y Supuestos.")
    parser.add_argument("--directorio-fuentes", type=Path,
                        help="Directorio de fuentes para los resúmenes y flashcards.")
    parser.add_argument("--sin-cuadricula", action="store_true",
                        help="No dibujar la cuadricula.")
    parser.add_argument("--sin-resaltado", action="store_true",
                        help="Omitir el fondo fluorescente del PDF de Apuntes.")
    args = parser.parse_args(argv)
    salida = args.directorio_salida.resolve()
    if salida.suffix.lower() == ".pdf":
        parser.error("--directorio-salida requiere un directorio")
    grupos = {
        "todos": tuple(PDFS),
        "supuestos": tuple(f"supuestos-{m}" for m in MODALIDADES_SUPUESTOS),
        "volumenes": ("apuntes", "tests", *(f"supuestos-{m}" for m in MODALIDADES_SUPUESTOS)),  # Compatibilidad.
    }.get(args.grupo, (args.grupo,))
    salida.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=salida) as temporal:
        pendientes = Path(temporal)
        for grupo in grupos:
            print(f"Generando {PDFS[grupo]}...", flush=True)
            modulo, _, modalidad = grupo.partition("-")
            comando = [sys.executable, "-m", f"scripts.pdf.{modulo}",
                       "--directorio-salida", str(pendientes)]
            if modalidad:
                comando.extend(("--modalidad", modalidad))
            if args.sin_nota_portada:
                comando.append("--sin-nota-portada")
            if args.sin_cuadricula:
                comando.append("--sin-cuadricula")
            if grupo == "apuntes" and args.sin_resaltado:
                comando.append("--sin-resaltado")
            if grupo in ("resumenes", "flashcards"):
                if args.directorio_fuentes:
                    comando.extend(("--directorio-fuentes", str(args.directorio_fuentes.resolve())))
            else:
                if args.chromium:
                    comando.extend(("--chromium", str(Path(args.chromium).resolve())))
                if args.autor is not None:
                    comando.extend(("--autor", args.autor))
            resultado = subprocess.run(comando, cwd=ROOT, check=False)
            if resultado.returncode:
                return resultado.returncode
            archivo = pendientes / PDFS[grupo]
            if not archivo.is_file() or archivo.stat().st_size == 0:
                raise RuntimeError(f"No se generó {PDFS[grupo]} o está vacío.")
        # No reemplazar descargas anteriores hasta que terminen los generadores solicitados.
        for grupo in grupos:
            (pendientes / PDFS[grupo]).replace(salida / PDFS[grupo])
    return 0


if __name__ == "__main__":
    sys.exit(main())
