"""Show SM X accounts in red in one dated Social News Diary report.

Run python sm_red.py YYYY-MM-DD-HHMM after report.html, README.md and
report.xlsx are written, and before the PDFs are made. The accounts are the
ones listed in sm_accounts.csv. Running it twice changes nothing more.

report.html, both PDFs and report.xlsx get red text. GitHub Markdown cannot
show colored text, so README.md gets a red dot and SM before the account.
"""
import argparse
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
RED = 'C8102E'
STYLE = f'<style id="sm-red">.sm,.sm a{{color:#{RED}!important}}</style>'
NOTE = '红色为 SM 账号'


def handles():
    with open(HERE / 'sm_accounts.csv', encoding='utf-8-sig') as f:
        return [r['账号'].strip().lstrip('@') for r in csv.DictReader(f) if r['账号'].strip()]


def red_html(text, name):
    def red(s):
        return f'<span class="sm">{s}</span>'

    def item(m):  # one post of the account: the whole line
        return f'{m[1]}{red("SM " + m[2])}{m[3]}' if name.search(m[2]) else m[0]

    def row(m):  # one table row of the account: every cell
        if not name.search(m[0]):
            return m[0]
        cells = re.sub(r'(<td[^>]*>)(.*?)(</td>)', lambda c: c[1] + red(c[2]) + c[3], m[0], flags=re.S)
        return name.sub(lambda n: 'SM ' + n[0], cells, count=1)

    def para(m):  # other text: only the name
        return m[1] + name.sub(lambda n: red('SM ' + n[0]), m[2]) + m[3]

    def coin(m):  # a coin the account posted about: mark the title
        if not name.search(m[0]):
            return m[0]
        return re.sub(r'</h3>', red(' · SM 账号提到') + '</h3>', m[0], count=1)

    text = re.sub(r'<article\b.*?</article>', coin, text, flags=re.S)
    text = re.sub(r'(<li[^>]*>)(.*?)(</li>)', item, text, flags=re.S)
    text = re.sub(r'<tr\b.*?</tr>', row, text, flags=re.S)
    return re.sub(r'(<p\b[^>]*>)(.*?)(</p>)', para, text, flags=re.S)


def build(folder):
    names = handles()
    name = re.compile(r'@(?:' + '|'.join(map(re.escape, names)) + r')(?![A-Za-z0-9_])', re.I)
    page = folder / 'report.html'
    text = page.read_text(encoding='utf-8')
    if 'id="sm-red"' in text:
        print('already marked')
        return
    text = red_html(text, name).replace('</head>', STYLE + '</head>', 1)
    text = text.replace('</header>', f'<p><span class="sm">{NOTE}</span></p>\n</header>', 1)
    page.write_text(text, encoding='utf-8')

    note = folder / 'README.md'
    body = re.sub(r'\[?' + name.pattern, lambda m: '🔴 SM ' + m[0], note.read_text(encoding='utf-8'), flags=re.I)
    note.write_text(body, encoding='utf-8')

    cells = 0
    book = folder / 'report.xlsx'
    if book.exists():
        import copy
        import openpyxl
        wb = openpyxl.load_workbook(book)
        bare = re.compile(r'@?(?:' + '|'.join(map(re.escape, names)) + r')', re.I)
        for ws in wb:
            for r in ws.iter_rows(min_row=2):
                if any(isinstance(c.value, str) and bare.fullmatch(c.value.strip()) for c in r):
                    for c in r:
                        font = copy.copy(c.font)
                        font.color = 'FF' + RED
                        c.font = font
                    cells += 1
        wb.save(book)
    print(f'{len(names)} SM accounts, {text.count(chr(34) + "sm" + chr(34))} red parts in HTML, {body.count("🔴 SM")} marks in Markdown, {cells} red rows in Excel')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path, help='Report directory containing report.html')
    build(parser.parse_args().folder.resolve())
