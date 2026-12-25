#!/usr/bin/env python3
"""Writes index.html, tr/, es/, ja/ and sitemap.xml from i18n/template.html.

Run after every change to the template or a translation:  python3 i18n/build.py
In the template {{English text}} is translated through i18n/<lang>.json; [[name]] is filled in here.
In a translation <1>…</1> stands for the first link of the English text, <2>…</2> for the second.
A missing, unused or broken translation stops the build.
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = 'https://usepilothouse.com/'
LANGS = {'en': ('English', 'en_US'), 'tr': ('Türkçe', 'tr_TR'), 'es': ('Español', 'es_ES'), 'ja': ('日本語', 'ja_JP')}
template = (ROOT / 'i18n/template.html').read_text()
path = lambda l: '' if l == 'en' else l + '/'
alternates = '\n'.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{path(l)}">' for l in LANGS) + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}">'

for lang, (_, locale) in LANGS.items():
    words = {} if lang == 'en' else json.loads((ROOT / f'i18n/{lang}.json').read_text())
    used = set()

    def say(m):
        en = m[1]
        if lang == 'en':
            return en
        used.add(en)
        links = re.findall(r'<a [^>]*>', en)
        text = re.sub(r'<(\d)>', lambda n: links[int(n[1]) - 1], words[en])
        text = re.sub(r'</\d>', '</a>', text)
        tags = lambda s: sorted(re.findall(r'<[^>]+>', s))
        assert tags(text) == tags(en), f'{lang}: tags differ in: {en[:80]}'
        return text

    html = re.sub(r'\{\{(.*?)\}\}', say, template, flags=re.S)
    assert lang == 'en' or used == set(words), f'{lang}: not used any more: {set(words) - used}'
    links = ''.join(f'<a href="/{path(l)}" lang="{l}" hreflang="{l}">{name}</a>' for l, (name, _) in LANGS.items())
    for key, value in {'lang': lang, 'LANG': lang.upper(), 'locale': locale, 'url': SITE + path(lang), 'alternates': alternates, 'langs': links}.items():
        html = html.replace(f'[[{key}]]', value)
    assert '[[' not in html and '{{' not in html, lang
    out = ROOT / path(lang) / 'index.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(html)

urls = [path(l) for l in LANGS] + ['privacy.html', 'security.html', 'support.html']
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{SITE}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
