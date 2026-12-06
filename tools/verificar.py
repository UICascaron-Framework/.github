#!/usr/bin/env python3
"""Verificador del repo .github de UICascaron-Framework (perfil de la organización).

Controla, en cada .md del repo:
- que los enlaces e imágenes relativos (Markdown y <img>/<source> HTML) apunten a archivos que existen;
- que ningún enlace use una IP (regla 10 del PO: los hosts van por nombre).
Sale con 0 si pasa y con 1 si falla. Sin dependencias.
"""
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
MD_ENLACE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_SRC = re.compile(r"""<(?:img|source)\b[^>]*?\b(?:src|srcset)\s*=\s*["']([^"']+)["']""", re.I)
IP = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")


def destinos(texto):
    for m in MD_ENLACE.finditer(texto):
        yield m.group(1)
    for m in HTML_SRC.finditer(texto):
        yield m.group(1).split()[0]


def main():
    errores = []
    archivos = [p for p in RAIZ.rglob("*.md") if ".git" not in p.parts]
    for md in archivos:
        texto = md.read_text(encoding="utf-8")
        for destino in destinos(texto):
            if IP.search(destino):
                errores.append(f"{md.relative_to(RAIZ)}: enlace con IP: {destino}")
            if re.match(r"^[a-z]+:", destino) or destino.startswith("#"):
                continue
            ruta = (md.parent / destino.split("#")[0]).resolve()
            if not ruta.exists():
                errores.append(f"{md.relative_to(RAIZ)}: no existe {destino}")
    for e in errores:
        print(e)
    print(f"verificar: {len(archivos)} archivo(s), {len(errores)} error(es)")
    print("FALLA verificar" if errores else "PASA verificar")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
