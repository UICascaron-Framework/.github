#!/usr/bin/env python3
"""Genera el banner de la portada de la organización, en versión clara y oscura.

    python3 tools/banner.py            escribe profile/banner-claro.svg y profile/banner-oscuro.svg
    python3 tools/banner.py --revisar  sale con 1 si los SVG del repo no coinciden con lo que genera este archivo

Los colores salen de TEMAS: grises neutros (los tres canales iguales) y un color principal.
El principal es provisorio hasta que se elija la paleta de UICascaron; para cambiarlo, se edita TEMAS y se regenera.
Sin dependencias.
"""
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "profile"

TEMAS = {
    "claro": {
        "fondo": "#F5F5F5", "borde": "#E5E5E5", "superficie": "#FFFFFF", "texto": "#171717",
        "texto_2": "#525252", "tenue": "#D4D4D4", "principal": "#A8461F", "principal_tinte": "#F5E6DF",
    },
    "oscuro": {
        "fondo": "#171717", "borde": "#2E2E2E", "superficie": "#262626", "texto": "#F5F5F5",
        "texto_2": "#A3A3A3", "tenue": "#404040", "principal": "#F0A27A", "principal_tinte": "#3A2418",
    },
}

FUENTE = "'Segoe UI', system-ui, -apple-system, 'Noto Sans', 'Helvetica Neue', Arial, sans-serif"
TITULO = "UICascaron"
LEMA = "Framework .NET MAUI para apps que trabajan sin red"
CHIPS = [("Contenedor nativo", 214), ("Blazor WebAssembly firmado", 312), ("Actualización OTA", 206)]


def chips(c):
    x, partes = 360, []
    for texto, ancho in CHIPS:
        partes.append(
            f'<rect x="{x}" y="226" width="{ancho}" height="40" rx="20" fill="none" stroke="{c["principal"]}" stroke-width="2"/>'
            f'<text x="{x + ancho / 2:g}" y="253" text-anchor="middle" font-size="20" fill="{c["principal"]}">{texto}</text>'
        )
        x += ancho + 16
    return "\n    ".join(partes)


def svg(c):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 300" width="1280" height="300" role="img" aria-labelledby="t d">
  <title id="t">{TITULO}</title>
  <desc id="d">{LEMA}. Un teléfono con una pantalla, un paquete firmado que llega por actualización y el aviso de trabajo sin red.</desc>
  <rect x="1" y="1" width="1278" height="298" rx="16" fill="{c["fondo"]}" stroke="{c["borde"]}" stroke-width="2"/>
  <g stroke-linecap="round" stroke-linejoin="round">
    <!-- paquete firmado que llega por OTA -->
    <rect x="44" y="52" width="68" height="68" rx="14" fill="{c["principal_tinte"]}" stroke="{c["principal"]}" stroke-width="3"/>
    <circle cx="78" cy="86" r="17" fill="none" stroke="{c["principal"]}" stroke-width="3"/>
    <path d="M70 86 l6 6 l11 -12" fill="none" stroke="{c["principal"]}" stroke-width="3"/>
    <path d="M118 86 C 134 86, 134 118, 150 118" fill="none" stroke="{c["principal"]}" stroke-width="3" stroke-dasharray="6 6"/>
    <path d="M143 111 l8 7 l-8 7" fill="none" stroke="{c["principal"]}" stroke-width="3"/>
    <!-- sin red -->
    <circle cx="78" cy="236" r="4" fill="{c["texto_2"]}"/>
    <path d="M64 222 a 20 20 0 0 1 28 0" fill="none" stroke="{c["texto_2"]}" stroke-width="3"/>
    <path d="M54 211 a 34 34 0 0 1 48 0" fill="none" stroke="{c["texto_2"]}" stroke-width="3"/>
    <path d="M56 196 L 100 244" fill="none" stroke="{c["principal"]}" stroke-width="3"/>
    <!-- el contenedor nativo y su pantalla -->
    <rect x="160" y="36" width="140" height="228" rx="24" fill="{c["superficie"]}" stroke="{c["texto"]}" stroke-width="5"/>
    <path d="M214 54 h32" stroke="{c["tenue"]}" stroke-width="4"/>
    <rect x="178" y="70" width="104" height="24" rx="7" fill="{c["principal"]}"/>
    <rect x="178" y="106" width="104" height="10" rx="5" fill="{c["tenue"]}"/>
    <rect x="178" y="126" width="78" height="10" rx="5" fill="{c["tenue"]}"/>
    <rect x="178" y="146" width="92" height="10" rx="5" fill="{c["tenue"]}"/>
    <rect x="178" y="170" width="104" height="50" rx="9" fill="{c["principal_tinte"]}" stroke="{c["principal"]}" stroke-width="2"/>
    <path d="M192 195 l7 7 l13 -14" fill="none" stroke="{c["principal"]}" stroke-width="3"/>
    <rect x="222" y="190" width="46" height="9" rx="4.5" fill="{c["principal"]}" opacity="0.55"/>
    <path d="M216 246 h28" stroke="{c["tenue"]}" stroke-width="4"/>
  </g>
  <g font-family="{FUENTE}">
    <text x="356" y="128" font-size="72" font-weight="700" fill="{c["texto"]}">{TITULO}</text>
    <rect x="360" y="148" width="96" height="6" rx="3" fill="{c["principal"]}"/>
    <text x="360" y="198" font-size="28" fill="{c["texto_2"]}">{LEMA}</text>
    {chips(c)}
  </g>
</svg>
"""


def main():
    revisar = "--revisar" in sys.argv[1:]
    distintos = []
    for nombre, colores in TEMAS.items():
        destino = SALIDA / f"banner-{nombre}.svg"
        contenido = svg(colores)
        if revisar:
            if not destino.exists() or destino.read_text(encoding="utf-8") != contenido:
                distintos.append(destino.relative_to(RAIZ))
        else:
            destino.write_text(contenido, encoding="utf-8")
            print(f"escrito {destino.relative_to(RAIZ)}")
    if revisar:
        for d in distintos:
            print(f"{d}: no coincide con tools/banner.py (regenerar con python3 tools/banner.py)")
        print("FALLA banner" if distintos else "PASA banner")
        return 1 if distintos else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
