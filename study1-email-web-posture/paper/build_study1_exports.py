"""Build publication-ready HTML, PDF (via headless Edge), and DOCX exports for Study 1.

Usage:
    python build_study1_exports.py

Reads:
    ../paper_draft.md
    ../measure/analysis/fig_*.png

Writes:
    ../paper/study1_preprint.html
    ../paper/study1_preprint.pdf
    ../paper/study1_submission.docx (uses python-docx if available)
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # study1-email-web-posture/
MD_PATH = ROOT / "paper_draft.md"
FIG_DIR = ROOT / "measure" / "analysis"
OUT_DIR = ROOT / "paper"

FIGURES = [
    (
        "fig_spoofable_by_sector.png",
        "Figure 1. Primary, strict (p=reject only), and lenient (p=none + SPF -all) email spoofability "
        "by domestic sector (Round 1, n = 313), with 95% Wilson confidence intervals.",
    ),
    (
        "fig_dmarc_policy_breakdown.png",
        "Figure 2. Mutually exclusive DMARC policy distribution across domestic sectors (Round 1, n = 313).",
    ),
    (
        "fig_controls_by_sector.png",
        "Figure 3. Heatmap of email-authentication and web-transport security control adoption (% of "
        "measurable domains) by domestic sector (Round 1, n = 313).",
    ),
    (
        "fig_posture_scores.png",
        "Figure 4. Distributions of composite Email Posture Score (0–10) and Web Transport Score (0–6) "
        "across domestic sectors (Round 1, n = 313).",
    ),
    (
        "fig_regression_forest.png",
        "Figure 5. Forest plot of adjusted odds ratios (log scale, 95% profile-likelihood CIs) from the "
        "main Firth penalised logistic regression predicting domain spoofability (n = 313).",
    ),
    (
        "fig_regional_benchmark.png",
        "Figure 6. Matched South Asian regional benchmark (n = 26 per country; N = 130): overall "
        "spoofability with 95% Wilson CIs (left) and sector-level comparison (right).",
    ),
]


def clean_latex_html(text: str) -> str:
    """Convert inline LaTeX math expressions to clean academic HTML."""
    def repl(m: re.Match) -> str:
        s = m.group(1).strip()
        # Handle common patterns
        s = s.replace(r"\chi^2", "<i>χ</i><sup>2</sup>")
        s = s.replace(r"\varepsilon^2", "<i>ε</i><sup>2</sup>")
        s = s.replace(r"\kappa", "<i>κ</i>")
        s = s.replace(r"\beta", "<i>β</i>")
        s = s.replace(r"\alpha", "<i>α</i>")
        s = s.replace(r"\le", "≤")
        s = s.replace(r"\ge", "≥")
        s = s.replace(r"\pm", "±")
        s = s.replace(r"\cdot", "·")
        s = s.replace(r"\to", "→")
        s = s.replace(r"\neq", "≠")
        s = s.replace(r"\times", "×")
        s = s.replace(r"\text{adj}", "adj")
        s = re.sub(r"\\text\{([^}]*)\}", r"\1", s)
        s = re.sub(r"([A-Za-z])_\{([^}]+)\}", r"<i>\1</i><sub>\2</sub>", s)
        s = re.sub(r"([A-Za-z])\^2", r"<i>\1</i><sup>2</sup>", s)
        s = re.sub(r"\^\{([^}]+)\}", r"<sup>\1</sup>", s)
        s = re.sub(r"\\([a-zA-Z]+)", r"\1", s)
        # Italicize single math variables like n, p, H, F, R, V, N
        s = re.sub(r"\b([npHFRVNd])\b(?=\s*[=<>])", r"<i>\1</i>", s)
        s = s.replace(" - ", " − ")
        return s

    return re.sub(r"\$([^$\n]+)\$", repl, text)


def clean_latex_plain(text: str) -> str:
    """Convert inline LaTeX math expressions to clean Unicode plain text (for DOCX)."""
    def repl(m: re.Match) -> str:
        s = m.group(1).strip()
        s = s.replace(r"\chi^2", "χ²")
        s = s.replace(r"\varepsilon^2", "ε²")
        s = s.replace(r"\kappa", "κ")
        s = s.replace(r"\beta", "β")
        s = s.replace(r"\alpha", "α")
        s = s.replace(r"\le", "≤")
        s = s.replace(r"\ge", "≥")
        s = s.replace(r"\pm", "±")
        s = s.replace(r"\cdot", "·")
        s = s.replace(r"\to", "→")
        s = s.replace(r"\neq", "≠")
        s = s.replace(r"\times", "×")
        s = re.sub(r"\\text\{([^}]*)\}", r"\1", s)
        s = s.replace("_{adj}", "_adj")
        s = s.replace("^2", "²")
        s = re.sub(r"\^\{([^}]+)\}", r"^(\1)", s)
        s = re.sub(r"\\([a-zA-Z]+)", r"\1", s)
        return s

    return re.sub(r"\$([^$\n]+)\$", repl, text)


def inline_md_to_html(text: str) -> str:
    """Convert inline markdown (**bold**, *italic*, `code`, links, LaTeX) to HTML."""
    if re.match(r"^\*\\\*(.+)\*$", text):
        text = "*" + text[3:]
    text = text.replace(r"\*", "∗")
    codes: list[str] = []

    def save_code(m: re.Match) -> str:
        codes.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{len(codes)-1}\x00"

    text = re.sub(r"`([^`]+)`", save_code, text)
    # Protect LaTeX
    maths: list[str] = []

    def save_math(m: re.Match) -> str:
        maths.append(clean_latex_html(m.group(0)))
        return f"\x00MATH{len(maths)-1}\x00"

    text = re.sub(r"\$[^$\n]+\$", save_math, text)
    text = html.escape(text)
    # Markdown links
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', text)
    # Auto-link bare https URLs
    text = re.sub(r'(?<!href=")(https?://[^\s<),;]+)', r'<a href="\1">\1</a>', text)
    # Bold & italic
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)
    # Restore
    for i, c in enumerate(codes):
        text = text.replace(f"\x00CODE{i}\x00", c)
    for i, mm in enumerate(maths):
        text = text.replace(f"\x00MATH{i}\x00", mm)
    return text


def md_to_blocks(md_text: str) -> list[dict]:
    """Parse markdown into structured blocks."""
    lines = md_text.splitlines()
    blocks: list[dict] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if stripped == "---":
            blocks.append({"type": "hr"})
            i += 1
            continue
        if stripped.startswith("# "):
            blocks.append({"type": "h1", "text": stripped[2:].strip()})
            i += 1
            continue
        if stripped.startswith("## "):
            blocks.append({"type": "h2", "text": stripped[3:].strip()})
            i += 1
            continue
        if stripped.startswith("### "):
            blocks.append({"type": "h3", "text": stripped[4:].strip()})
            i += 1
            continue
        # Table
        if stripped.startswith("|") and i + 1 < len(lines) and lines[i + 1].strip().startswith("|") and "---" in lines[i + 1]:
            header = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            blocks.append({"type": "table", "header": header, "rows": rows})
            continue
        # Bullet list
        if re.match(r"^[-*]\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(re.sub(r"^[-*]\s+", "", lines[i].strip()))
                i += 1
            blocks.append({"type": "ul", "items": items})
            continue
        # Numbered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            blocks.append({"type": "ol", "items": items})
            continue
        # Blockquote
        if stripped.startswith("> "):
            q_lines = []
            while i < len(lines) and lines[i].strip().startswith("> "):
                q_lines.append(lines[i].strip()[2:])
                i += 1
            blocks.append({"type": "quote", "text": " ".join(q_lines)})
            continue
        # Paragraph
        p_lines = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if not nxt or nxt == "---" or nxt.startswith(("#", "|", "> ")) or re.match(r"^([-*]|\d+\.)\s+", nxt):
                break
            p_lines.append(nxt)
            i += 1
        blocks.append({"type": "p", "text": " ".join(p_lines)})
    return blocks


def figure_html(filename: str, caption: str) -> str:
    img_path = (FIG_DIR / filename).resolve().as_uri()
    return (
        f'<figure class="paper-fig">'
        f'<img src="{img_path}" alt="{html.escape(caption)}"/>'
        f'<figcaption>{html.escape(caption)}</figcaption>'
        f'</figure>'
    )


def build_html(md_text: str) -> str:
    blocks = md_to_blocks(md_text)
    body: list[str] = []
    in_refs = False
    in_title_block = True
    current_h2 = ""
    figs_inserted: set[str] = set()

    def maybe_insert_figs_after_table(text: str) -> None:
        pass

    for idx, b in enumerate(blocks):
        t = b["type"]
        if t == "h1":
            body.append(
                '<div class="preprint-banner">'
                '<span>PREPRINT · NOT YET PEER-REVIEWED · OSF: https://osf.io/ma79c</span>'
                '<span>Aggregate Data Only · No Institution Named for a Weakness</span>'
                '</div>'
            )
            body.append(f"<h1>{inline_md_to_html(b['text'])}</h1>")
            continue
        if t == "hr":
            if in_title_block:
                in_title_block = False
            body.append("<hr/>")
            continue
        if t == "h2":
            in_title_block = False
            current_h2 = b["text"].strip()
            in_refs = current_h2.lower().startswith("references")
            cls = ' class="ai-decl-head"' if "generative ai" in current_h2.lower() else ""
            # Insert figures cleanly right before section 4.3 / 4.4 / 5
            if current_h2.startswith("5. Discussion"):
                if "fig_regional_benchmark.png" not in figs_inserted:
                    body.append(figure_html(*FIGURES[5]))
                    figs_inserted.add("fig_regional_benchmark.png")
            body.append(f"<h2{cls}>{inline_md_to_html(current_h2)}</h2>")
            continue
        if t == "h3":
            txt = b["text"].strip()
            if txt.startswith("4.3 ") and "fig_spoofable_by_sector.png" not in figs_inserted:
                for fi in (0, 1, 2, 3):
                    fn, cap = FIGURES[fi]
                    if fn not in figs_inserted:
                        body.append(figure_html(fn, cap))
                        figs_inserted.add(fn)
            if txt.startswith("4.4 ") and "fig_regression_forest.png" not in figs_inserted:
                body.append(figure_html(*FIGURES[4]))
                figs_inserted.add("fig_regression_forest.png")
            body.append(f"<h3>{inline_md_to_html(txt)}</h3>")
            continue
        if t == "quote":
            body.append(f"<blockquote>{inline_md_to_html(b['text'])}</blockquote>")
            continue
        if t == "p":
            cls = "meta-line" if in_title_block else ("table-caption" if b["text"].startswith("**Table ") else "")
            if in_refs:
                cls = "ref-item"
            body.append(f'<p class="{cls}">{inline_md_to_html(b["text"])}</p>' if cls else f"<p>{inline_md_to_html(b['text'])}</p>")
            continue
        if t in ("ul", "ol"):
            if in_refs:
                for it in b["items"]:
                    body.append(f'<p class="ref-item">{inline_md_to_html(it)}</p>')
            else:
                tag = t
                lis = "".join(f"<li>{inline_md_to_html(it)}</li>" for it in b["items"])
                body.append(f"<{tag}>{lis}</{tag}>")
            continue
        if t == "table":
            ths = "".join(f"<th>{inline_md_to_html(c)}</th>" for c in b["header"])
            trs = []
            for row in b["rows"]:
                tds = "".join(f"<td>{inline_md_to_html(c)}</td>" for c in row)
                trs.append(f"<tr>{tds}</tr>")
            body.append(f'<div class="table-wrap"><table><thead><tr>{ths}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>')
            continue

    css = """
    @page {
        size: A4;
        margin: 18mm 16mm 18mm 16mm;
        @bottom-left { content: "Akif (2026) · Study 1 Preprint (OSF: osf.io/ma79c)"; font-size: 7.5pt; color: #666; }
        @bottom-right { content: "Page " counter(page) " of " counter(pages); font-size: 7.5pt; color: #666; }
    }
    * { box-sizing: border-box; }
    body {
        font-family: "Georgia", "Times New Roman", serif;
        font-size: 9.6pt;
        line-height: 1.48;
        color: #1c1f24;
        margin: 0;
        padding: 0;
    }
    .preprint-banner {
        display: flex;
        justify-content: space-between;
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 7.2pt;
        font-weight: 600;
        letter-spacing: 0.04em;
        color: #1d4e78;
        background: #eef4fa;
        border-top: 2px solid #1d4e78;
        border-bottom: 1px solid #c9daea;
        padding: 5px 8px;
        margin-bottom: 14px;
    }
    h1 {
        font-family: "Georgia", serif;
        font-size: 16.5pt;
        line-height: 1.26;
        color: #0e2439;
        margin: 0 0 10px 0;
    }
    h2 {
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 11.4pt;
        font-weight: 700;
        color: #153c5e;
        border-bottom: 1.2px solid #c6d6e5;
        padding-bottom: 3px;
        margin: 18px 0 8px 0;
        page-break-after: avoid;
        break-after: avoid;
    }
    h2.ai-decl-head {
        font-size: 10.6pt;
        background: #f5f7fa;
        border-left: 3px solid #1d4e78;
        padding: 5px 8px;
    }
    h3 {
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 9.8pt;
        font-weight: 700;
        color: #243b53;
        margin: 13px 0 5px 0;
        page-break-after: avoid;
        break-after: avoid;
    }
    p { margin: 0 0 7px 0; text-align: justify; hyphens: auto; }
    p.meta-line { text-align: left; font-family: "Segoe UI", Arial, sans-serif; font-size: 8.6pt; color: #334; margin-bottom: 4px; }
    p.table-caption { text-align: left; font-family: "Segoe UI", Arial, sans-serif; font-size: 8.4pt; margin: 10px 0 4px 0; page-break-after: avoid; break-after: avoid; }
    p.ref-item { text-align: left; padding-left: 18px; text-indent: -18px; font-size: 8.4pt; line-height: 1.38; margin-bottom: 4.5px; }
    blockquote {
        margin: 6px 0 8px 0;
        padding: 7px 12px;
        background: #f7f9fc;
        border-left: 3px solid #2b5c8f;
        font-size: 9.1pt;
        color: #222;
    }
    ul, ol { margin: 4px 0 8px 0; padding-left: 20px; }
    li { margin-bottom: 3.5px; text-align: justify; }
    hr { border: none; border-top: 0.7px solid #d5dde5; margin: 12px 0; }
    code {
        font-family: "Consolas", "Courier New", monospace;
        font-size: 8.1pt;
        background: #f2f4f7;
        padding: 0 2px;
        border-radius: 2px;
    }
    th code {
        background: rgba(255, 255, 255, 0.2);
        color: #ffffff;
        padding: 0 2px;
    }
    td code {
        font-size: 6.7pt;
    }
    a { color: #1d4e78; text-decoration: none; word-break: break-word; }
    .table-wrap { margin: 4px 0 10px 0; page-break-inside: avoid; break-inside: avoid; }
    table {
        width: 100%;
        border-collapse: collapse;
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 7.0pt;
        line-height: 1.28;
    }
    th {
        background: #153c5e;
        color: #fff;
        font-weight: 600;
        text-align: left;
        padding: 4px 4.5px;
        border: 0.5px solid #153c5e;
    }
    td {
        padding: 3.5px 4.5px;
        border-bottom: 0.5px solid #d0d7de;
        vertical-align: top;
    }
    tbody tr:nth-child(even) td { background: #f7f9fc; }
    figure.paper-fig {
        margin: 10px auto 12px auto;
        text-align: center;
        page-break-inside: avoid;
        break-inside: avoid;
    }
    figure.paper-fig img {
        max-width: 97%;
        max-height: 105mm;
        height: auto;
        border: 0.5px solid #e1e6ec;
        padding: 2px;
        background: #fff;
    }
    figcaption {
        font-family: "Segoe UI", Arial, sans-serif;
        font-size: 7.8pt;
        color: #334;
        text-align: left;
        margin: 4px auto 0 auto;
        max-width: 97%;
        line-height: 1.32;
    }
    """
    return (
        f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'/>"
        f"<title>Study 1 Preprint — Ahnaf Akif (2026)</title>"
        f"<style>{css}</style></head><body>{''.join(body)}</body></html>"
    )


def render_pdf(html_path: Path, pdf_path: Path) -> None:
    edge_candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    ]
    browser = next((p for p in edge_candidates if Path(p).exists()), None)
    if not browser:
        raise RuntimeError("No Edge/Chrome found for PDF rendering.")
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        html_path.resolve().as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if res.returncode != 0 or not pdf_path.exists():
        raise RuntimeError(f"PDF render failed: {res.stderr}")


def build_docx(md_text: str, docx_path: Path) -> None:
    try:
        from docx import Document
        from docx.shared import Inches, Pt, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH
    except ImportError:
        print("WARN: python-docx not installed; skipping .docx generation.")
        return

    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(10)

    def add_rich_runs(par, text: str, base_size: float = 10.0) -> None:
        text = clean_latex_plain(text)
        # Split by **bold**, *italic*, `code`
        tokens = re.split(r"(\*\*[^*]+\*\*|`[^`]+`|\*[^*\n]+\*)", text)
        for tok in tokens:
            if not tok:
                continue
            if tok.startswith("**") and tok.endswith("**"):
                r = par.add_run(tok[2:-2])
                r.bold = True
            elif tok.startswith("`") and tok.endswith("`"):
                r = par.add_run(tok[1:-1])
                r.font.name = "Consolas"
                r.font.size = Pt(max(base_size - 1.0, 7.5))
            elif tok.startswith("*") and tok.endswith("*"):
                r = par.add_run(tok[1:-1])
                r.italic = True
            else:
                r = par.add_run(tok)
            if not tok.startswith("`"):
                r.font.size = Pt(base_size)

    def add_fig(filename: str, caption: str) -> None:
        fpath = FIG_DIR / filename
        if not fpath.exists():
            return
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(fpath), width=Inches(6.5))
        cp = doc.add_paragraph()
        r = cp.add_run(caption)
        r.italic = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(0x33, 0x44, 0x55)

    blocks = md_to_blocks(md_text)
    in_refs = False
    figs_inserted: set[str] = set()
    for b in blocks:
        t = b["type"]
        if t == "hr":
            continue
        if t == "h1":
            p = doc.add_heading(clean_latex_plain(b["text"]), level=0)
            continue
        if t == "h2":
            txt = b["text"].strip()
            in_refs = txt.lower().startswith("references")
            if txt.startswith("5. Discussion") and "fig_regional_benchmark.png" not in figs_inserted:
                add_fig(*FIGURES[5])
                figs_inserted.add("fig_regional_benchmark.png")
            doc.add_heading(clean_latex_plain(txt), level=1)
            continue
        if t == "h3":
            txt = b["text"].strip()
            if txt.startswith("4.3 ") and "fig_spoofable_by_sector.png" not in figs_inserted:
                for fi in (0, 1, 2, 3):
                    add_fig(*FIGURES[fi])
                    figs_inserted.add(FIGURES[fi][0])
            if txt.startswith("4.4 ") and "fig_regression_forest.png" not in figs_inserted:
                add_fig(*FIGURES[4])
                figs_inserted.add("fig_regression_forest.png")
            doc.add_heading(clean_latex_plain(txt), level=2)
            continue
        if t == "quote":
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.35)
            add_rich_runs(p, b["text"], base_size=9.5)
            continue
        if t == "p":
            p = doc.add_paragraph()
            if in_refs:
                p.paragraph_format.left_indent = Inches(0.3)
                p.paragraph_format.first_line_indent = Inches(-0.3)
                add_rich_runs(p, b["text"], base_size=9.0)
            else:
                add_rich_runs(p, b["text"], base_size=10.0)
            continue
        if t in ("ul", "ol"):
            if in_refs:
                for it in b["items"]:
                    p = doc.add_paragraph()
                    p.paragraph_format.left_indent = Inches(0.3)
                    p.paragraph_format.first_line_indent = Inches(-0.3)
                    add_rich_runs(p, it, base_size=9.0)
            else:
                style_name = "List Bullet" if t == "ul" else "List Number"
                for it in b["items"]:
                    p = doc.add_paragraph(style=style_name)
                    add_rich_runs(p, it, base_size=9.5)
            continue
        if t == "table":
            ncols = len(b["header"])
            tbl = doc.add_table(rows=1 + len(b["rows"]), cols=ncols)
            tbl.style = "Light List Accent 1"
            for ci, c in enumerate(b["header"]):
                cell = tbl.rows[0].cells[ci]
                cell.text = ""
                add_rich_runs(cell.paragraphs[0], c, base_size=7.5)
                for run in cell.paragraphs[0].runs:
                    run.bold = True
            for ri, row in enumerate(b["rows"], start=1):
                for ci in range(min(ncols, len(row))):
                    cell = tbl.rows[ri].cells[ci]
                    cell.text = ""
                    add_rich_runs(cell.paragraphs[0], row[ci], base_size=7.5)
            doc.add_paragraph()

    doc.save(str(docx_path))


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    md_text = MD_PATH.read_text(encoding="utf-8")
    html_out = OUT_DIR / "study1_preprint.html"
    pdf_out = OUT_DIR / "study1_preprint.pdf"
    docx_out = OUT_DIR / "study1_submission.docx"

    html_out.write_text(build_html(md_text), encoding="utf-8")
    print(f"Wrote {html_out} ({html_out.stat().st_size:,} bytes)")
    render_pdf(html_out, pdf_out)
    print(f"Wrote {pdf_out} ({pdf_out.stat().st_size:,} bytes)")
    build_docx(md_text, docx_out)
    if docx_out.exists():
        print(f"Wrote {docx_out} ({docx_out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
