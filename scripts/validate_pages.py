"""Bloquea despliegues de borradores legales o con rutas internas rotas.

Uso local: python scripts/validate_pages.py
"""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import sys

ROOT = Path(__file__).resolve().parents[1] / "site"
EXPECTED = [
    ROOT / "index.html",
    ROOT / "politica-de-privacidad" / "index.html",
    ROOT / "eliminacion-de-datos" / "index.html",
    ROOT / "terminos-y-condiciones" / "index.html",
    ROOT / "assets" / "styles.css",
]
INCOMPLETE = [
    (re.compile(r"\[PENDIENTE[^]]*\]", re.I), "campos [PENDIENTE]"),
    (re.compile(r"\bborrador(?:es)?\b", re.I), "aviso de borrador"),
    (re.compile(r"revisi[oó]n interna", re.I), "aviso de revisión interna"),
]

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag not in {"a", "link", "script", "img"}:
            return
        keys = dict(attrs)
        target = keys.get("href") or keys.get("src")
        if target:
            self.urls.append(target)


def main() -> int:
    errors = []
    for file in EXPECTED:
        if not file.is_file():
            errors.append(f"Falta archivo obligatorio: {file.relative_to(ROOT)}")
    for file in ROOT.rglob("*.html"):
        content = file.read_text(encoding="utf-8")
        for regex, label in INCOMPLETE:
            matches = list(regex.finditer(content))
            if matches:
                errors.append(f"{file.relative_to(ROOT)}: {label} ({len(matches)})")
        parser = Links()
        parser.feed(content)
        for target in parser.urls:
            url = urlsplit(target)
            if url.scheme or url.netloc or target.startswith(('#', '//')):
                continue
            path = unquote(url.path)
            if not path:
                continue
            local = (file.parent / path).resolve()
            if not local.is_relative_to(ROOT.resolve()):
                errors.append(f"Enlace fuera del sitio: {target} en {file.relative_to(ROOT)}")
            elif not (local.is_file() or (local.is_dir() and (local / "index.html").is_file())):
                errors.append(f"Enlace local roto: {target} en {file.relative_to(ROOT)}")
    if errors:
        print("NO SE DESPLEGÓ: quedan pendientes legales o errores de enlaces:")
        for error in errors:
            print(" -", error)
        print("Revisa content/*.md y edita también site/**/*.html antes de publicar.")
        return 1
    print("OK: documentos sin marcadores de borrador y enlaces internos válidos.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
