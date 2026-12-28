"""Typeset the full Markdown course using the Springer Nature SNmono author class."""
from pathlib import Path
import json
import re
import shutil
import subprocess
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile
from urllib.parse import urljoin

import pikepdf

ROOT = Path(__file__).resolve().parents[1]
GITHUB = "https://github.com/kimphuctran/engineering-mathematics/blob/master/"
LOCAL = {
    "en": ("Engineering Mathematics", "Probability, statistics, discrete mathematics and optimisation",
           "English edition, December 2026",
           r"First prepared in 2009\\Taught from 2009 to 2012\\Edited and completed in 2014--2018\\Final editorial polish, selected updates and public release in 2026"),
    "vi": ("Toán kỹ thuật", "Xác suất, thống kê, toán rời rạc và tối ưu hóa",
           "Ấn bản tiếng Việt, tháng 12 năm 2026",
           r"Biên soạn năm 2009\\Giảng dạy từ năm 2009 đến năm 2012\\Biên tập và hoàn thiện trong giai đoạn 2014--2018\\Trau chuốt, cập nhật một số nội dung và công bố năm 2026"),
}


def edit_nodes(node, source, images, prefix):
    if isinstance(node, list):
        for item in node:
            edit_nodes(item, source, images, prefix)
    if not isinstance(node, dict):
        return
    kind = node.get("t")
    data = node.get("c")
    if kind == "Header":
        data[1][0] = prefix + data[1][0]
    elif kind == "Image":
        target = (source.parent / data[2][0]).resolve()
        name = "-".join(target.relative_to(ROOT / "notes").parts)
        shutil.copyfile(target, images / name)
        data[2][0] = "figures/" + name
    elif kind == "Link":
        href = data[2][0]
        if href.startswith("#"):
            data[2][0] = "#" + prefix + href[1:]
        else:
            data[2][0] = urljoin(GITHUB + source.relative_to(ROOT).as_posix(), href)
    if data is not None:
        edit_nodes(data, source, images, prefix)


def prepare(directory, language, sources):
    images = directory / "figures"
    images.mkdir(exist_ok=True)
    for i, source in enumerate(sources):
        ast = json.loads(subprocess.check_output(["pandoc", "-f", "markdown", "-t", "json", str(source)]))
        edit_nodes(ast["blocks"], source, images, f"unit{i:02d}-")
        conversion = subprocess.run(["pandoc", "-f", "json", "-t", "latex", "--wrap=none",
                                     "--top-level-division=chapter", "--no-highlight"],
                                    input=json.dumps(ast), capture_output=True, check=True, text=True)
        tex = conversion.stdout
        # The course contains single-line displays as well as arrays and cases.
        tex = re.sub(r"\\\[(.*?)\\\]", lambda m: "\\[\\boundedmath{" + m[1].strip() + "}\\]", tex, flags=re.S)
        tex = tex.replace(r"\begin{figure}", r"\begin{figure}[htbp]")
        tex = tex.replace(r"\includegraphics{", r"\includegraphics[width=.96\linewidth,height=.53\textheight,keepaspectratio]{")
        if i == 0:
            tex = re.sub(r"^\\chapter\{([^}]+)\}", lambda m: (r"\chapter*{" + m[1]
                         + r"}\markboth{" + m[1] + "}{" + m[1]
                         + r"}\addcontentsline{toc}{chapter}{" + m[1] + "}"), tex)
        # Short running titles leave a clear gutter between the heading and the folio.
        heads = {
            "en": {9: "Industrial signal processing", 14: "Inspection planning",
                   18: "Certifying paired quartic networks", 20: "Industrial process monitoring and Six Sigma"},
            "vi": {9: "Xử lý tín hiệu công nghiệp", 14: "Lập kế hoạch kiểm tra",
                   18: "Chứng nhận cực tiểu của mạng bậc bốn", 20: "Giám sát quá trình và Six Sigma"},
        }
        if i in heads[language]:
            tex = tex.replace("\n", "\n\\chaptermark{" + heads[language][i] + "}\n", 1)
        if i == 13:
            short = ("Lesson 39. Effect estimation and replication" if language == "en"
                     else "Bài 39. Ước lượng hiệu ứng và lặp lại thí nghiệm")
            tex = re.sub(r"(\\section\{(?:Bài|Lesson) 39\.[^\n]+)", lambda m:
                         m[1] + "\n\\sectionmark{" + short + "}", tex)
        # Keep punctuation in math and file names available as safe line breaks.
        tex = tex.replace("),(", r"),\allowbreak(")
        tex = re.sub(r"\\texttt\{([^{}]*)\}",
                     lambda m: r"\texttt{" + m[1].replace(r"\ ", r"\space ")
                     .replace("/", r"/\allowbreak ").replace(r"\_", r"\_\allowbreak ") + "}", tex)
        (directory / f"unit{i:02d}.tex").write_text(tex, encoding="utf-8")
    main = (ROOT / "typesetting/monograph.tex").read_text(encoding="utf-8")
    title, subtitle, edition, history = LOCAL[language]
    localise = (r"\renewcommand{\contentsname}{Mục lục}\renewcommand{\chaptername}{Chương}"
                r"\renewcommand{\figurename}{Hình}\renewcommand{\tablename}{Bảng}" if language == "vi" else "")
    params = dict(TITLE=title, SUBTITLE=subtitle, EDITION=edition, HISTORY=history, LANG=language,
                  LOCALISE=localise, CAPTION=("The feasible region and optimal plan in Lesson 11." if language == "en"
                                              else "Miền khả thi và phương án tối ưu trong Bài 11."),
                  UNITS="\n".join(f"\\input{{unit{i:02d}}}" for i in range(1,len(sources))))
    for key, value in params.items():
        main = main.replace(f"@@{key}@@", value)
    (directory / "book.tex").write_text(main, encoding="utf-8")


def build(language, sources, output):
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        prepare(directory, language, sources)
        for _ in range(3):
            run = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", "book.tex"],
                                 cwd=directory, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if run.returncode:
                raise RuntimeError(run.stdout.decode(errors="replace")[-3500:])
        with pikepdf.open(directory / "book.pdf") as document:
            count = len(document.pages)
            document.save(output, linearize=True)
        # Standalone sources use relative figure paths and the official external class.
        name = f"Engineering_Mathematics_{language.upper()}_LaTeX.zip"
        with ZipFile(output.parent / name, "w", compression=ZIP_DEFLATED) as archive:
            for file in sorted([*directory.glob("*.tex"), *(directory / "figures").glob("*.png")]):
                archive.write(file, file.relative_to(directory))
            archive.write(ROOT / "typesetting/README.md", "README.md")
        return count
