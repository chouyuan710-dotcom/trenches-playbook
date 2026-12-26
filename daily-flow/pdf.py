#!/usr/bin/env python3
"""Make a PDF copy of reports, for reading on a phone: reports/NAME.md -> reports/pdf/NAME.pdf

Not part of the routine since 2026-12-26: the user reads the GitHub page. Run it by hand only when a PDF is asked for.

usage: pdf.py NAME [NAME ...]     NAME = report file name without .md (e.g. 2026-12-17-1737)
       pdf.py --all               every report in reports/

Needs the Python `markdown` package (installed if missing) and Playwright with Chromium (node).
Relative links become GitHub links so they still work inside the PDF.
"""
import glob, json, os, re, subprocess, sys, tempfile, urllib.parse
from common import HERE

try:
    import markdown
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "markdown"], check=True)
    import markdown

REPORTS = os.path.join(HERE, "reports")
OUT = os.path.join(REPORTS, "pdf")
BASE = "https://github.com/chouyuan710-dotcom/trenches-playbook/blob/main/daily-flow/reports/"

CSS = """
@page { size: A4; margin: 12mm 9mm; }
body { font-family: Inter, "WenQuanYi Zen Hei", sans-serif;
       font-size: 10.5pt; line-height: 1.45; color: #1a1a1a; }
h1 { font-size: 17pt; margin: 0 0 6pt; }
h2 { font-size: 13pt; margin: 16pt 0 6pt; padding-bottom: 3pt; border-bottom: 1px solid #ccc;
     break-after: avoid; }
h3 { font-size: 11pt; margin: 12pt 0 4pt; break-after: avoid; }
p, li { margin: 4pt 0; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 7.5pt; line-height: 1.3; }
th, td { border: 1px solid #d0d0d0; padding: 2.5pt 3pt; vertical-align: top; text-align: left; }
th { background: #f2f2f2; }
tr { break-inside: avoid; }
code { font-family: "JetBrains Mono", "DejaVu Sans Mono", monospace; font-size: 0.92em; background: #f4f4f4;
       padding: 0 2pt; border-radius: 2pt; word-break: break-all; }
td code { font-size: 6.5pt; }
td.ca { min-width: 31mm; }
td.ca code { font-size: 6pt; background: none; padding: 0; }
a { color: #0b57d0; text-decoration: none; }
"""


def to_pdf(names):
    jobs = []
    tmp = tempfile.mkdtemp(prefix="pdf-")
    for name in names:
        md = open(os.path.join(REPORTS, name + ".md"), encoding="utf8").read()
        html = markdown.markdown(md, extensions=["tables"])
        # a cell holding only a contract address gets room for it (two lines at most)
        html = re.sub(r"<td><code>([0-9A-Za-z]{32,44})</code></td>", r'<td class="ca"><code>\1</code></td>', html)
        html = re.sub(r'href="(?!https?:|#|mailto:)([^"]+)"',
                      lambda m: f'href="{urllib.parse.urljoin(BASE, m.group(1))}"', html)
        page = os.path.join(tmp, name + ".html")
        open(page, "w", encoding="utf8").write(
            f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>{name}</title>'
            f"<style>{CSS}</style></head><body>{html}</body></html>")
        jobs.append({"html": page, "pdf": os.path.join(OUT, name + ".pdf")})
    os.makedirs(OUT, exist_ok=True)
    script = """
const { chromium } = require('playwright');
(async () => {
  const jobs = JSON.parse(process.argv[1]);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const j of jobs) {
    await page.goto('file://' + j.html);
    await page.pdf({ path: j.pdf, format: 'A4', printBackground: true,
                     margin: { top: '12mm', bottom: '12mm', left: '9mm', right: '9mm' } });
    console.log('pdf', j.pdf);
  }
  await browser.close();
})();
"""
    subprocess.run(["node", "-e", script, json.dumps(jobs)], check=True)


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--all"]:
        args = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(REPORTS, "20*.md")))
    if not args:
        sys.exit(__doc__)
    to_pdf(args)
