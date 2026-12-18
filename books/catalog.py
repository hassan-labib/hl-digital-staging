#!/usr/bin/env python3
"""Render the public catalog from verified publication records, never scraped prices."""
import argparse
import html
import json
from pathlib import Path
import re
import sys

DIR = Path(__file__).resolve().parent
URL = re.compile(r'https://payhip\.com/b/[A-Za-z0-9]+\Z')
GROUPS = ('stories', 'color', 'work')
TOTA_GROUPS = ('tota-story', 'tota-color')
FIELDS = {'url', 'title', 'subtitle', 'category'}
SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
PATHS = {
    'stories': '<path d="M12 7C9 4 5 4 2 5v14c4-1 7-1 10 2 3-3 6-3 10-2V5c-3-1-7-1-10 2v14"/>',
    'color': '<path d="m4 16-1 5 5-1L20 8l-4-4L4 16Zm10-10 4 4M5 15l4 4M18 2l4 4"/>',
    'work': '<rect x="2" y="7" width="20" height="14" rx="3"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M2 13c7 3 13 3 20 0m-10 1v3"/>',
}
ARROW = SVG.format('<path d="M19 12H5m6 6-6-6 6-6"/>')


def validate(items):
    if not isinstance(items, list):
        raise ValueError('Expected an array of publication records')
    seen = set()
    for item in items:
        if not isinstance(item, dict) or set(item) != FIELDS:
            raise ValueError('Use only url, title, subtitle, category (no pricing fields)')
        if any(not isinstance(v, str) or not v.strip() for v in item.values()):
            raise ValueError('All publication fields must be nonempty text')
        if not URL.fullmatch(item['url']):
            raise ValueError('Use the verified public Payhip product URL, without parameters')
        if item['category'] not in GROUPS + TOTA_GROUPS:
            raise ValueError('Invalid category')
        if item['url'] in seen:
            raise ValueError('Duplicate public product URL')
        seen.add(item['url'])


def render(items, template):
    validate(items)

    def card(item, group):
        url, title, subtitle = (html.escape(item[k], quote=True) for k in ('url', 'title', 'subtitle'))
        icon = SVG.format(PATHS[group])
        return (f'<li><a class="card" href="{url}"><span class="icon">{icon}</span>'
                f'<span class="copy"><strong>{title}</strong><small>{subtitle}</small></span>'
                f'<span class="arrow">{ARROW}</span></a></li>')

    def cards(key, icon):
        return '\n'.join(card(item, icon) for item in items if item['category'] == key)

    tota = []
    for key, title, icon in [('tota-story', 'قصص توتا', 'stories'), ('tota-color', 'تلوين مع توتا', 'color')]:
        content = cards(key, icon)
        if content:
            tota.append(f'<h4 class="subgroup">{title}</h4>\n<ul>\n{content}\n</ul>')
    blocks = {key.upper(): cards(key, key) for key in GROUPS}
    blocks['TOTA_SECTION'] = (
        '<section class="tota" id="tota" aria-labelledby="tota-title">\n'
        '<h3 id="tota-title">حكايات توتا</h3>\n'
        '<p>قصص وكتب تلوين من عالم حكايات توتا.</p>\n'
        + '\n'.join(tota) + '\n</section>'
    ) if tota else ''
    for token in blocks:
        if template.count(f'@@{token}@@') != 1:
            raise ValueError(f'Expected a single template marker for {token}')
    return re.sub(r'@@([A-Z_]+)@@', lambda m: blocks[m[1]], template)


def write_text(path, text):
    if path.exists() and path.read_text(encoding='utf-8') == text:
        return
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_text(text, encoding='utf-8')
    tmp.replace(path)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--check', action='store_true', help='fail if generated HTML does not match catalog')
    cli.add_argument('--published-record', type=Path, help='JSON record from the verified Payhip release step')
    args = cli.parse_args()
    if args.check and args.published_record:
        cli.error('--check does not write; run it separately')
    data = DIR / 'catalog.json'
    target = DIR / 'index.html'
    items = json.loads(data.read_text(encoding='utf-8'))
    validate(items)
    if args.published_record:
        item = json.loads(args.published_record.read_text(encoding='utf-8'))
        validate([item])
        match = next((x for x in items if x['url'] == item['url']), None)
        if match is not None and match != item:
            cli.error('URL already exists with different metadata; inspect before editing')
        if match is None:
            items.append(item)
    output = render(items, (DIR / 'template.html').read_text(encoding='utf-8'))
    if args.check:
        if target.read_text(encoding='utf-8') != output:
            sys.exit('Catalog changed; regenerate books/index.html before shipping')
    else:
        write_text(data, json.dumps(items, ensure_ascii=False, indent=2) + '\n')
        write_text(target, output)


if __name__ == '__main__':
    main()
