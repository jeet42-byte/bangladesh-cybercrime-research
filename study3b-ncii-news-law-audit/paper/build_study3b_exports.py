"""Build publication-ready HTML, PDF (headless Edge), and DOCX exports for Study 3B (Option 1B)."""
from __future__ import annotations

import html
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # study3b-ncii-news-law-audit/
PAPER_DIR = ROOT / "paper"
MD_PATH = PAPER_DIR / "study3b_ncii_news_law_paper.md"
FIG_DIR = PAPER_DIR / "figures"

FIG_MAP = {
    "[FIGURE_1_EMERGENCE]": (
        "fig1_annual_emergence.png",
        "Figure 1. Annual reported NCII, sextortion, and synthetic/deepfake incident articles (bars; n = 96) and "
        "normalised incident rate per 100 cybercrime articles (dashed line, right axis) across six Bangladeshi outlets "
        "(2018–2026; denominator N = 1,964). AI deepfake cases rose from 0/51 (2018–2022) to 8/45 (2023–2026; Fisher p = 0.00163).",
    ),
    "[FIGURE_2_PROFILE]": (
        "fig2_platform_justice_profile.png",
        "Figure 2. (A) Primary platform mentioned (n = 96) and (B) harm, justice-pipeline, and legal-citation shares "
        "with 95% Wilson confidence intervals (*PCSW denominator restricted to post-launch 2021–2026 articles, n = 84).",
    ),
    "[FIGURE_3_PCSW]": (
        "fig3_pcsw_2024_monthly.png",
        "Figure 3. Official monthly cyber-harassment complaints received by Bangladesh Police Cyber Support for "
        "Women (PCSW, hotline 01320-000888) in 2024 (N = 9,117; BSS / Police HQ), contrasted with 0/84 (0.0%, "
        "95% Wilson CI 0.0–4.4%) post-launch news-reported NCII/sextortion articles (2021–2026).",
    ),
    "[FIGURE_4_STATUTORY]": (
        "fig4_statutory_heatmap.png",
        "Figure 4. Heuristic cross-jurisdictional NCII and deepfake statutory readiness rubric (10 criteria; 0 = absent, "
        "0.5 = partial/indirect, 1 = enacted) comparing Bangladesh (5.0/10) against India (8.0/10, incl. Feb 2026 "
        "2-hour takedown rule), UK (9.0/10), Australia (9.5/10), and the EU (10.0/10).",
    ),
}


def inline_html(s: str) -> str:
    s = s.replace("\\$", "$").replace("\\*", "\x00AST\x00")
    s = html.escape(s)
    s = re.sub(r"\^([^^]+)\^", r"<sup>\1</sup>", s)
    codes: list[str] = []
    def stash_code(m: re.Match) -> str:
        codes.append(f"<code>{m.group(1)}</code>")
        return f"\x00CODE{len(codes)-1}\x00"
    s = re.sub(r"`([^`]+)`", stash_code, s)
    s = re.sub(r"\*\*\*([^*]+)\*\*\*", r"<strong><em>\1</em></strong>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"(https?://[^\s<),;]+)", r'<a href="\1">\1</a>', s)
    for i, c in enumerate(codes):
        s = s.replace(f"\x00CODE{i}\x00", c)
    return s.replace("\x00AST\x00", "*")


def strip_md(s: str) -> str:
    s = s.replace("\\$", "$").replace("\\*", "*")
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\*\*\*([^*]+)\*\*\*", r"\1", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", s)
    s = re.sub(r"\^([^^]+)\^", r"\1", s)
    return s.replace("\\", "")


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
        if line.startswith("# "):
            out.append(f'<h1 class="paper-title">{inline_html(line[2:].strip())}</h1>')
            i += 1
            continue
        if line.startswith("## "):
            h = line[3:].strip()
            in_refs = h.lower() == "references"
            out.append(f"<h2>{inline_html(h)}</h2>")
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
        if line.startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("|"):
            hdr = [c.strip() for c in line.strip("|").split("|")]
            align_raw = [c.strip() for c in lines[i + 1].strip("|").split("|")]
            aligns = ["center" if (a.startswith(":") and a.endswith(":")) else ("right" if a.endswith(":") else "left") for a in align_raw]
            thtml = ['<div class="tbl-wrap"><table><thead><tr>']
            for idx, hcell in enumerate(hdr):
                thtml.append(f'<th style="text-align:{aligns[idx] if idx < len(aligns) else "left"}">{inline_html(hcell)}</th>')
            thtml.append("</tr></thead><tbody>")
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip("|").split("|")]
                thtml.append("<tr>")
                for idx, cell in enumerate(cells):
                    thtml.append(f'<td style="text-align:{aligns[idx] if idx < len(aligns) else "left"}">{inline_html(cell)}</td>')
                thtml.append("</tr>")
                i += 1
            thtml.append("</tbody></table></div>")
            out.append("".join(thtml))
            continue
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline_html(lines[i][2:].strip())}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        if re.match(r"^\d+\.\s+", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i]):
                items.append(f"<li>{inline_html(re.sub(r'^\d+\.\s+', '', lines[i]).strip())}</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue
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
        joined = "<br/>".join(inline_html(p.strip()) for p in p_lines) if (len(p_raw) > 1 and any(p.endswith("  ") for p in p_raw[:-1])) else inline_html(" ".join(p.strip() for p in p_lines))
        cls = ' class="ref-item"' if in_refs else ""
        out.append(f"<p{cls}>{joined}</p>")
    return "\n".join(out)


CSS = """
@page { size: A4; margin: 16mm 15mm 16mm 15mm; }
body { font-family: "Georgia", "Times New Roman", serif; font-size: 9.5pt; line-height: 1.43; color: #1a2433; margin: 0; }
.badge { display: inline-block; font-family: "Segoe UI", Arial, sans-serif; font-size: 7.6pt; font-weight: 700;
         letter-spacing: 0.05em; text-transform: uppercase; color: #0f3460; background: #e8f1f8;
         border: 1px solid #b8d0e8; border-radius: 4px; padding: 2px 8px; margin-bottom: 8px; }
h1.paper-title { font-family: "Segoe UI", Arial, sans-serif; font-size: 15.6pt; line-height: 1.24; color: #0b2545;
                 margin: 0 0 9px; font-weight: 700; }
h2 { font-family: "Segoe UI", Arial, sans-serif; font-size: 11.4pt; color: #0f3460; margin: 14px 0 5px;
     border-bottom: 1.5px solid #cbd5e1; padding-bottom: 2px; break-after: avoid; }
h3 { font-family: "Segoe UI", Arial, sans-serif; font-size: 9.9pt; color: #1d4e78; margin: 10px 0 4px; break-after: avoid; }
p { margin: 4.5px 0 6px; text-align: justify; }
p.table-caption { font-family: "Segoe UI", Arial, sans-serif; font-size: 8.8pt; font-weight: 700; color: #0f3460;
                  margin: 10px 0 3px; text-align: left; break-after: avoid; }
p.ref-item { padding-left: 16px; text-indent: -16px; font-size: 7.9pt; line-height: 1.32; text-align: left; margin: 2px 0; }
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


def main() -> None:
    md_text = MD_PATH.read_text(encoding="utf-8")
    body = md_to_html(md_text)
    full_html = (
        '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>'
        '<title>From Moral Panic to Statutory Lag — Bangladesh Deepfake, NCII &amp; Sextortion</title>'
        f'<style>{CSS}</style></head><body>'
        '<div class="badge">Original Empirical Research &amp; Comparative Legal Audit · Zero-PII Public Data · 27 Dec 2026</div>'
        f'{body}</body></html>'
    )
    html_path = PAPER_DIR / "study3b_ncii_news_law_preprint.html"
    pdf_path = PAPER_DIR / "study3b_ncii_news_law_preprint.pdf"
    html_path.write_text(full_html, encoding="utf-8")

    edge = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    res = subprocess.run(
        [str(edge), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
         f"--print-to-pdf={pdf_path}", html_path.resolve().as_uri()],
        capture_output=True, text=True, timeout=60,
    )
    if res.returncode != 0:
        raise RuntimeError(f"Edge PDF export failed: {res.stderr}")
    print(f"Wrote {html_path.name} ({html_path.stat().st_size:,} bytes)")
    print(f"Wrote {pdf_path.name} ({pdf_path.stat().st_size:,} bytes)")

    try:
        from docx import Document
        from docx.shared import Inches, Pt, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH
    except ImportError:
        return

    doc = Document()
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(10.5)
    lines = md_text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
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
            doc.add_heading(strip_md(line[2:].strip()), level=0)
        elif line.startswith("## "):
            doc.add_heading(strip_md(line[3:].strip()), level=1)
        elif line.startswith("### "):
            doc.add_heading(strip_md(line[4:].strip()), level=2)
        elif line.startswith("#### "):
            p = doc.add_paragraph()
            r = p.add_run(strip_md(line[5:].strip()))
            r.bold = True
            r.font.color.rgb = RGBColor(0x0F, 0x34, 0x60)
        elif line.startswith("|") and i + 1 < len(lines) and lines[i + 1].startswith("|"):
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
        elif line.startswith("- "):
            doc.add_paragraph(strip_md(line[2:].strip()), style="List Bullet")
        elif re.match(r"^\d+\.\s+", line):
            doc.add_paragraph(strip_md(re.sub(r"^\d+\.\s+", "", line).strip()), style="List Number")
        else:
            doc.add_paragraph(strip_md(line.strip()))
        i += 1

    docx_path = PAPER_DIR / "study3b_ncii_news_law_submission.docx"
    doc.save(docx_path)
    print(f"Wrote {docx_path.name} ({docx_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
