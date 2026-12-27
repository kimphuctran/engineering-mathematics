#!/usr/bin/env python3
"""Build the course book from notes/*.md with Pandoc, Chromium, PyMuPDF and pikepdf.

Install Pandoc, then: pip install "playwright>=1.42" "pymupdf>=1.24" "pikepdf==9.11.0"
For the original typography, install Noto Serif, Noto Sans and Latin Modern Math.
Install the browser: python -m playwright install chromium
Optional: set BOOK_CHROMIUM to a system Chromium executable.
Vietnamese: python typesetting/build_book.py
English: python typesetting/build_book.py --language en
"""
import argparse
import base64
from html import escape
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

import fitz
import pikepdf
from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/kimphuctran/engineering-mathematics"
EDITIONS = {
    "vi": {
        "title": "Engineering Mathematics — Toán kỹ thuật",
        "kicker": "BÀI GIẢNG ĐẠI HỌC", "subtitle": "Toán kỹ thuật",
        "topics": "Xác suất, thống kê, toán rời rạc và tối ưu hóa<br>Từ giám sát quá trình đến cơ sở toán học của HCLM",
        "plot_alt": "Miền khả thi của bài toán sản xuất với nghiệm tối ưu x bằng 4 và y bằng 2.",
        "caption": "Miền khả thi và phương án sản xuất tối ưu trong Bài 11.",
        "history": "Biên soạn 2009 &nbsp;·&nbsp; Giảng dạy 2009–2012<br>Biên tập và hoàn thiện năm 2026",
        "contents": "Mục lục",
        "subject": "Xác suất và thống kê, toán rời rạc và tối ưu hóa",
    },
    "en": {
        "title": "Engineering Mathematics",
        "kicker": "UNDERGRADUATE ENGINEERING", "subtitle": "Lecture notes and worked problems",
        "topics": "Probability, discrete mathematics and optimisation<br>Computing, learning and signals<br>From process monitoring to the mathematics of HCLM",
        "plot_alt": "Feasible production plans with optimum x = 4 and y = 2.",
        "caption": "The feasible region and optimal production plan from Lesson 11.",
        "history": "First prepared in 2009 &nbsp;·&nbsp; Taught from 2009 to 2012<br>Edited and completed in 2026",
        "contents": "Contents",
        "subject": "Mathematics for engineering, computer science, machine learning and digital signal processing",
    },
}

COVER = """
<section class="cover">
<div class="cover-kicker">{kicker}</div>
<div class="cover-title">Engineering Mathematics</div>
<div class="cover-sub">{subtitle}</div>
<div class="cover-description">{topics}</div>
<figure>
<svg viewBox="0 0 360 166" xmlns="http://www.w3.org/2000/svg" role="img"
     aria-label="{plot_alt}">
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
<figcaption>{caption}</figcaption>
</figure>
<div class="cover-bottom"><div class="cover-author">Kim Phuc Tran</div>
<div class="cover-history">{history}</div></div></section>
"""


def convert_note(source):
    args = ["pandoc", "-f", "markdown", "-t", "html5", "--mathml", str(source)]
    result = subprocess.run(args, capture_output=True, text=True, check=True)
    if result.stderr:
        raise RuntimeError(result.stderr)
    def embed_figure(match):
        local = (source.parent / match.group(1)).resolve()
        local.relative_to(ROOT / "notes")
        encoded = base64.b64encode(local.read_bytes()).decode("ascii")
        return f'src="data:image/png;base64,{encoded}"'

    html = re.sub(r'src="([^":]+\.png)"', embed_figure, result.stdout)
    return '<article data-file="' + escape(source.relative_to(ROOT).as_posix()) + '">' + html + '</article>'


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
          h => h.tagName === 'H1' || /^(?:Bài|Lesson)\s+[0-9]+\./.test(h.textContent));
        headings.forEach((h, j) => {
          if (j) h.id = 'unit-'+i+'-'+j;
          const label = h.textContent.trim().replace(/\s+/g, ' ');
          const item = document.createElement('a');
          item.className = 'toc-row ' + (j ? 'toc-minor' : 'toc-major');
          if (!j && section.dataset.file === 'notes/en/05-discrete-structures.md') {
            const nextPage = document.createElement('div');
            nextPage.className = 'toc-continuation';
            nextPage.textContent = 'Contents, continued';
            nav.append(nextPage);
          }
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
          const target = new URL(value, base+section.dataset.file);
          const name = decodeURIComponent(target.href.slice(base.length).split('#')[0]);
          a.href = byFile.has(name) && !target.hash ? '#'+byFile.get(name) : target.href;
        }
      }
      return entries;
    }""", REPO + "/blob/master/")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--language", choices=EDITIONS, default="vi")
    language = parser.parse_args().language
    edition = EDITIONS[language]
    notes = ROOT / "notes"
    if language == "en":
        notes = notes / "en"
    if language == "en":
        order = ["00-foreword.md", "01-probability-and-statistics.md",
                 "02-discrete-mathematics.md", "03-optimisation.md",
                 "05-discrete-structures.md", "07-mathematics-for-computer-science.md",
                 "09-linear-algebra-for-learning.md", "06-optimisation-for-learning.md",
                 "08-digital-signal-processing.md", "10-signal-applications.md",
                 "04-inspection-capstone.md", "11-monitoring-and-feedback.md",
                 "12-hclm-mathematical-foundations.md", "13-hclm-decision-lab.md"]
        sources = [notes / name for name in order]
    else:
        sources = sorted(notes.glob("[0-9][0-9]-*.md"))
        sources.extend(sorted((notes / "vi").glob("[0-9][0-9]-*.md")))
    chapters = "\n".join(convert_note(src) for src in sources)
    css = (ROOT / "typesetting" / "book.css").read_text()
    markup = (f'<!doctype html><html lang="{language}"><head><meta charset="UTF-8">'
              f'<title>{edition["title"]}</title><style>{css}</style></head><body>'
              + COVER.format_map(edition) + f'<nav><div class="toc-title">{edition["contents"]}</div></nav>'
              f'<main>{chapters}</main></body></html>')
    output = ROOT / "pdf" / f"Engineering_Mathematics_{language.upper()}.pdf"
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as tmp, sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get("BOOK_CHROMIUM"), args=["--no-sandbox"])
        page = browser.new_page()
        page.set_content(markup)
        page.emulate_media(media="print")
        page.evaluate("document.fonts.ready")
        labels = add_navigation_and_links(page)
        heading_text = page.locator("main :is(h1,h2,h3,h4)").all_text_contents()
        original_titles = {''.join(s.split()): ' '.join(s.split()) for s in heading_text}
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
            # Chromium can omit a space where a bookmark title wraps on the printed page.
            outline_xrefs = pdf.get_outline_xrefs()
            for index, (_, title, _) in enumerate(pdf.get_toc()):
                original = original_titles.get(''.join(title.split()))
                if original and original != title:
                    pdf.xref_set_key(outline_xrefs[index], "Title", fitz.get_pdf_str(original))
            metadata = pdf.metadata
            metadata.update(title=edition["title"], author="Kim Phuc Tran", subject=edition["subject"])
            pdf.set_metadata(metadata)
            completed = Path(tmp, "completed.pdf")
            pdf.save(completed, garbage=4, deflate=True)
            page_count = len(pdf)
        # Keep the first page at the front for readers that fetch one byte range at a time.
        web_copy = Path(tmp, "web.pdf")
        # Compress tagged structure objects for both editions, including the longer Vietnamese text.
        pikepdf.settings.set_flate_compression_level(9)
        with pikepdf.open(completed) as document:
            document.save(web_copy, linearize=True, deterministic_id=True,
                          recompress_flate=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
        with pikepdf.open(web_copy) as document:
            if len(document.pages) != page_count or not document.check_linearization():
                raise RuntimeError("PDF page count or linearization check failed")
        web_copy.replace(output)
        print(f"{output.name}: {page_count} pages, {len(labels)} contents entries")
        browser.close()


if __name__ == "__main__":
    main()
