"""Show what SM X accounts talk about in red in one Social News Diary report.

Run python sm_red.py YYYY-MM-DD-HHMM after report.html, README.md and
report.xlsx are written, and before report.pdf is made. The accounts are the
ones listed in sm_accounts.csv. Running it twice changes nothing more.

When an SM account mentions a coin, the whole block turns red: title, CA,
numbers, story and every post. So does any other block, paragraph or row that
names the account or holds that CA. report.html, report.pdf and report.xlsx get
red text. GitHub Markdown cannot show colored text, so README.md gets red dots.
"""
import argparse
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
RED = 'C8102E'
CSS = (f'.sm,.sm *{{color:#{RED}!important}}'
       f'.ca.sm,.sm .ca{{background:#fdecee!important;border-color:#{RED}!important}}')
STYLE = f'<style id="sm-red">{CSS}</style>'
NOTE = '红色整段为 SM 账号提到的币和讨论'
NONE = '本期没有 SM 账号提到的币'
CA = re.compile(r'0x[0-9a-fA-F]{40}|[1-9A-HJ-NP-Za-km-z]{32,44}')
ARTICLE = re.compile(r'<article\b.*?</article>', re.S)


def handles():
    with open(HERE / 'sm_accounts.csv', encoding='utf-8-sig') as f:
        return [r['账号'].strip().lstrip('@') for r in csv.DictReader(f) if r['账号'].strip()]


def add_class(tag):
    if 'class="' in tag:
        return tag.replace('class="', 'class="sm ', 1)
    return tag[:-1] + ' class="sm">'


def coin_cas(text, name):
    """Full contracts of the coins whose block mentions an SM account."""
    return {c for block in ARTICLE.findall(text) if name.search(block)
            for p in re.findall(r'<p class="ca">(.*?)</p>', block, flags=re.S) for c in CA.findall(p)}


def red_html(text, name, cas):
    def hit(s):
        return bool(name.search(s)) or any(c in s for c in cas)

    def label(s):
        return name.sub(lambda n: 'SM ' + n[0], s)

    def coin(block):  # a coin an SM account posted about: everything, CA included
        if not hit(block):
            return block
        tag, body = block.split('>', 1)
        body = body.replace('</h3>', ' · SM 账号提到</h3>', 1)
        body = re.sub(r'(<li[^>]*>)(.*?)(</li>)',
                      lambda li: f'{li[1]}<strong>{li[2]}</strong>{li[3]}' if name.search(li[2]) else li[0],
                      body, flags=re.S)
        return add_class(tag + '>') + label(body)

    def topic(m):  # outside the coin list: a titled block, up to the next title
        if not hit(m[0]):
            return m[0]
        return label(re.sub(r'<(?:h3|p|ul|table)\b[^>]*>', lambda t: add_class(t[0]), m[0]))

    def part(m):  # any other paragraph, list line or table row
        if 'class="sm' in m[1] or not hit(m[0]):
            return m[0]
        return add_class(m[1]) + name.sub(lambda n: 'SM ' + n[0], m[2], count=1) + m[3]

    out = []
    for piece in re.split(r'(<article\b.*?</article>)', text, flags=re.S):
        if piece.startswith('<article'):
            out.append(coin(piece))
            continue
        piece = re.sub(r'<h3\b.*?(?=<h[23]\b|</section>|</header>|</main>|\Z)', topic, piece, flags=re.S)
        for tag in ('p', 'li', 'tr'):
            piece = re.sub(rf'(<{tag}\b[^>]*>)((?:(?!<{tag}\b).)*?)(</{tag}>)', part, piece, flags=re.S)
        out.append(piece)
    return ''.join(out)


def red_markdown(text, name, cas):
    """Put a red dot in front of every line of an SM block."""
    def hit(s):
        return bool(name.search(s)) or any(c in s for c in cas)

    def dot(line):
        if line.startswith('- '):
            line = '- 🔴 ' + line[2:]
        elif line.strip() and not line.startswith(('|', '<', '#')):
            line = '🔴 ' + line
        return re.sub(r'\[?' + name.pattern, lambda m: ('SM ' if '🔴' in line else '🔴 SM ') + m[0], line, count=1, flags=re.I)

    out = []
    for block in re.split(r'(?m)^(?=#{1,3} )', text):
        if block.startswith('### ') and hit(block):
            head, _, body = block.partition('\n')
            block = '\n'.join([head + ' · 🔴 SM 账号提到'] + [dot(x) for x in body.split('\n')])
        else:
            block = '\n'.join(dot(x) if hit(x) else x for x in block.split('\n'))
        out.append(block)
    return ''.join(out)


def red_excel(book, names, cas):
    import copy
    import openpyxl
    wb = openpyxl.load_workbook(book)
    bare = re.compile(r'@?(?:' + '|'.join(map(re.escape, names)) + r')', re.I)
    rows = 0
    for ws in wb:
        for r in ws.iter_rows(min_row=2):
            values = [c.value.strip() for c in r if isinstance(c.value, str)]
            if any(v in cas or bare.fullmatch(v) for v in values):
                rows += 1
                for c in r:
                    font = copy.copy(c.font)
                    font.color = 'FF' + RED
                    c.font = font
    wb.save(book)
    return rows


def build(folder):
    names = handles()
    name = re.compile(r'@(?:' + '|'.join(map(re.escape, names)) + r')(?![A-Za-z0-9_])', re.I)
    page = folder / 'report.html'
    text = page.read_text(encoding='utf-8')
    if 'id="sm-red"' in text:
        print('already marked')
        return
    cas = coin_cas(text, name)
    blocks = sum(bool(name.search(b)) for b in ARTICLE.findall(text))
    text = red_html(text, name, cas).replace('</head>', STYLE + '</head>', 1)
    text = text.replace('</header>', f'<p class="sm">{NOTE if blocks else NONE}</p>\n</header>', 1)
    page.write_text(text, encoding='utf-8')
    note = folder / 'README.md'
    note.write_text(red_markdown(note.read_text(encoding='utf-8'), name, cas), encoding='utf-8')
    book = folder / 'report.xlsx'
    rows = red_excel(book, names, cas) if book.exists() else 0
    print(f'{len(names)} SM accounts, {blocks} red coin blocks, {len(cas)} contracts, {rows} red rows in Excel')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path, help='Report directory containing report.html')
    build(parser.parse_args().folder.resolve())
