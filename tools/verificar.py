#!/usr/bin/env python3
"""Verificador del repo .github de UICascaron-Framework (perfil de la organización).

Controla, en cada .md del repo:
- que los enlaces e imágenes relativos (Markdown y <img>/<source> HTML) apunten a archivos que existen;
- que las URLs absolutas a este mismo repo (raw.githubusercontent.com/UICascaron-Framework/.github/main/…),
  que usa la portada porque se muestra en la página de la organización, apunten a archivos que existen;
- que ningún enlace use una IP (los hosts van por nombre).
Y en cada .svg: que sea XML válido, sin scripts, manejadores de eventos, foreignObject ni recursos externos.
Sale con 0 si pasa y con 1 si falla. Sin dependencias.
"""
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

RAIZ = pathlib.Path(__file__).resolve().parent.parent
MD_ENLACE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_SRC = re.compile(r"""<(?:img|source)\b[^>]*?\b(?:src|srcset)\s*=\s*["']([^"']+)["']""", re.I)
IP = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
PROPIO = "https://raw.githubusercontent.com/UICascaron-Framework/.github/main/"
SVG_PROHIBIDO = re.compile(r"<script|<foreignObject|\son[a-z]+\s*=|(?:xlink:)?href\s*=\s*[\"'](?!#)", re.I)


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
            if destino.startswith(PROPIO):
                if not (RAIZ / destino[len(PROPIO):].split("#")[0]).exists():
                    errores.append(f"{md.relative_to(RAIZ)}: no existe en el repo {destino}")
                continue
            if re.match(r"^[a-z]+:", destino) or destino.startswith("#"):
                continue
            ruta = (md.parent / destino.split("#")[0]).resolve()
            if not ruta.exists():
                errores.append(f"{md.relative_to(RAIZ)}: no existe {destino}")
    svgs = [p for p in RAIZ.rglob("*.svg") if ".git" not in p.parts]
    for svg in svgs:
        texto = svg.read_text(encoding="utf-8")
        try:
            ET.fromstring(texto)
        except ET.ParseError as e:
            errores.append(f"{svg.relative_to(RAIZ)}: XML inválido: {e}")
        if SVG_PROHIBIDO.search(texto):
            errores.append(f"{svg.relative_to(RAIZ)}: script, evento, foreignObject o recurso externo")
        if IP.search(texto):
            errores.append(f"{svg.relative_to(RAIZ)}: contiene una IP")
    for e in errores:
        print(e)
    print(f"verificar: {len(archivos)} archivo(s) .md y {len(svgs)} .svg, {len(errores)} error(es)")
    print("FALLA verificar" if errores else "PASA verificar")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
