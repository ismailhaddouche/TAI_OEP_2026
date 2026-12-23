"""Valores de enlace comunes para generar PDF y apps fuera de Actions."""
import os

# Repositorio original de referencia únicamente para ejecuciones locales.
# Un fork puede establecer GITHUB_REPOSITORY=USUARIO/REPOSITORIO y
# GITHUB_SHA=main (o un SHA/rama). No hace falta editar este archivo.
# Para cambiar el valor local permanente, sustituye REPOSITORIO_ORIGINAL
# por tu propietario/repositorio y, si usas otra rama, REFERENCIA_LOCAL.
# En Actions las tres variables GITHUB_* se proporcionan automáticamente.
REPOSITORIO_ORIGINAL = "ismailhaddouche/TAI_OEP_2026"
SERVIDOR_GITHUB = "https://github.com"
REFERENCIA_LOCAL = "main"


def origen_github():
    """Devolver URL del repositorio y referencia para los enlaces al temario."""
    servidor = os.getenv("GITHUB_SERVER_URL", SERVIDOR_GITHUB).rstrip("/")
    repositorio = os.getenv("GITHUB_REPOSITORY", REPOSITORIO_ORIGINAL)
    referencia = os.getenv("GITHUB_SHA", REFERENCIA_LOCAL)
    return f"{servidor}/{repositorio}", referencia
