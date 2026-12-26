#!/usr/bin/env python3
"""Build the course book from notes/*.md with Pandoc, Chromium and PyMuPDF.

Install Pandoc, then: pip install "playwright>=1.42" "pymupdf>=1.24"
For the original typography, install Noto Serif, Noto Sans and Latin Modern Math.
Install the browser: python -m playwright install chromium
Optional: set BOOK_CHROMIUM to a system Chromium executable.
Run from any directory: python typesetting/build_book.py
"""
from html import escape
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import fitz
from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "pdf" / "Engineering_Mathematics_VI.pdf"
REPO = "https://github.com/kimphuctran/engineering-mathematics"
COVER = """
<section class="cover">
<div class="cover-kicker">BÀI GIẢNG ĐẠI HỌC</div>
<div class="cover-title">Engineering Mathematics</div>
<div class="cover-sub">Toán kỹ thuật</div>
<div class="cover-description">Xác suất và thống kê<br>Toán rời rạc và tối ưu hóa</div>
<figure>
<svg viewBox="0 0 360 166" xmlns="http://www.w3.org/2000/svg" role="img"
     aria-label="Miền khả thi của bài toán sản xuất với nghiệm tối ưu x bằng 4 và y bằng 2.">
 <g fill="none" stroke="#d1dfdd" stroke-dasharray="2 4">
   <path d="M37 24V142 M82 24V142 M127 24V142 M172 24V142 M217 24V142 M262 24V142"/>
   <path d="M37 118H308 M37 94H308 M37 70H308 M37 46H308"/>
 </g>
 <path d="M37 142 L262 142 L217 94 L37 46 Z" stroke="#277f73" fill="#d2e8de" stroke-width="1.7"/>
 <g fill="none" stroke="#255b62" stroke-width="1.2"><path d="M37 18V142H314"/>
   <path d="M34 23l3 -5 3 5 M309 139l5 3 -5 3"/></g>
 <circle cx="217" cy="94" r="4.3" fill="#0b514d"/>
 <g font-family="Noto Sans, sans-serif" font-size="12" fill="#244c52">
   <text x="225" y="87">(4, 2)</text><text x="24" y="155">0</text>
   <text x="258" y="157">5</text><text x="22" y="50">4</text>
   <text x="320" y="145" font-style="italic">x</text><text x="32" y="12" font-style="italic">y</text>
 </g>
</svg>
<figcaption>Miền khả thi và phương án sản xuất tối ưu trong Bài 11.</figcaption>
</figure>
<div class="cover-bottom"><div class="cover-author">Kim Phuc Tran</div>
<div class="cover-history">Biên soạn 2009 &nbsp;·&nbsp; Giảng dạy 2009–2012<br>
Biên tập và hoàn thiện năm 2026</div></div></section>
"""


def convert_note(source):
    args = ["pandoc", "-f", "markdown", "-t", "html5", "--mathml", str(source)]
    result = subprocess.run(args, capture_output=True, text=True, check=True)
    if result.stderr:
        raise RuntimeError(result.stderr)
    return '<article data-file="' + escape(source.name) + '">' + result.stdout + '</article>'


def add_navigation_and_links(page):
    return page.evaluate(r"""base => {
      const nav = document.querySelector('nav');
      const entries = [];
      const sections = [...document.querySelectorAll('article')];
      const byFile = new Map(sections.map((s, i) => [s.dataset.file, 'unit-'+i]));
      for (const [i, section] of sections.entries()) {
        const first = section.querySelector('h1');
        first.id = 'unit-'+i;
        const headings = [...section.querySelectorAll('h1,h2')].filter(
          h => h.tagName === 'H1' || /^Bài\s+[0-9]+\./.test(h.textContent));
        headings.forEach((h, j) => {
          if (j) h.id = 'unit-'+i+'-'+j;
          const label = h.textContent.trim().replace(/\s+/g, ' ');
          const item = document.createElement('a');
          item.className = 'toc-row ' + (j ? 'toc-minor' : 'toc-major');
          item.href = '#'+h.id;
          const title = document.createElement('span');
          title.textContent = label;
          const dots = document.createElement('span');
          dots.className = 'leader';
          const num = document.createElement('span');
          num.className = 'number';
          num.textContent = '00';
          item.append(title, dots, num); nav.append(item);
          entries.push(label);
        });
        for (const a of section.querySelectorAll('a[href]')) {
          const value = a.getAttribute('href');
          if (value.startsWith('#') || /^[a-z]+:/i.test(value)) continue;
          const target = new URL(value, base+'notes/'+section.dataset.file);
          const name = decodeURIComponent(target.pathname.split('/').pop());
          a.href = byFile.has(name) && !target.hash ? '#'+byFile.get(name) : target.href;
        }
      }
      return entries;
    }""", REPO + "/blob/master/")


def main():
    sources = sorted((ROOT / "notes").glob("*.md"))
    if not sources or not sources[0].name.startswith("00-"):
        raise ValueError("Missing front matter in notes/00-*.md")
    chapters = "\n".join(convert_note(src) for src in sources)
    css = (ROOT / "typesetting" / "book.css").read_text()
    markup = ('<!doctype html><html lang="vi"><head><meta charset="UTF-8">'
              '<title>Engineering Mathematics — Toán kỹ thuật</title><style>' + css +
              '</style></head><body>' + COVER + '<nav><div class="toc-title">Mục lục</div></nav>'
              '<main>' + chapters + '</main></body></html>')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as tmp, sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get("BOOK_CHROMIUM"), args=["--no-sandbox"])
        page = browser.new_page()
        page.set_content(markup)
        page.emulate_media(media="print")
        page.evaluate("document.fonts.ready")
        labels = add_navigation_and_links(page)
        options = dict(print_background=True, prefer_css_page_size=True, outline=True, tagged=True)
        proof = Path(tmp, "proof.pdf")
        page.pdf(path=proof, **options)
        with fitz.open(proof) as pdf:
            toc = {''.join(title.split()): number for _, title, number in pdf.get_toc()}
            keys = [''.join(label.split()) for label in labels]
            missing = set(keys) - toc.keys()
            if missing:
                raise RuntimeError("Missing Chromium PDF destinations: " + repr(missing))
            pages = [toc[key] for key in keys]
        page.evaluate("""numbers => document.querySelectorAll('.number').forEach(
          (el, i) => el.textContent = numbers[i])""", pages)
        page.pdf(path=proof, **options)
        with fitz.open(proof) as pdf:
            destinations = {''.join(title.split()): number for _, title, number in pdf.get_toc()}
            if pages != [destinations[key] for key in keys]:
                raise RuntimeError("Contents pagination changed when setting page numbers")
            metadata = pdf.metadata
            metadata.update(title="Engineering Mathematics — Toán kỹ thuật", author="Kim Phuc Tran",
                            subject="Xác suất và thống kê, toán rời rạc và tối ưu hóa")
            pdf.set_metadata(metadata)
            pdf.save(OUTPUT, garbage=4, deflate=True, use_objstms=1)
            print(f"{OUTPUT.name}: {len(pdf)} pages, {len(labels)} contents entries")
        browser.close()


if __name__ == "__main__":
    main()
