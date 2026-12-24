"""Build publication-ready HTML, PDF (headless Edge), and DOCX exports for Study 3 Stage-1 Protocol & Gap Audit.

Uses global Python with python-docx (for DOCX) and Microsoft Edge headless (for PDF).
Zero fabricated data: embeds real PRISMA-ScR gap figures and scipy.stats power curves.
"""
from __future__ import annotations

import html
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # study3-deepfake-ncii-gap/
PAPER_DIR = ROOT / "paper"
MD_PATH = PAPER_DIR / "stage1_protocol_paper.md"
FIG_DIR = PAPER_DIR / "figures"

FIG_MAP = {
    "[FIGURE_1_PRISMA]": (
        "fig1_prisma_flow.png",
        "Figure 1. PRISMA-ScR identification, deduplication, screening, and inclusion flow (2018–2026) "
        "across OpenAlex, Crossref, and Paper 1 scoping-review reconciliation (n = 1,071 included across 595 venues).",
    ),
    "[FIGURE_2_GROWTH]": (
        "fig2_publication_growth.png",
        "Figure 2. Annual publication volume of included deepfake, NCII, and sextortion literature (2018–2026), "
        "stacked by geographic tier (Tier C Global, Tier B Other South Asia, Tier A Bangladesh).",
    ),
    "[FIGURE_3_GAPS]": (
        "fig3_gap_comparison.png",
        "Figure 3. Structural evidence-gap and Scopus-quality comparison across Tier A (Bangladesh, n = 37, "
        "manually audited), Tier B (Other South Asia, n = 385), and Tier C (Global, n = 649).",
    ),
    "[FIGURE_4_POWER]": (
        "fig4_power_curves.png",
        "Figure 4. A priori sensitivity power curves (scipy.stats, two-sided α = 0.05) for the balanced 8-cell "
        "2×2×2 factorial vignette experiment showing minimum detectable effect sizes (Cohen's d and 2-way Δd).",
    ),
}


def inline_html(s: str) -> str:
    s = s.replace("\\$", "$")
    s = s.replace("\\*", "\x00AST\x00")
    s = html.escape(s)
    # Restore minimal superscript/subscript markers ^text^
    s = re.sub(r"\^([^^]+)\^", r"<sup>\1</sup>", s)
    # Code spans first (protect from bold/italic)
    codes: list[str] = []
    def stash_code(m: re.Match) -> str:
        codes.append(f"<code>{m.group(1)}</code>")
        return f"\x00CODE{len(codes)-1}\x00"
    s = re.sub(r"`([^`]+)`", stash_code, s)
    # Bold & italic
    s = re.sub(r"\*\*\*([^*]+)\*\*\*", r"<strong><em>\1</em></strong>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    # Bare URLs -> clickable links
    s = re.sub(r"(https?://[^\s<),;]+)", r'<a href="\1">\1</a>', s)
    # Restore code spans and literal asterisks
    for i, c in enumerate(codes):
        s = s.replace(f"\x00CODE{i}\x00", c)
    s = s.replace("\x00AST\x00", "*")
    return s


def strip_md(s: str) -> str:
    s = s.replace("\\$", "$").replace("\\*", "*")
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\*\*\*([^*]+)\*\*\*", r"\1", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", s)
    s = re.sub(r"\^([^^]+)\^", r"\1", s)
    s = s.replace("\\", "")
    return s


def md_to_html(md_text: str) -> str:
    lines = md_text.splitlines()
    out: list[str] = []
    i = 0
    in_refs = False
    while i < len(lines):
        line_raw = lines[i]
        line = line_raw.rstrip()
        if not line.strip():
            i += 1
            continue
        if line.strip() == "---":
            out.append("<hr/>")
            i += 1
            continue
        # Figure placeholders
        stripped = line.strip().strip("`")
        if stripped in FIG_MAP:
            fname, cap = FIG_MAP[stripped]
            img_uri = (FIG_DIR / fname).resolve().as_uri()
            out.append(
                f'<figure><img src="{img_uri}" alt="{html.escape(cap)}"/>'
                f'<figcaption>{html.escape(cap)}</figcaption></figure>'
            )
            i += 1
            continue
        # Headings
        if line.startswith("# "):
            out.append(f'<h1 class="paper-title">{inline_html(line[2:].strip())}</h1>')
            i += 1
            continue
        if line.startswith("## "):
            h = line[3:].strip()
            in_refs = h.lower() == "references"
            cls = ' class="refs-heading"' if in_refs else ""
            out.append(f"<h2{cls}>{inline_html(h)}</h2>")
            i += 1
            continue
        if line.startswith("### "):
            out.append(f"<h3>{inline_html(line[4:].strip())}</h3>")
            i += 1
            continue
        if line.startswith("#### "):
            out.append(f'<p class="table-caption">{inline_html(line[5:].strip())}</p>')
            i += 1
            continue
        # Tables
        if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("|"):
            hdr = [c.strip() for c in line.strip("|").split("|")]
            align_raw = [c.strip() for c in lines[i + 1].strip("|").split("|")]
            aligns = []
            for a in align_raw:
                if a.startswith(":") and a.endswith(":"):
                    aligns.append("center")
                elif a.endswith(":"):
                    aligns.append("right")
                else:
                    aligns.append("left")
            thtml = ['<div class="tbl-wrap"><table><thead><tr>']
            for idx, hcell in enumerate(hdr):
                al = aligns[idx] if idx < len(aligns) else "left"
                thtml.append(f'<th style="text-align:{al}">{inline_html(hcell)}</th>')
            thtml.append("</tr></thead><tbody>")
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip("|").split("|")]
                thtml.append("<tr>")
                for idx, cell in enumerate(cells):
                    al = aligns[idx] if idx < len(aligns) else "left"
                    thtml.append(f'<td style="text-align:{al}">{inline_html(cell)}</td>')
                thtml.append("</tr>")
                i += 1
            thtml.append("</tbody></table></div>")
            out.append("".join(thtml))
            continue
        # Bullet list
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline_html(lines[i][2:].strip())}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        # Numbered list
        if re.match(r"^\d+\.\s+", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i]):
                items.append(f"<li>{inline_html(re.sub(r'^\d+\.\s+', '', lines[i]).strip())}</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue
        # Paragraph (collect contiguous lines ending without blank)
        p_raw = [line_raw]
        p_lines = [line]
        i += 1
        while (
            i < len(lines)
            and lines[i].strip()
            and not lines[i].startswith(("#", "|", "- ", "---"))
            and not re.match(r"^\d+\.\s+", lines[i])
            and lines[i].strip().strip("`") not in FIG_MAP
        ):
            p_raw.append(lines[i])
            p_lines.append(lines[i].rstrip())
            i += 1
        # Keep manual line-breaks when markdown lines end with two spaces
        if len(p_raw) > 1 and any(p.endswith("  ") for p in p_raw[:-1]):
            joined = "<br/>".join(inline_html(p.strip()) for p in p_lines)
        else:
            joined = inline_html(" ".join(p.strip() for p in p_lines))
        cls = ' class="ref-item"' if in_refs else ""
        out.append(f"<p{cls}>{joined}</p>")
    return "\n".join(out)


CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm; }
body { font-family: "Georgia", "Times New Roman", serif; font-size: 9.8pt; line-height: 1.46; color: #1a2433; margin: 0; }
.badge { display: inline-block; font-family: "Segoe UI", Arial, sans-serif; font-size: 7.8pt; font-weight: 700;
         letter-spacing: 0.05em; text-transform: uppercase; color: #0f3460; background: #e8f1f8;
         border: 1px solid #b8d0e8; border-radius: 4px; padding: 2px 8px; margin-bottom: 8px; }
h1.paper-title { font-family: "Segoe UI", Arial, sans-serif; font-size: 16.5pt; line-height: 1.24; color: #0b2545;
                 margin: 0 0 10px; font-weight: 700; }
h2 { font-family: "Segoe UI", Arial, sans-serif; font-size: 11.8pt; color: #0f3460; margin: 16px 0 6px;
     border-bottom: 1.5px solid #cbd5e1; padding-bottom: 3px; break-after: avoid; }
h3 { font-family: "Segoe UI", Arial, sans-serif; font-size: 10.2pt; color: #1d4e78; margin: 11px 0 4px; break-after: avoid; }
p { margin: 5px 0 7px; text-align: justify; }
p.table-caption { font-family: "Segoe UI", Arial, sans-serif; font-size: 9pt; font-weight: 700; color: #0f3460;
                  margin: 12px 0 4px; text-align: left; break-after: avoid; }
p.ref-item { padding-left: 18px; text-indent: -18px; font-size: 8.6pt; line-height: 1.38; text-align: left; margin: 3px 0; }
ul, ol { margin: 4px 0 8px; padding-left: 20px; }
li { margin: 2.5px 0; }
code { font-family: "Consolas", monospace; font-size: 8.2pt; background: #f1f5f9; padding: 1px 3px; border-radius: 3px; color: #0f3460; }
th code { background: rgba(255,255,255,0.18); color: #ffffff; }
hr { border: none; border-top: 1px solid #d5e0eb; margin: 12px 0; }
.tbl-wrap { margin: 4px 0 10px; break-inside: avoid; }
table { width: 100%; border-collapse: collapse; font-family: "Segoe UI", Arial, sans-serif; font-size: 7.9pt; line-height: 1.3; }
th { background: #0f3460; color: #ffffff; padding: 5px 6px; border: 1px solid #0f3460; font-weight: 600; }
td { padding: 4px 6px; border: 1px solid #cbd5e1; vertical-align: top; }
tbody tr:nth-child(even) { background: #f8fafc; }
figure { margin: 10px auto 12px; text-align: center; break-inside: avoid; }
figure img { max-width: 100%; height: auto; border: 1px solid #e2e8f0; border-radius: 3px; }
figcaption { font-family: "Segoe UI", Arial, sans-serif; font-size: 8.1pt; color: #475569; margin-top: 4px; text-align: left; line-height: 1.32; }
a { color: #1d4e78; text-decoration: none; word-break: break-word; }
"""


def build_html_and_pdf(md_text: str) -> None:
    body = md_to_html(md_text)
    full_html = (
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>'
        '<title>Study 3 Stage-1 Registered Protocol &amp; Systematic Gap Audit</title>'
        f'<style>{CSS}</style></head><body>'
        '<div class="badge">Stage-1 Pre-Data Registered Protocol &amp; Systematic Gap Audit · 25 Dec 2026</div>'
        f'{body}</body></html>'
    )
    html_path = PAPER_DIR / "study3_stage1_protocol_preprint.html"
    pdf_path = PAPER_DIR / "study3_stage1_protocol_preprint.pdf"
    html_path.write_text(full_html, encoding="utf-8")

    edge = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    cmd = [
        str(edge),
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        html_path.resolve().as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if res.returncode != 0:
        raise RuntimeError(f"Edge PDF export failed ({res.returncode}): {res.stderr}")
    print(f"Wrote {html_path.name} ({html_path.stat().st_size:,} bytes)")
    print(f"Wrote {pdf_path.name} ({pdf_path.stat().st_size:,} bytes)")


def build_docx(md_text: str) -> None:
    try:
        from docx import Document
        from docx.shared import Inches, Pt, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH
    except ImportError:
        print("python-docx not installed; skipping DOCX.")
        return

    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(10.5)

    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        line_raw = lines[i]
        line = line_raw.rstrip()
        if not line.strip() or line.strip() == "---":
            i += 1
            continue
        stripped = line.strip().strip("`")
        if stripped in FIG_MAP:
            fname, cap = FIG_MAP[stripped]
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run().add_picture(str(FIG_DIR / fname), width=Inches(6.2))
            cp = doc.add_paragraph()
            r = cp.add_run(cap)
            r.italic = True
            r.font.size = Pt(9)
            r.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
            i += 1
            continue
        if line.startswith("# "):
            h = doc.add_heading(strip_md(line[2:].strip()), level=0)
            i += 1
            continue
        if line.startswith("## "):
            doc.add_heading(strip_md(line[3:].strip()), level=1)
            i += 1
            continue
        if line.startswith("### "):
            doc.add_heading(strip_md(line[4:].strip()), level=2)
            i += 1
            continue
        if line.startswith("#### "):
            p = doc.add_paragraph()
            r = p.add_run(strip_md(line[5:].strip()))
            r.bold = True
            r.font.color.rgb = RGBColor(0x0F, 0x34, 0x60)
            i += 1
            continue
        if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("|"):
            hdr = [strip_md(c.strip()) for c in line.strip("|").split("|")]
            rows = []
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([strip_md(c.strip()) for c in lines[i].strip("|").split("|")])
                i += 1
            tbl = doc.add_table(rows=1 + len(rows), cols=len(hdr))
            tbl.style = "Light Grid Accent 1"
            for ci, txt in enumerate(hdr):
                tbl.rows[0].cells[ci].text = txt
            for ri, rdata in enumerate(rows):
                for ci, txt in enumerate(rdata):
                    if ci < len(hdr):
                        tbl.rows[ri + 1].cells[ci].text = txt
            doc.add_paragraph()
            continue
        if line.startswith("- "):
            doc.add_paragraph(strip_md(line[2:].strip()), style="List Bullet")
            i += 1
            continue
        if re.match(r"^\d+\.\s+", line):
            doc.add_paragraph(strip_md(re.sub(r"^\d+\.\s+", "", line).strip()), style="List Number")
            i += 1
            continue
        doc.add_paragraph(strip_md(line.strip()))
        i += 1

    docx_path = PAPER_DIR / "study3_stage1_protocol_submission.docx"
    doc.save(docx_path)
    print(f"Wrote {docx_path.name} ({docx_path.stat().st_size:,} bytes)")


def main() -> None:
    md_text = MD_PATH.read_text(encoding="utf-8")
    build_html_and_pdf(md_text)
    build_docx(md_text)


if __name__ == "__main__":
    main()
