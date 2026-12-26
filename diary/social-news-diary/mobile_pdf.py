"""Build a phone PDF from one dated Social News Diary HTML report.

Run python mobile_pdf.py YYYY-MM-DD-HHMM with Playwright, Chromium, a CJK
font, and PyMuPDF. The input HTML stays local.

Not part of the routine since the 2026-12-26 19:31 issue: the user reads the
standard version. latest.pdf is now a copy of report.pdf.
"""
import argparse
import re
import shutil
from pathlib import Path

import fitz
from playwright.sync_api import sync_playwright

CSS = """
@page {
  size: 430px 884px;
  margin: 33px 20px 34px;
  @top-left { content: 'SOCIAL NEWS DIARY'; color: #155c64; font: bold 10px Arial; letter-spacing: 1.5px; }
  @top-right { content: 'STAMP'; color: #516271; font: 11px Arial; }
  @bottom-left { content: 'TRENCHES  /  PLAYBOOK'; color: #526777; font: 10px Arial; letter-spacing: 1px; }
  @bottom-right { content: counter(page) '  /  ' counter(pages); color: #155c64; font: bold 11px Arial; }
}
* { box-sizing: border-box; overflow-wrap: anywhere; }
body { margin: 0; color: #182f40; font: 16px/1.54 Arial, 'Noto Sans CJK SC', sans-serif; }
a { color: #075f9d; text-decoration: underline; text-underline-offset: 2px; }
h1,h2,h3 { margin: 0 0 9px; line-height: 1.34; break-after: avoid; }
h1 { color: #10334c; font-size: 26px; margin: 12px 0 20px; }
h2 { color: #fff; background: #173e56; padding: 9px 11px; border-radius: 5px; font-size: 19px; }
h3 { color: #0a5a5e; font-size: 19px; margin-top: 13px; }
header, #assets, #audit { break-before: page; }
header { break-before: auto; break-after: page; }
p { margin: 5px 0 11px; orphans: 2; widows: 2; }
header p { margin-bottom: 16px; }
nav { background: #edf6f6; margin: 12px 0; padding: 8px 11px; font-size: 15px; break-inside: avoid; }
nav a { display: inline-block; width: 33%; text-align: center; padding: 6px 0; }
article { border-top: 2px solid #208585; padding-top: 8px; margin: 12px 0; }
article h3 { margin: 0 0 5px; }
article p, .meta, .sources, li, .entry { margin: 5px 0; font-size: 15px; }
.meta { color: #354f61; }
.ca { background: #e8f4f1; color: #084b46; border-left: 3px solid #258079;
      padding: 6px 8px; font: bold 14px/1.48 'Liberation Mono', 'Noto Sans CJK SC', monospace;
      word-break: break-all; break-inside: avoid; }
.entry { background: #f2f6f8; padding: 7px 9px; margin: 7px 0; }
.entry strong { display: block; font-size: 16px; }
ul { padding: 0; list-style: none; margin: 4px 0; }
li { padding: 5px 0 0; border-top: 1px dotted #bccad2; }
li span { font-weight: bold; }
.sources { color: #465b6c; }
.sm, .sm * { color: #c8102e !important; }
.ca.sm, .sm .ca { background: #fdecee; border-left-color: #c8102e; }
.screen-only, .finder, #catalog { display: none; }
"""

# Turn every column into inline labelled text. Move the original cell's child
# nodes, including evidence links, instead of rebuilding from plain text.
REFLOW = """
() => {
  document.querySelectorAll('style,link,script,.screen-only,#catalog').forEach(e => e.remove());
  const header = document.querySelector('header');
  header.id = 'start';
  const title = header.querySelector('h1');
  if (title && title.textContent.includes(' · ')) {
    const parts = title.textContent.split(' · ');
    title.replaceChildren(parts.shift(), document.createElement('br'), parts.join(' · '));
  }
  const main = document.querySelector('#assets');
  const audit = document.querySelector('#audit');
  const sections = [...document.querySelectorAll('body>section:not(#audit)')];
  const nav = document.createElement('nav');
  function jump(el, label) {
    if (!el) return;
    el.id ||= 'sec' + nav.childElementCount;
    const a = document.createElement('a');
    a.href = '#' + el.id;
    a.textContent = label;
    nav.append(a);
  }
  jump(sections[0], '事件与风险');
  jump(main, '逐币原帖');
  jump(audit, '账号审计');
  jump([...main.querySelectorAll('h2')].find(e=>e.textContent.includes('转发')), '转发线索');
  jump([...main.querySelectorAll('h2')].find(e=>e.textContent.includes('背景')), '背景线索');
  jump(sections[1], '统计口径');
  header.append(nav);
  for (const table of document.querySelectorAll('table')) {
    const list = document.createElement('div');
    const labels = [...table.rows[0].cells].map(e=>e.innerText.trim());
    const isAudit = audit.contains(table);
    for (const tr of [...table.rows].slice(1)) {
      const block = document.createElement('div');
      block.className = tr.classList.contains('sm') ? 'entry sm' : 'entry';
      const title = document.createElement('strong');
      block.append(title);
      [...tr.cells].forEach((cell,i) => {
        const inTitle = i === 0 || (isAudit && i === 1);
        const target = inTitle ? title : block;
        if (inTitle && i === 1) target.append('  ');
        if (!inTitle) {
          if (i > (isAudit ? 2 : 1)) target.append('  ·  ');
          target.append(labels[i] + ' ');
        }
        target.append(...cell.childNodes);
      });
      list.append(block);
    }
    table.replaceWith(list);
  }
}
"""


def build(folder):
    path = folder / 'report.html'
    stamp = folder.name
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}-\d{4}', stamp):
        stamp = f'{stamp[:10]}  {stamp[11:13]}:{stamp[13:]}  UTC+8'
    with sync_playwright() as runner:
        browser = runner.chromium.launch(executable_path=shutil.which('chromium'))
        page = browser.new_page(viewport={'width': 390, 'height': 810})
        page.route('**/*', lambda route: route.abort())
        page.set_content(path.read_text(encoding='utf-8'))
        assets = page.locator('#assets article').count()
        rows = page.locator('#audit tbody tr').count()
        evidence = page.locator('#assets article li').count()
        if not assets or not rows:
            raise ValueError('Missing report sections, check report.html structure')
        page.evaluate(REFLOW)
        page.add_style_tag(content=CSS.replace('STAMP', stamp))
        page.evaluate('document.fonts.ready')
        assert page.locator('#audit .entry').count() == rows
        assert page.locator('#assets article li').count() == evidence
        assert page.evaluate('document.body.scrollWidth') <= 390
        page.evaluate("""() => {
          for (const el of document.querySelectorAll('article, .entry, li, .sources')) {
            if (el.offsetHeight < (el.matches('article') ? 565 : 720))
              el.style.breakInside = 'avoid';
          }
        }""")
        urls = set(page.eval_on_selector_all('a[href^="http"]', 'links => links.map(l=>l.href)'))
        pdf = page.pdf(prefer_css_page_size=True, print_background=True, outline=True)
        browser.close()

    with fitz.open(stream=pdf, filetype='pdf') as doc:
        doc.set_metadata({'title': f'Social News Diary · {stamp} · 手机版', 'author': 'Trenches Playbook'})
        binary = doc.tobytes(garbage=4, deflate=True, deflate_images=True, deflate_fonts=True)
    with fitz.open(stream=binary, filetype='pdf') as doc:
        links = {l.get('uri') for p in doc for l in p.get_links() if l.get('uri')}
        missing = {u for u in urls - links if u.startswith('https://x.com/') and '/status/' in u}
        if missing:
            raise ValueError(f'Missing {len(missing)} X URLs')
        print(f'{len(doc)} pages, {assets} assets, {evidence} references, {rows} accounts, {len(links)} external URLs')
    (folder / 'mobile.pdf').write_bytes(binary)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path, help='Report directory containing report.html')
    build(parser.parse_args().folder.resolve())
