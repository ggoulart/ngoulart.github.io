#!/usr/bin/env python3
"""Atualiza a lista de artigos em artigos.html a partir do feed do Substack.

Lê o feed RSS, monta um bloco HTML com título, data, resumo e link de cada post
e substitui o conteúdo entre os marcadores ARTIGOS:INICIO e ARTIGOS:FIM.
Só grava o arquivo se a lista mudou. Usa apenas a biblioteca padrão do Python.

Uso: python3 scripts/atualizar_artigos.py
"""

import html
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from datetime import timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

FEED_URL = "https://neimargoulart.substack.com/feed"
PAGINA = Path(__file__).resolve().parent.parent / "artigos.html"
MARCADOR = re.compile(r"(<!-- ARTIGOS:INICIO -->\n).*?(<!-- ARTIGOS:FIM -->)", re.S)

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]

VAZIO = """<div class="vazio">
<h2 class="serif">Os primeiros textos estão a caminho.</h2>
<p>Para ser avisado quando sair o primeiro, assine gratuitamente e receba cada artigo por e-mail.</p>
</div>
"""

try:
    from zoneinfo import ZoneInfo
    FUSO = ZoneInfo("America/Sao_Paulo")
except Exception:  # sem base de fusos: Brasília não tem horário de verão desde 2019
    FUSO = timezone(timedelta(hours=-3))


HEADERS = {
    # O Substack recusa (HTTP 403) pedidos de servidores de nuvem que não parecem navegador.
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/124.0 Safari/537.36",
    "Accept": "application/rss+xml, application/xml;q=0.9, text/xml;q=0.8, */*;q=0.5",
    "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
}


def baixar_feed() -> bytes:
    # Primeiro com parâmetro anti-cache (o Substack guarda o feed por alguns minutos);
    # se for recusado, tenta o endereço simples.
    tentativas = [f"{FEED_URL}?t={int(time.time())}", FEED_URL]
    erros = []
    for url in tentativas:
        req = urllib.request.Request(url, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read()
        except Exception as erro:
            erros.append(f"{url}: {erro}")
    raise RuntimeError("; ".join(erros))


def texto(item: ET.Element, tag: str) -> str:
    # O feed traz acentos como entidades HTML (ex.: &#237;), então decodificamos.
    return html.unescape((item.findtext(tag) or "").strip())


def ler_posts(xml: bytes) -> list[dict]:
    canal = ET.fromstring(xml).find("channel")
    if canal is None:
        raise ValueError("feed sem <channel>")
    posts = []
    for item in canal.findall("item"):
        titulo, link = texto(item, "title"), texto(item, "link")
        if not titulo or not link.startswith("https://"):
            continue
        data = parsedate_to_datetime(item.findtext("pubDate")).astimezone(FUSO)
        posts.append({"titulo": titulo, "link": link, "resumo": texto(item, "description"), "data": data})
    posts.sort(key=lambda p: p["data"], reverse=True)
    return posts


def montar_bloco(posts: list[dict]) -> str:
    if not posts:
        return VAZIO
    partes = []
    for p in posts:
        d = p["data"]
        e = lambda s: html.escape(s, quote=True)
        resumo = f'<p>{e(p["resumo"])}</p>\n' if p["resumo"] else ""
        partes.append(
            '<article class="post">\n'
            f'<time datetime="{d.date().isoformat()}">{d.day} de {MESES[d.month - 1]} de {d.year}</time>\n'
            "<div>\n"
            f'<h2 class="serif"><a href="{e(p["link"])}" target="_blank" rel="noopener">{e(p["titulo"])}</a></h2>\n'
            f"{resumo}"
            f'<a class="ler" href="{e(p["link"])}" target="_blank" rel="noopener">Ler o artigo</a>\n'
            "</div>\n"
            "</article>\n"
        )
    return "".join(partes)


def main() -> int:
    try:
        posts = ler_posts(baixar_feed())
    except Exception as erro:  # falha de rede ou feed inválido: não mexe na página
        print(f"Erro ao ler o feed, página mantida como está: {erro}", file=sys.stderr)
        return 1

    atual = PAGINA.read_text(encoding="utf-8")
    if not MARCADOR.search(atual):
        print("Marcadores ARTIGOS:INICIO/FIM não encontrados em artigos.html", file=sys.stderr)
        return 1

    nova = MARCADOR.sub(lambda m: m.group(1) + montar_bloco(posts) + m.group(2), atual, count=1)
    if nova == atual:
        print(f"Nenhuma mudança ({len(posts)} artigo(s) no feed).")
        return 0
    PAGINA.write_text(nova, encoding="utf-8")
    print(f"artigos.html atualizado com {len(posts)} artigo(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
