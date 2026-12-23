#!/usr/bin/env python3
"""Compile formatted CHEM 312/312L TEAM_99 M1-M4 Student Submission PDFs via pdflatex.

Zero mocks, pure LF, converts verified TEAM_99 Markdown deliverables into clean
Cumberland University publication-styled PDFs with booktabs tables & clickable DOIs.
"""
from __future__ import annotations

import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(r"D:\__CoChem\e2e_chem312test\ansacs_CoChem-BASE\CHEM312test")
OUT_DIR = ROOT / "lead" / "milestone_pdfs"

PREAMBLE = r"""\documentclass[10pt,letterpaper]{article}
\usepackage[margin=0.72in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{mathpazo}
\usepackage{microtype}
\usepackage{xcolor}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage{hyperref}
\usepackage{fancyhdr}

\definecolor{CUMaroon}{HTML}{7A1C1C}
\definecolor{CUSlate}{HTML}{2C3E50}
\definecolor{SoftBg}{HTML}{F7F7F7}

\hypersetup{
  colorlinks=false,
  pdfborderstyle={/S/U/W 0.6},
  allbordercolors=CUMaroon,
  pdfdisplaydoctitle=true,
  pdftitle={__PDF_TITLE__},
  pdfauthor={TEAM_99 (CHEM312test) - Cumberland University CHEM 312/312L}
}

\pagestyle{fancy}
\fancyhf{}
\lhead{\small\textcolor{CUSlate}{\textbf{CHEM 312 / 312L (Spring 2027) --- TEAM\_99 (Allyl Formate)}}}
\rhead{\small\textcolor{CUMaroon}{\textbf{__SHORT_HEADER__}}}
\cfoot{\small\thepage}
\renewcommand{\headrulewidth}{0.5pt}

\setlength{\parskip}{4pt}
\setlength{\parindent}{0pt}

\begin{document}
\begin{center}
  {\LARGE\bfseries\color{CUMaroon} __MAIN_TITLE__}\\[4pt]
  {\normalsize\color{CUSlate} __SUBTITLE__}\\[4pt]
  {\small Cumberland University (TTU CP-FTMW Collaborator) $\cdot$ CoChem Pipeline 6.0.0 $\cdot$ Zero-PII Simulated Student Dry-Run (\texttt{TEAM\_99})}
\end{center}
\vspace{4pt}
\hrule
\vspace{8pt}
"""


def tex_escape(s: str) -> str:
    # Normalize unicode characters safely for pdflatex
    repls = {
        "\u2014": "---",
        "\u2013": "--",
        "\u2212": "-",
        "\u00b0": " deg",
        "\u00b1": "+/-",
        "\u2248": "~",
        "\u2264": "<=",
        "\u2265": ">=",
        "\u00d7": "x",
        "\u00b7": " . ",
        "\u22c5": " . ",
        "\u2192": "->",
        "\u2190": "<-",
        "\u2194": "<->",
        "\u03bd": "nu",
        "\u0394": "Delta",
        "\u03b4": "delta",
        "\u03bc": "mu",
        "\u03ba": "kappa",
        "\u03c3": "sigma",
        "\u03c4": "tau",
        "\u03b8": "theta",
        "\u03c9": "omega",
        "\u00c5": "A",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": "``",
        "\u201d": "''",
        "\u2026": "...",
        "\u00ed": "i",
        "\u00e9": "e",
        "\u00f6": "o",
        "\u00fc": "u",
        "\u2080": "0",
        "\u2081": "1",
        "\u2082": "2",
        "\u2083": "3",
        "\u2084": "4",
        "\u00b2": "^2",
        "\u00b3": "^3",
    }
    for k, v in repls.items():
        s = s.replace(k, v)
    # Strip any remaining non-ASCII safely
    s = "".join(ch if ord(ch) < 128 else " " for ch in s)
    # Escape LaTeX specials
    out = []
    for ch in s:
        if ch == "\\":
            out.append(r"\textbackslash{}")
        elif ch in "&%$#_{}":
            out.append("\\" + ch)
        elif ch == "~":
            out.append(r"\textasciitilde{}")
        elif ch == "^":
            out.append(r"\textasciicircum{}")
        else:
            out.append(ch)
    return "".join(out)


def inline_md_to_tex(text: str) -> str:
    # Strip inline $...$ LaTeX wrappers to plain readable escaped text so broken markdown math never fails pdflatex
    text = re.sub(r"\$\$(.*?)\$\$", lambda m: m.group(1), text)
    text = re.sub(r"\$([^$]+)\$", lambda m: m.group(1), text)
    # Handle code spans, bold, italic, and bare URLs
    tokens: list[tuple[str, str]] = []
    pos = 0
    pat = re.compile(r"(`[^`]+`|\*\*[^*]+\*\*|https?://[^\s|)]+)")
    for m in pat.finditer(text):
        if m.start() > pos:
            tokens.append(("txt", text[pos:m.start()]))
        tok = m.group(0)
        if tok.startswith("`") and tok.endswith("`"):
            tokens.append(("code", tok[1:-1]))
        elif tok.startswith("**") and tok.endswith("**"):
            tokens.append(("bold", tok[2:-2]))
        else:
            tokens.append(("url", tok))
        pos = m.end()
    if pos < len(text):
        tokens.append(("txt", text[pos:]))

    parts: list[str] = []
    for kind, val in tokens:
        if kind == "txt":
            # handle simple *italic*
            val_esc = re.sub(r"\*([^*\n]+)\*", lambda mm: "<<<IT>>>" + mm.group(1) + "<<<END>>>", val)
            esc = tex_escape(val_esc)
            esc = esc.replace("<<<IT>>>", r"\textit{").replace("<<<END>>>", "}")
            parts.append(esc)
        elif kind == "code":
            # Allow wrapping inside long code strings
            code_esc = tex_escape(val).replace("/", r"/\allowbreak{}").replace(r"\_", r"\_\allowbreak{}")
            parts.append(r"{\footnotesize\ttfamily " + code_esc + "}")
        elif kind == "bold":
            parts.append(r"\textbf{" + tex_escape(val) + "}")
        elif kind == "url":
            clean_url = val.rstrip(".,;)")
            parts.append(r"\href{" + clean_url + r"}{\footnotesize\ttfamily " + tex_escape(clean_url).replace("/", r"/\allowbreak{}") + "}")
    return "".join(parts)


def md_to_latex_body(md_text: str) -> str:
    lines = md_text.replace("\r\n", "\n").splitlines()
    out: list[str] = []
    i = 0
    in_ul = False
    in_ol = False
    in_code = False

    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul:
            out.append(r"\end{itemize}")
            in_ul = False
        if in_ol:
            out.append(r"\end{enumerate}")
            in_ol = False

    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            close_lists()
            if not in_code:
                out.append(r"\begin{quote}\footnotesize\ttfamily")
                in_code = True
            else:
                out.append(r"\end{quote}")
                in_code = False
            i += 1
            continue
        if in_code:
            out.append(tex_escape(line) + r"\\")
            i += 1
            continue

        stripped = line.strip()
        if not stripped:
            close_lists()
            out.append("")
            i += 1
            continue
        if stripped == "---":
            close_lists()
            out.append(r"\vspace{4pt}\hrule\vspace{4pt}")
            i += 1
            continue

        # Markdown table detection
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\|\s*[-:]+", lines[i + 1].strip()):
            close_lists()
            hdr = [c.strip() for c in stripped.strip("|").split("|")]
            ncols = len(hdr)
            i += 2
            rows: list[list[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                r = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                while len(r) < ncols:
                    r.append("")
                rows.append(r[:ncols])
                i += 1
            # Compute proportional p{} widths so wide tables never overflow
            usable = 6.75  # inches
            col_w = max(0.38, round((usable - 0.12 * ncols) / ncols, 2))
            if ncols <= 5:
                spec = "".join([f"p{{{col_w:.2f}in}}" for _ in range(ncols)])
                fs = r"\footnotesize"
            elif ncols <= 8:
                spec = "".join([f"p{{{col_w:.2f}in}}" for _ in range(ncols)])
                fs = r"\scriptsize"
            else:
                col_w = round((usable - 0.08 * ncols) / ncols, 2)
                spec = "@{\\hspace{2pt}}" + "@{\\hspace{3pt}}".join([f"p{{{col_w:.2f}in}}" for _ in range(ncols)]) + "@{\\hspace{2pt}}"
                fs = r"\tiny"
            out.append(r"{" + fs)
            out.append(r"\begin{longtable}{" + spec + "}")
            out.append(r"\toprule")
            out.append(" & ".join(r"\textbf{" + inline_md_to_tex(c) + "}" for c in hdr) + r" \\")
            out.append(r"\midrule\endhead")
            for r in rows:
                out.append(" & ".join(inline_md_to_tex(c) for c in r) + r" \\")
            out.append(r"\bottomrule")
            out.append(r"\end{longtable}")
            out.append("}")
            continue

        if stripped.startswith("# "):
            close_lists()
            out.append(r"\section{" + inline_md_to_tex(stripped[2:].strip()) + "}")
        elif stripped.startswith("## "):
            close_lists()
            out.append(r"\subsection{" + inline_md_to_tex(stripped[3:].strip()) + "}")
        elif stripped.startswith("### "):
            close_lists()
            out.append(r"\subsubsection{" + inline_md_to_tex(stripped[4:].strip()) + "}")
        elif stripped.startswith("> "):
            close_lists()
            out.append(r"\begin{quote}\small " + inline_md_to_tex(stripped[2:].strip()) + r"\end{quote}")
        elif re.match(r"^[-*]\s+", stripped):
            if in_ol:
                out.append(r"\end{enumerate}")
                in_ol = False
            if not in_ul:
                out.append(r"\begin{itemize}")
                in_ul = True
            out.append(r"\item " + inline_md_to_tex(re.sub(r"^[-*]\s+", "", stripped)))
        elif re.match(r"^\d+\.\s+", stripped):
            if in_ul:
                out.append(r"\end{itemize}")
                in_ul = False
            if not in_ol:
                out.append(r"\begin{enumerate}")
                in_ol = True
            out.append(r"\item " + inline_md_to_tex(re.sub(r"^\d+\.\s+", "", stripped)))
        else:
            close_lists()
            out.append(inline_md_to_tex(stripped))
        i += 1

    close_lists()
    return "\n".join(out)


def compile_packet(out_name: str, main_title: str, subtitle: str, short_hdr: str, md_paths: list[pathlib.Path]) -> pathlib.Path:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    header = (
        PREAMBLE.replace("__PDF_TITLE__", tex_escape(main_title))
        .replace("__SHORT_HEADER__", tex_escape(short_hdr))
        .replace("__MAIN_TITLE__", tex_escape(main_title))
        .replace("__SUBTITLE__", tex_escape(subtitle))
    )
    bodies = [md_to_latex_body(p.read_text(encoding="utf-8")) for p in md_paths if p.exists()]
    tex_src = header + "\n\\clearpage\n".join(bodies) + "\n\\end{document}\n"

    tex_path = OUT_DIR / f"{out_name}.tex"
    tex_path.write_bytes(tex_src.replace("\r\n", "\n").encode("utf-8"))

    with tempfile.TemporaryDirectory(prefix="chem312_m_pdf_") as td:
        tmp_dir = pathlib.Path(td)
        local_tex = tmp_dir / f"{out_name}.tex"
        local_tex.write_bytes(tex_path.read_bytes())
        for pass_num in (1, 2):
            res = subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", local_tex.name],
                cwd=str(tmp_dir),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            if res.returncode != 0:
                print(f"PDFLATEX FAILED ({out_name}, pass {pass_num}):")
                print(res.stdout[-1500:])
                raise RuntimeError(f"pdflatex failed for {out_name}")
        pdf_out = OUT_DIR / f"{out_name}.pdf"
        shutil.copy2(tmp_dir / f"{out_name}.pdf", pdf_out)
        print(f"OK: {pdf_out.name} ({pdf_out.stat().st_size:,} B)")
        return pdf_out


def main() -> int:
    targets = set(sys.argv[1:]) if len(sys.argv) > 1 else {"M1", "M2"}
    if "M1" in targets:
        compile_packet(
            "TEAM_99_M1_Student_Submission",
            "Milestone 1 (M1): Literature Gap, Microscale Safety & Conformer Ensemble",
            "Allyl Formate (prop-2-en-1-yl formate, C4H6O2) — W03 G0-G5 PASS (TEAM_99_W03_9cbc72b0.zip)",
            "Milestone 1 (M1)",
            [
                ROOT / "seat1_lit_gvpt2" / "M1_Lit_Stoichiometry_Safety.md",
                ROOT / "seat2_geom_dimer" / "M1_Conformer_Boltzmann_and_Dipole_Report.md",
                ROOT / "lead" / "w03_g0_g5_receipt" / "TEAM_99_W03_FEEDBACK.md",
            ],
        )
    if "M2" in targets:
        compile_packet(
            "TEAM_99_M2_Student_Submission",
            "Milestone 2 (M2): Isotopologue Plan, Harmonic IR & Synthetic Purity/ATR CLI Audit",
            "Allyl Formate & Formyl-d1 (DCOOCH2CH=CH2) — W07 G0-G5 PASS",
            "Milestone 2 (M2)",
            [
                ROOT / "seat1_lit_gvpt2" / "M2_Isotopologue_and_CLI_Audit.md",
                ROOT / "seat3_spec_nas" / "M2_Harmonic_IR_and_ATR_Comparison.md",
                ROOT / "seat1_lit_gvpt2" / "m2_kraitchman_re_check.md",
            ],
        )
    if "M3" in targets:
        compile_packet(
            "TEAM_99_M3_Student_Submission",
            "Milestone 3 (M3): 6-Shard Barone GVPT2, 1:1 H2O/CO2 BSSE Dimers & W10 NAS Profile",
            "Allyl Formate Monomer, H2O & CO2 Complexes, and Acid-Shuttle NAS — W07/W11-H2O PASS; W10 G3 PASS (UX-82) & W11-CO2 G1/G3 PASS (UX-83)",
            "Milestone 3 (M3)",
            [
                ROOT / "seat1_lit_gvpt2" / "M3_GVPT2_Anharmonic_Report.md",
                ROOT / "seat2_geom_dimer" / "M3_Dimer_BSSE_and_Titration_Report.md",
                ROOT / "seat2_geom_dimer" / "M3_CO2_Dimer_BSSE_Report.md",
                ROOT / "seat3_spec_nas" / "M3_W10_NAS_Reaction_Profile_Report.md",
            ],
        )
    if "M4" in targets:
        compile_packet(
            "TEAM_99_M4_Student_Submission",
            "Milestone 4 (M4): 8-18 GHz Pickett SPCAT Prediction, Colloquium Poster & Zenodo SI",
            "Allyl Formate TTU CP-FTMW Blind-Search Package — W13 G0-G5 PASS",
            "Milestone 4 (M4)",
            [
                ROOT / "seat3_spec_nas" / "M4_SPCAT_8_18GHz_Prediction_Report.md",
                ROOT / "seat1_lit_gvpt2" / "M4_Colloquium_Poster_and_NAS_Synthesis.md",
                ROOT / "lead" / "w13_g0_g5_receipt" / "TEAM_99_W13_FEEDBACK.md",
            ],
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
