#!/usr/bin/env python3
"""Rehace en llms.txt las dos listas de artículos del Newsroom (inglés y español) desde sitemap.xml,
con el título y la descripción de cada página. Correr al publicar un artículo: python3 scripts/llms-newsroom.py"""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOCS = re.findall(r"<loc>https://neuri\.tech/([^<]*)", (ROOT / "sitemap.xml").read_text("utf-8"))


def fila(p):
    h = (ROOT / p / "index.html").read_text("utf-8")
    t = html.unescape(re.search(r"<title>(.*?)</title>", h, re.S)[1])
    d = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', h)[1])
    return f"- [{t.removesuffix(' · neuri.bots')}](https://neuri.tech/{p}): {d}"


f = ROOT / "llms.txt"
s = f.read_text("utf-8")
for titulo, pre in (("neuri.bots Newsroom (English)", "en/still-available/newsroom/"), ("Newsroom de neuri.bots (español)", "sigue-disponible/newsroom/")):
    filas = [fila(p) for p in LOCS if p.startswith(pre) and p != pre]
    s, n = re.subn(rf"(## {re.escape(titulo)}\n\n[^\n]*\n\n)(?:- [^\n]*\n)+", lambda m: m[1] + "\n".join(filas) + "\n", s)
    assert n == 1 and filas, f"llms.txt: no encontré la sección «{titulo}»"
    print(f"{titulo}: {len(filas)} artículos")
f.write_text(s, "utf-8")
