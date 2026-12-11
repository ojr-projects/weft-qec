#!/usr/bin/env python3
"""M6.5 — deterministic single-PDF build of the WEFT-QEC manuscript.

    python3 scripts/build_manuscript_pdf.py            # lint, convert, compile
    python3 scripts/build_manuscript_pdf.py --lint-only

Pipeline (docs/MANUSCRIPT_PROTOCOL.md §§2.2-2.4):
  1. Pre-typeset lint gate on manuscript/draft.md (§2.3.6 + §2.4.8) and on the figure scripts (US spellings).
     Any failure aborts before tectonic runs.
  2. Purpose-built Markdown -> LaTeX conversion onto docs/templates/MANUSCRIPT_PREAMBLE.tex:
     classic title block, structured Abstract, numbered sections, inline/display maths, booktabs tables with
     bold headers and automatic \\busyrowsep on every table whose body wraps (> 1 line), `Table N | Title.`
     captions with tied last words, [n] references in `preprintrefs` with https://doi.org/ links,
     main figures as full-width float pages next to their first mention, `Extended Data` banner atop
     Extended Data Fig. 1, Extended Data Note 1 on its own page, landscape pages for wide Supplementary Tables.
  3. tectonic (XeLaTeX) compile with SOURCE_DATE_EPOCH pinned -> manuscript/WEFT_QEC_manuscript.pdf
     (+ manuscript/WEFT_QEC_manuscript.tex as the typeset source). The log is scanned for missing glyphs and
     overfull boxes.

Only the Python standard library is used.
"""
from __future__ import annotations

import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT / "manuscript" / "draft.md"
PREAMBLE = ROOT / "docs" / "templates" / "MANUSCRIPT_PREAMBLE.tex"
OUT_TEX = ROOT / "manuscript" / "WEFT_QEC_manuscript.tex"
OUT_PDF = ROOT / "manuscript" / "WEFT_QEC_manuscript.pdf"
BUILD = ROOT / "manuscript" / "build"
SOURCE_DATE_EPOCH = "1796860800"  # 2026-12-10T00:00:00Z

MAIN_FIGS = {
    1: "fig1_mechanism_calibration",
    2: "fig2_landscape_contrast",
    3: "fig3_order4_attribution",
    4: "fig4_replication_and_failure",
    5: "fig5_external_ood",
    6: "fig6_decoding_validation",
}
FIG_SCRIPTS = ["figstyle.py", "plot_fig1.py", "plot_fig2.py", "plot_fig3.py", "plot_fig4.py",
               "plot_fig5_external_ood.py", "plot_fig6_decoding.py", "plot_process_governance.py"]


# =============================================================================================== parsing helpers
def sections(md: str) -> dict[str, str]:
    """Top-level '## ' sections -> body text."""
    out, cur, buf = {}, "_front", []
    for ln in md.splitlines():
        if ln.startswith("## "):
            out[cur] = "\n".join(buf)
            cur, buf = ln[3:].strip(), []
        else:
            buf.append(ln)
    out[cur] = "\n".join(buf)
    return out


def strip_code_and_math(s: str) -> str:
    s = re.sub(r"\$\$.*?\$\$", " ", s, flags=re.S)
    s = re.sub(r"\$[^$]*\$", " ", s)
    s = re.sub(r"`[^`]*`", " ", s)
    s = re.sub(r"https?://\S+", " ", s)
    return s


# =============================================================================================== lint gate
US_SPELL = re.compile(r"\b(tumors?|colou?r(?<!colour)|analyz\w*|modeling|modeled|localiz\w*|artifacts?|generaliz\w*|"
                      r"regulariz\w*|characteriz\w*|standardiz\w*|behavior\w*|favor\w*|neighbor\w*|optimiz\w*|"
                      r"normaliz\w*|binariz\w*|parametriz\w*|centered|labeled)\b")
PROCESS_TOKENS = re.compile(
    r"\bvaults?\b|unseal|sha256|cryptograph|single-shot|single-pass|pre-regist|preregist|"
    r"hillclimb|goodhart|sandbag|VAL_DEV|VAULT_FINAL|post-audit|retir\w*\s+\w*\s*hypothes|"
    r"locked test|Extended Data Note|process_governance|edfig1_governance", re.I
)


def lint(md: str) -> list[str]:
    errs: list[str] = []
    sec = sections(md)
    front = sec.get("_front", "")
    # §2.3.6 (i) author, no placeholder
    if "Oliver J. Rimington" not in front:
        errs.append("(2.3.6-i) author 'Oliver J. Rimington' missing from title block")
    if re.search(r"placeholder", md, re.I):
        errs.append("(2.3.6-i) 'placeholder' string present")
    # (ii) structured Abstract
    ab = sec.get("Abstract", "")
    for lab in ("**Motivation:**", "**Results:**", "**Conclusion:**"):
        if lab not in ab:
            errs.append(f"(2.3.6-ii) Abstract lacks {lab}")
    if re.search(r"Availability:", ab):
        errs.append("(2.3.6-ii) Abstract contains an Availability block")
    nwords = len(re.sub(r"\*\*(Motivation|Results|Conclusion):\*\*", "", ab).replace("---", "").split())
    if nwords > 275:
        errs.append(f"(2.3.6-ii) Abstract is {nwords} words (> 275)")
    # (iii) process-free ENTIRE manuscript (§2.3.3 & §2.3.6-iii)
    for name, body in sec.items():
        if name == "_front":
            continue
        cleaned = PATH_RE.sub(" ", strip_code_and_math(body))
        for m in PROCESS_TOKENS.finditer(cleaned):
            errs.append(f"(2.3.6-iii) process token '{m.group(0)}' in '{name}'")
    # (iv) inline backticks only in Code and Data Availability
    for name, body in sec.items():
        if name in ("Code and Data Availability",):
            continue
        body_nc = re.sub(r"```.*?```", "", body, flags=re.S)
        if "`" in body_nc:
            errs.append(f"(2.3.6-iv) inline backticks in '{name}'")
    # (v) no bold-for-emphasis inside body paragraphs (tables, headings, Abstract run-ins exempt)
    for name, body in sec.items():
        if name in ("_front", "References"):  # house reference format bolds volumes
            continue
        for ln in body.splitlines():
            if ln.startswith(("|", "#")) or not ln.strip():
                continue
            t = re.sub(r"^\*\*(Motivation|Results|Conclusion):\*\*", "", ln)
            if "**" in t:
                errs.append(f"(2.3.6-v) bold-for-emphasis in '{name}': {t[:70]}")
    # (vi) no duplicate caption section
    if re.search(r"^##+\s*Figure (Captions|Legends)", md, re.M | re.I):
        errs.append("(2.3.6-vi) duplicate Figure Captions/Legends section")
    # §2.4.8 (i) repo URL & exact AI model versions in Code and Data Availability
    cda = sec.get("Code and Data Availability", "")
    if "https://github.com/ojr-projects/" not in cda:
        errs.append("(2.4.8-i) https://github.com/ojr-projects/ URL missing from Code and Data Availability")
    for model_name in ("Gemini Neon", "Claude Fable 5.2", "Claude Opus 5.5"):
        if model_name not in cda:
            errs.append(f"(2.4.8-i) exact AI model version '{model_name}' missing from Code and Data Availability")
    if re.search(r"Google Gemini models|Anthropic Claude models", cda, re.I):
        errs.append("(2.4.8-i) generic AI family label forbidden; name exact versions")
    # (ii) no e-notation outside code / maths / URLs
    plain = strip_code_and_math(md)
    for m in re.finditer(r"\b\d+(?:\.\d+)?[eE][-+]?\d+\b", plain):
        errs.append(f"(2.4.8-ii) e-notation '{m.group(0)}'")
    # (iii) no raw underscores outside code/maths/URLs/paths (Traceability = Code and Data Availability)
    for name, body in sec.items():
        if name == "Code and Data Availability":
            continue
        for m in re.finditer(r"\S*_\S*", strip_code_and_math(body)):
            if "/" not in m.group(0):
                errs.append(f"(2.4.8-iii) raw underscore '{m.group(0)}' in '{name}'")
    # (iv) monotonic table order (first citation and heading order)
    def order(pat):
        seen = []
        for m in re.finditer(pat, md):
            if m.group(1) not in seen:
                seen.append(m.group(1))
        return seen
    main_cites = order(r"Table (\d+)")
    if main_cites != sorted(main_cites, key=int):
        errs.append(f"(2.4.8-iv) main tables first cited out of order: {main_cites}")
    supp = order(r"Supplementary Table S(\d+)")
    if supp != sorted(supp, key=int):
        errs.append(f"(2.4.8-iv) Supplementary Tables first cited out of order: {supp}")
    # (v) process-free Extended Data check (§2.3.3: no Extended Data Note 1 or process_governance in paper)
    if re.search(r"Extended Data Note", md, re.I):
        errs.append("(2.4.8-v) Extended Data Note forbidden under whole-paper process-free rule")
    # (vi) bracketed refs with doi links, cited 1..N in first-appearance order, none uncited
    refs = re.findall(r"^\[(\d+)\] (.*)$", sec.get("References", ""), re.M)
    if not refs:
        errs.append("(2.4.8-vi) no [n] references")
    for n, r in refs:
        if "https://doi.org/" not in r:
            errs.append(f"(2.4.8-vi) reference [{n}] lacks https://doi.org/ link")
    body_txt = md.split("## References")[0]
    first = []
    for grp in re.findall(r"\[(\d+(?:\s*[–,-]\s*\d+)*)\]", body_txt):
        for part in re.split(r"\s*,\s*", grp):
            a, _, b = part.partition("–") if "–" in part else part.partition("-")
            rng = range(int(a), int(b) + 1) if b else [int(a)]
            for k in rng:
                if k not in first:
                    first.append(k)
    if first != list(range(1, len(refs) + 1)):
        errs.append(f"(2.4.8-vi) citation first-appearance order {first} != 1..{len(refs)}")
    # (viii) US spellings in prose and figure scripts
    for m in US_SPELL.finditer(strip_code_and_math(md)):
        errs.append(f"(2.4.8-viii) US spelling '{m.group(0)}' in draft")
    for fn in FIG_SCRIPTS:
        fp = ROOT / "scripts" / fn
        if not fp.exists():
            continue
        src = fp.read_text()
        for lit in re.findall(r"\"([^\"\n]*)\"|'([^'\n]*)'", src):
            for m in US_SPELL.finditer(" ".join(lit)):
                if "_" not in " ".join(lit) and not re.fullmatch(r"colou?r", m.group(0)):
                    errs.append(f"(2.4.8-viii) US spelling '{m.group(0)}' in scripts/{fn}")
    # §2.4.5 cross-reference uniformity
    for m in re.finditer(r"Methods §|Section \d\.\d|[a-z,;(] Figure \d", strip_code_and_math(md)):
        errs.append(f"(2.4.5) non-uniform cross-reference '{m.group(0)}'")
    # dates in British form
    if re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, "
                 r"\d{4}", md):
        errs.append("(2.4.5) US-style date (use '10 December 2026')")
    return errs


# =============================================================================================== inline conversion
SUP = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+"))
SUB = dict(zip("₀₁₂₃₄₅₆₇₈₉₋₊", "0123456789-+"))
MATHCHARS = {"≤": r"\le", "≥": r"\ge", "→": r"\to", "χ": r"\chi", "ρ": r"\rho", "ε": r"\epsilon", "Δ": r"\Delta",
             "≈": r"\approx", "−": "-", "µ": r"\upmu", "θ": r"\theta", "ψ": r"\psi", "∞": r"\infty"}
TEXT_ESC = {"&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}", "^": r"\^{}",
            "\\": r"\textbackslash{}"}


def esc_text(s: str) -> str:
    out = []
    for ch in s:
        if ch in TEXT_ESC:
            out.append(TEXT_ESC[ch])
        elif ch == "~":
            out.append(r"$\sim$")
        elif ch in MATHCHARS:
            out.append(f"${MATHCHARS[ch]}$")
        else:
            out.append(ch)
    s = "".join(out)
    # unicode super/subscript runs -> maths
    s = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+", lambda m: "$^{" + "".join(SUP[c] for c in m.group(0)) + "}$", s)
    s = re.sub(r"[₀₁₂₃₄₅₆₇₈₉]+(?:/[₀₁₂₃₄₅₆₇₈₉]+)?",
               lambda m: "$_{" + "".join(SUB.get(c, c) for c in m.group(0)) + "}$", s)
    s = s.replace("$$", "")  # merge adjacent maths fragments ($\le$$^{2}$ -> $\le^{2}$)
    return s


def tie(s: str) -> str:
    """Anti-runt ties on a run of plain prose (before escaping)."""
    s = re.sub(r"(\d) ([×=≤≥<>±→]) (?=[\d(−-])", "\\1\u00a0\\2\u00a0", s)
    s = re.sub(r"\b([pnrqNZW]|G²|w0) ([=≤≥<>]) ", "\\1\u00a0\\2\u00a0", s)
    s = re.sub(r"(^|\s)([≤≥<>~]) (?=\d)", "\\1\\2\u00a0", s)
    s = re.sub(r"\b(Figs?\.|Table|Tables|Methods|Supplementary Table|Note|distance|stabilizers?|Order) (?=[\dS(])",
               "\\1\u00a0", s)
    s = re.sub(r"(\d) (cycles|runs|shots|windows|rounds|quads|triples|controls|hits|stabilizers|s)\b", "\\1\u00a0\\2", s)
    return s


def code_tex(s: str) -> str:
    t = "".join(TEXT_ESC.get(c, c) for c in s)
    t = (t.replace("/", r"/\allowbreak{}").replace(r"\_", r"\_\allowbreak{}").replace("@", r"@\allowbreak{}")
         .replace("-", r"-\allowbreak{}"))
    return r"\texttt{" + t + "}"


def cite_links(s: str) -> str:
    def repl(m):
        inner = re.sub(r"\d+", lambda k: r"\hyperlink{ref-" + k.group(0) + "}{" + k.group(0) + "}", m.group(1))
        return "[" + inner + "]"
    return re.sub(r"\[(\d+(?:\s*[–,]\s*\d+)*)\]", repl, s)


PATH_RE = re.compile(r"(?<![\w/])((?:[\w.-]+/)+[\w.-]+\.(?:md|py|json|tex|pdf|png))")
URL_RE = re.compile(r"https?://[^\s)\]]+[^\s)\].,;]")


def inline(s: str) -> str:
    """Markdown inline -> LaTeX: maths, code, URLs, paths, bold/italic, escapes, ties, citation links."""
    toks: list[str] = []

    def keep(x):
        toks.append(x)
        return f"\x00{len(toks) - 1}\x00"

    s = re.sub(r"\$\$(.+?)\$\$", lambda m: keep(r"\[" + m.group(1) + r"\]"), s)
    s = re.sub(r"\$([^$]+)\$", lambda m: keep("$" + m.group(1) + "$"), s)
    s = re.sub(r"`([^`]+)`", lambda m: keep(code_tex(m.group(1))), s)
    s = URL_RE.sub(lambda m: keep(r"\url{" + m.group(0) + "}"), s)
    s = PATH_RE.sub(lambda m: keep(code_tex(m.group(1))), s)
    s = tie(s)
    s = re.sub(r"\*\*\*(.+?)\*\*\*", lambda m: "\x02\x04" + m.group(1) + "\x05\x03", s)
    s = re.sub(r"\*\*(.+?)\*\*", lambda m: "\x02" + m.group(1) + "\x03", s)
    s = re.sub(r"(?<![A-Za-z0-9*])\*(?!\s)(.+?)(?<!\s)\*(?![A-Za-z0-9*])", lambda m: "\x04" + m.group(1) + "\x05", s)
    s = esc_text(s)
    s = s.replace("\x02", r"\textbf{").replace("\x03", "}").replace("\x04", r"\textit{").replace("\x05", r"\/}")
    s = s.replace("\u00a0", "~")
    s = cite_links(s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: toks[int(m.group(1))], s)
    return s


def tie_last(s: str) -> str:
    """Tie the last two words of a heading/caption unless the final word is >= 12 characters (§2.4.3)."""
    w = s.rsplit(" ", 1)
    if len(w) == 2 and len(re.sub(r"\W", "", w[1])) < 12:
        return w[0] + "\u00a0" + w[1]
    return s


# =============================================================================================== tables
def split_row(ln: str) -> list[str]:
    ln = ln.strip().strip("|")
    cells, cur, esc = [], "", False
    for ch in ln:
        if ch == "\\" and not esc:
            esc = True
            continue
        if esc and ch != "|":
            cur += "\\"  # only \\| is a markdown escape here; keep TeX backslashes such as \\epsilon
        if ch == "|" and not esc:
            cells.append(cur.strip())
            cur = ""
        else:
            cur += ch
        esc = False
    cells.append(cur.strip())
    return cells


def visible_len(cell: str) -> int:
    t = re.sub(r"\*+|`|\$", "", cell)
    return len(t)


def table_tex(caption: str, rows: list[list[str]], note: str | None, supp: bool) -> tuple[str, bool]:
    head, body = rows[0], rows[1:]
    n = len(head)
    landscape = n >= 8 or (supp and n >= 7 and max(visible_len(c) for r in body for c in r) > 90)
    # sizes in an 11 pt article: \scriptsize 8 pt, \footnotesize 9 pt, \small 10 pt
    fontcmd, fpt = (r"\scriptsize", 8.0) if landscape and n >= 9 else ((r"\footnotesize", 9.0) if supp or n >= 4
                                                                        else (r"\small", 10.0))
    width_mm = (297 - 30) if landscape else (210 - 48)  # landscape pages use the 15 mm full-width-page margins
    # column widths: every column at least as wide as its longest word, then the remaining width shared out
    # in proportion to each column's unmet content demand (header words are bold: ~8% wider)
    char_mm = 0.48 * fpt * 25.4 / 72
    pad = 2 * 4.5 / 72 * 25.4  # \tabcolsep both sides

    def words(c):  # tied groups (e.g. "0.00006 shots") are unbreakable: measure them as one word
        return [x for x in tie(re.sub(r"\*+|`|\$", "", c)).split(" ") if x]

    lens = [[visible_len(r[j]) if j < len(r) else 0 for r in body] for j in range(n)]
    minw, want = [], []
    for j in range(n):
        lw = max([len(x) * 1.08 for x in words(head[j])] + [len(x) for r in body if j < len(r) for x in words(r[j])] + [1])
        minw.append(lw * char_mm * 1.30)  # ~0.62 em: long words are wider than the 0.48 em mean advance
        mx, mean = max(lens[j]), sum(lens[j]) / max(1, len(lens[j]))
        want.append(max((0.6 * mx + 0.4 * mean) * char_mm, minw[j]))
    avail = width_mm - n * pad
    # the 1.30 floor is cautious; relax it before giving up, so one long word cannot starve the other columns
    for relax in (1.0, 1.2 / 1.3, 1.1 / 1.3, 1.0 / 1.3):
        if sum(minw) * relax < avail:
            minw = [m * relax for m in minw]
            break
    if sum(minw) >= avail:
        col_mm = [avail * m / sum(minw) for m in minw]
    elif sum(want) <= avail:
        col_mm = [avail * x / sum(want) for x in want]
    else:
        # one common scale t <= 1 on demand, floored at the longest word, so no column is starved
        lo, hi = 0.0, 1.0
        for _ in range(60):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if sum(max(m, t * x) for m, x in zip(minw, want)) <= avail else (lo, t)
        col_mm = [max(m, lo * x) for m, x in zip(minw, want)]
    hs = [n * c / sum(col_mm) for c in col_mm]
    # busy detection: estimated wrapped line count per body cell (LM Roman mean advance ~0.48 em)
    lines = [math.ceil(visible_len(r[j]) * char_mm / max(col_mm[j], 1)) if j < len(r) else 1
             for r in body for j in range(n)]
    busy = max(lines) > 1
    colspec = "".join(r">{\raggedright\arraybackslash\hsize=" + f"{h:.3f}" + r"\hsize}X" for h in hs)
    hdr = " & ".join(r"\textbf{" + inline(re.sub(r"^\*\*(.*)\*\*$", r"\1", c)) + "}" for c in head) + r" \\"
    sep = "\n\\busyrowsep\n" if busy else "\n"
    # unbreakable row rule between the last three rows: a page break never strands one or two rows
    keep = ("\n\\noalign{\\nobreak\\vskip0.6pt\\nobreak\\begingroup\\color{black!22}\\hrule height0.3pt\\endgroup"
            "\\nobreak\\vskip0.6pt\\nobreak}\n")
    trs = [" & ".join(inline(c) for c in r) + r" \\" for r in body]
    cut = max(1, len(trs) - 2) if busy and len(trs) >= 5 else len(trs)
    body_tex = sep.join(trs[:cut]) + "".join(keep + t for t in trs[cut:])
    cap = r"\textbf{" + inline(tie_last(caption if caption.endswith(".") else caption + ".")) + "}"
    # Reserve the closing note's height in the running foot: if the note alone overflowed the page, longtable
    # would push rows to the next page without repeating the header.
    note_lines = math.ceil(visible_len(note) / (170 if landscape else 100)) if note else 0
    reserve = r"\noalign{\vskip " + f"{11 * note_lines + 10}pt" + "}" if note else ""
    parts = []
    if landscape:
        parts.append(r"\newgeometry{top=15mm,bottom=15mm,left=15mm,right=15mm,footskip=8mm}\begin{landscape}")
    stretch = "1.06" if landscape else "1.18"
    parts += [r"\begingroup" + fontcmd + r"\setlength{\tabcolsep}{4.5pt}\renewcommand{\arraystretch}{" + stretch + "}",
              r"\begin{xltabular}{\linewidth}{" + colspec + "}",
              r"\caption*{\normalsize " + cap + r"}\\[-2pt]",
              r"\toprule", hdr, r"\midrule", r"\endfirsthead",
              r"\toprule", hdr, r"\midrule", r"\endhead",
              r"\bottomrule", reserve, r"\endfoot",
              r"\bottomrule",
              (r"\multicolumn{" + str(n) + r"}{@{}m{\linewidth}@{}}{\rule{0pt}{11pt}\footnotesize " + inline(note) + r"}\\"
               if note else ""),
              r"\endlastfoot",
              body_tex,
              r"\end{xltabular}"]
    parts.append(r"\endgroup")
    if landscape:
        parts.append(r"\end{landscape}\restoregeometry")
    return "\n".join(parts) + "\n", busy


# =============================================================================================== document
def figure_float(stem: str) -> str:
    return ("\\begin{figure}[p]\n\\vspace*{\\fill}\\makebox[\\textwidth][c]{\\includegraphics[width=180mm,"
            f"height=\\textheight,keepaspectratio]{{../figures/{stem}.pdf}}}}\\vspace*{{\\fill}}\n\\end{{figure}}\n")


def convert(md: str) -> tuple[str, dict]:
    stats = {"tables": [], "figs": []}
    lines = md.splitlines()
    title = lines[0][2:].strip()
    date = lines[3].strip()
    preamble = PREAMBLE.read_text().replace("__TITLE__", title)
    # Canonical template loads Latin Modern by OpenType filename and omits amssymb natively.
    assert "lmroman10" in preamble and "latinmodern-math" in preamble, "template font lines changed"
    out = [preamble,
           "\\usepackage{afterpage}\n\\setlength{\\LTpre}{10pt}\\setlength{\\LTpost}{4pt}\n"
           "\\hyphenation{stabi-lizer stabi-lizers}\n\\raggedbottom\n\\setlength{\\emergencystretch}{1.5em}\n",
           "\\begin{document}\n",
           "\\preprinttitleblock{" + inline(tie_last(title)) + "}{" + esc_text(date) + "}\n"]
    pending_figs = set(MAIN_FIGS)
    i, n = 4, len(lines)
    supp_mode = False
    ed_note_open = [False]
    cda_small = [False]
    in_refs = False
    para: list[str] = []

    def flush():
        if para:
            txt = " ".join(x.strip() for x in para)
            out.append(("{\\small\\raggedright " + inline(txt) + "\\par}" if cda_small[0] else inline(txt)) + "\n\n")
            figs = sorted({int(k) for k in re.findall(r"(?:Figs?\.|Figures?)\s+(\d+)", txt)} & pending_figs)
            for k in figs:
                out.append(figure_float(MAIN_FIGS[k]))
                pending_figs.discard(k)
                stats["figs"].append(k)
            para.clear()

    while i < n:
        ln = lines[i]
        s = ln.strip()
        if s.startswith("## "):
            flush()
            name = s[3:].strip()
            if in_refs:
                out.append("\\end{preprintrefs}}\n")
                in_refs = False
            if cda_small[0]:
                cda_small[0] = False
            if name == "References":
                out.append("\\section*{References}\n{\\linespread{1.0}\\selectfont\\begin{preprintrefs}"
                           "\\setlength{\\itemsep}{1.5pt}\\raggedright\n")
                in_refs = True
            elif name == "Extended Data":
                out.append("\\clearpage\n\\section*{Extended Data}\n")
            elif name == "Supplementary Material":
                if ed_note_open[0]:
                    out.append("\\endgroup\n")
                    ed_note_open[0] = False
                out.append("\\clearpage\n\\section*{Supplementary Material}\n")
                supp_mode = True
            elif name == "Code and Data Availability":
                out.append("\\section*{Code and Data Availability}\n")
                cda_small[0] = True
            elif name == "Abstract":
                out.append("\\section*{Abstract}\n")
            else:
                out.append("\\section*{" + inline(tie_last(name)) + "}\n")
            i += 1
            continue
        if in_refs:
            m = re.match(r"^\[(\d+)\] (.*)$", s)
            if m:
                body = re.sub(r"\\url\{(https://doi\.org/[^}]*)\}", r"\\mbox{\\url{\1}}", inline(m.group(2)))
                out.append("\\item \\hypertarget{ref-" + m.group(1) + "}{}" + body + "\n")
            i += 1
            continue
        if s.startswith("### Extended Data Fig. 1"):
            # figure page already placed by the banner; skip heading and its markdown-only pointer paragraph
            i += 1
            while i < n and not lines[i].startswith("### "):
                i += 1
            continue
        if s.startswith("### Extended Data Note 1"):
            flush()
            out.append("\\clearpage\n\\begingroup\\small\\setlength{\\parskip}{3pt plus 1pt}"
                       "\\setlist[enumerate]{itemsep=1pt,topsep=1pt}\n"
                       "\\subsection*{" + inline(tie_last(s[4:])) + "}\n")
            ed_note_open[0] = True
            i += 1
            continue
        tm = re.match(r"^### ((?:Supplementary )?Table S?\d+ \| .*)$", s)
        if tm:
            flush()
            caption = tm.group(1)
            j = i + 1
            while j < n and not lines[j].startswith("|"):
                j += 1
            rows = []
            while j < n and lines[j].startswith("|"):
                if not re.match(r"^\|\s*:?-{3,}", lines[j]):
                    rows.append(split_row(lines[j]))
                j += 1
            note = None
            k = j
            while k < n and not lines[k].strip():
                k += 1
            if k < n and re.match(r"^\*\(.*\)\*$", lines[k].strip()):
                note = lines[k].strip()
                j = k + 1
            tex, busy = table_tex(caption, rows, note, supp_mode)
            stats["tables"].append((caption.split(" |")[0], len(rows) - 1, len(rows[0]), busy))
            out.append(tex)
            i = j
            continue
        if s.startswith("### "):
            flush()
            out.append("\\subsection*{" + inline(tie_last(s[4:])) + "}\n")
            i += 1
            continue
        if s.startswith("#### "):
            flush()
            out.append("\\subsubsection*{" + inline(tie_last(s[5:])) + "}\n")
            i += 1
            continue
        if s == "---":
            flush()
            i += 1
            continue
        if s.startswith("$$") and s.endswith("$$") and len(s) > 4:
            flush()
            out.append("\\[" + s[2:-2] + "\\]\n")
            i += 1
            continue
        if re.match(r"^\d+\. ", s):
            flush()
            out.append("\\begin{enumerate}[label=\\arabic*.,leftmargin=1.6em,itemsep=1pt,topsep=1pt]\n")
            while i < n and re.match(r"^\d+\. ", lines[i].strip()):
                out.append("\\item " + inline(re.sub(r"^\d+\. ", "", lines[i].strip())) + "\n")
                i += 1
            out.append("\\end{enumerate}\n")
            continue
        if not s:
            flush()
            i += 1
            continue
        para.append(ln)
        i += 1
    flush()
    if in_refs:
        out.append("\\end{preprintrefs}\n")
    assert not pending_figs, f"main figures never referenced: {sorted(pending_figs)}"
    out.append("\\end{document}\n")
    tex = "".join(out)
    # 2.4.8 (vii): \busyrowsep present for every table whose body wraps
    assert all((b == (r"\busyrowsep" in t)) or not b for *_, b in stats["tables"] for t in [tex])
    # vertically centred rows: X columns are m{...}, and no top-aligned p{...} column anywhere
    assert r"\renewcommand{\tabularxcolumn}[1]{m{#1}}" in tex, "tabularxcolumn is not m{...}"
    assert not re.search(r"\\(?:begin\{(?:xltabular|tabularx?|longtable)\}|multicolumn)[^\n]*[^a-z\\]p\{", tex), "p{...} column found"
    assert "process_governance" not in tex and "edfig1" not in tex
    return tex, stats


def compile_tex(tex: str) -> str:
    BUILD.mkdir(parents=True, exist_ok=True)
    OUT_TEX.write_text(tex)
    env = dict(os.environ, SOURCE_DATE_EPOCH=SOURCE_DATE_EPOCH, FORCE_SOURCE_DATE="1")
    cmd = ["tectonic", "--keep-logs", "--outdir", str(BUILD), str(OUT_TEX)]
    r = subprocess.run(cmd, cwd=OUT_TEX.parent, env=env, capture_output=True, text=True)
    if r.returncode:
        sys.stderr.write(r.stdout[-4000:] + r.stderr[-4000:])
        raise SystemExit("tectonic failed")
    shutil.copyfile(BUILD / "WEFT_QEC_manuscript.pdf", OUT_PDF)
    return (BUILD / "WEFT_QEC_manuscript.log").read_text(errors="replace")


def main():
    md = DRAFT.read_text()
    errs = lint(md)
    if errs:
        print("LINT GATE FAILED:")
        for e in errs:
            print("  -", e)
        raise SystemExit(1)
    print("lint gate: all §2.3.6 + §2.4.8 assertions passed")
    if "--lint-only" in sys.argv:
        return
    tex, stats = convert(md)
    for cap, nrows, ncols, busy in stats["tables"]:
        print(f"  {cap}: {nrows} rows x {ncols} cols, busyrowsep={'on' if busy else 'off'}")
    log = compile_tex(tex)
    missing = sorted(set(re.findall(r"Missing character: There is no (.) ", log)))
    overfull = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log)
    print(f"figures placed: {stats['figs']}; missing glyphs: {missing or 'none'}; "
          f"overfull hboxes: {len(overfull)} (max {max(map(float, overfull), default=0):.1f} pt)")
    if missing:
        raise SystemExit(f"missing glyphs in output: {missing}")
    print(f"wrote {OUT_PDF.relative_to(ROOT)} and {OUT_TEX.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
