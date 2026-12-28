# Building Engineering Mathematics

The English and Vietnamese books use the Springer Nature monograph class, SNmono, for the author's public teaching edition. Both use a 170 × 244 mm page, a 124 × 191 mm text area, Liberation Serif for prose and embedded mathematical fonts. The downloadable LaTeX projects include all 21 text units and eight figures for their respective editions.

## Compile a downloaded LaTeX project

1. Install XeLaTeX and the Liberation Serif, Sans and Mono fonts.
2. Obtain the unmodified class file `SNmono.cls` from the official monograph template. Place it next to `book.tex`, or install it in your local TeX tree. [Springer Nature monograph template](https://www.overleaf.com/latex/templates/template-for-springer-nature-monographs/jkmjvjrkqrpb)
3. Run `xelatex -halt-on-error book.tex` three times in that directory. The later passes resolve the contents, pagination and cross-references.

## Rebuild the course from Markdown

Install Pandoc 3.1 or later and the Python packages `pikepdf` and `playwright`. Run `python -m playwright install chromium`. Install the class in the TeX search path or set `TEXINPUTS` to the class directory followed by the platform path separator. From the repository root, run both commands.

```sh
python typesetting/build_book.py --language en
python typesetting/build_book.py --language vi
```

The build produces the PDF and stand-alone LaTeX ZIP for each language in `pdf/` and refreshes the accessible HTML readers. The reader keeps the same lesson links, MathML and original figures. The editable classroom slides can be regenerated with `python-pptx` by running `slides/build_slides_en.py` and `slides/build_slides.py`.
