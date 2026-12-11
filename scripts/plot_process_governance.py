"""Repository Process Diagram — research, audit and split timeline (repository documentation only; NEVER in the paper).

One swim lane (Track 12, WEFT-QEC) on a shared column grid:
  SANDBOX (open climbing on DEV) -> AUDIT 1 (read-only GO gate, 3 passes) -> VAL_DEV (one locked look, AUDIT 2)
  -> VAULT_FINAL (pre-unseal check, one look, then spent; AUDIT 3) -> post-promotion Mode C -> R1-R9 domain-fit
  recovery and the R6 Route A decoding check (901a655 -> 13933e4 -> 98d190e). Deterministic.

Read from committed files and asserted (zero hand-typed counts):
  * every audit pass (header, date, verdict) and every numbered steer (ID, [BLOCKING]/[WORDING], pass that raised it,
    title) from docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md; 6 passes, T12-S1..T12-S18, 0 [WAIVED — O.J.R.] tags;
  * the pre-registered test dots from results/val_dev_audit2_results.json and results/vault_final_audit3_results.json;
  * the two cryptographic lock digests (splits/LOCK_SHA256.txt, splits/LOCK_VAULT_FINAL_SHA256.txt), hashed here;
  * the 44-run tier counts from results/manuscript_plot_cache_raw_diagnostics.json;
  * the separate post-AUDIT 3 external check (Figure 5): pre-registration commit dc05636 must be an ancestor of the
    one-shot run commit 30fb235 and touch only splits/EXTERNAL_OOD_PREREG.md; the run's results JSON names that
    prereg, records 14 runs and no logical-flip file; verify_promotion_integrity.py must still report 21/21 and 0
    sealed-vault filenames.
Transcribed by hand (sources named inline, checked 2026-12-10):
  * sandbox versions, internal-review bug fixes and dates: LAB_NOTEBOOK.md Entries 001-015;
  * investigation arms closed by steers: the steer texts in the audit log (T12-S2, S3, S6, S8) and Entry 004;
  * the steer "kind" classes are the figure author's own reading of each steer title (Claude Opus, M2).
"""
from __future__ import annotations

import hashlib
import re
import subprocess

import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle, Wedge

import figdata as fd
import figstyle as fs
from figstyle import C, ROOT

INK, MUTED, FAINT = C["ink"], C["muted"], C["faint"]
VERM, ORANGE, BLUE, SKY, GREEN, PINK, GREY = "#D55E00", "#E69F00", "#0072B2", "#56B4E9", "#009E73", "#CC79A7", "#8A8A8A"
F_LAB, F_TINY, F_HEAD = 5.4, 5.0, 6.6

# =============================================================================== parse audit log
LOG = ROOT / "docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md"
lines = LOG.read_text(encoding="utf-8").splitlines()
HEAD_RE = re.compile(r"^## Track 12 .*?— `?(AUDIT \d)`?(?:, (Pass \d))?(.*?)— (2026-\d\d-\d\d) — Verdict: \*\*(.+?)\*\*")
STEER_RE = re.compile(r"\[T12-S(\d+)\][` ]*\[(BLOCKING|WORDING)\]`?\s*(?:—\s*)?`?(.*?)(?:\*\*|$)")
passes, steers, cur = [], [], None
for ln in lines:
    m = HEAD_RE.match(ln)
    if m:
        audit, p, extra, date, verdict = m.groups()
        key = {"AUDIT 1": f"A1-{p[-1]}" if p else "A1", "AUDIT 2": "A2",
               "AUDIT 3": "PU" if "pre-unseal" in extra else "A3"}[audit]
        cur = dict(key=key, date=date, verdict=verdict, steers=[])
        passes.append(cur)
        continue
    m = STEER_RE.search(ln)
    if m and cur is not None and (ln.startswith("**[T12-S") or ln.startswith("- **")):
        sid = int(m.group(1))
        steers.append((sid, m.group(2), cur["key"], m.group(3).strip(" .`")))
        cur["steers"].append((sid, m.group(2)))

assert [p["key"] for p in passes] == ["A1-1", "A1-2", "A1-3", "A2", "PU", "A3"], [p["key"] for p in passes]
assert [s[0] for s in steers] == list(range(1, 19)), [s[0] for s in steers]
assert [len(p["steers"]) for p in passes] == [10, 3, 1, 2, 1, 1]
N_BLOCK = sum(t == "BLOCKING" for _, t, _, _ in steers)
assert N_BLOCK == 8 and len(steers) - N_BLOCK == 10
waiver_lines = [ln for ln in lines if "WAIVED" in ln]
assert len(waiver_lines) == 6 and all(ln.startswith("*No `[WAIVED — O.J.R.]` tag was applied") for ln in waiver_lines)
N_WAIVED = 0
NOGO = {p["key"]: ("NO-GO" in p["verdict"] or "does not clear" in p["verdict"]) for p in passes}
assert NOGO == {"A1-1": True, "A1-2": True, "A1-3": False, "A2": True, "PU": False, "A3": False}

# steer kind (figure author's classification of each steer title)
KIND = dict(P=("held-out data & pre-registration", BLUE), S=("statistical inference", SKY),
            K=("controls, baselines & nulls", GREEN), R=("provenance & reproducibility", ORANGE),
            B=("selective or incomplete reporting", PINK), W=("claim wording", GREY))
CLS = dict(zip(range(1, 19), "P K K P S W W W W R R P W B P W R W".split()))
assert len(CLS) == 18

# =============================================================================== confirmatory ledgers
VDH = fd.vd()["preregistered_hypotheses"]
VFH = fd.vf()["preregistered_hypotheses"]


def ledger(h, with_h2):
    dots = [("H1", h["H1_null_calibration"][k]["passed"]) for k in ("d7_o3", "d5_o3", "d7_o4_inflation_bound")]
    if with_h2:
        dots.append(("H2", h["H2_cross_basis_residuals"]["passed"]))
    dots += [("H3", h["H3_r43_separation"][k]["passed"]) for k in ("X_primary", "Z_primary")]
    dots += [("H4", h["H4_class2_and_hotspots"]["class2_top10_failures"] == [])]
    dots += [("H4", h["H4_class2_and_hotspots"]["persistent_hotspots_0_26"][k]["passed"]) for k in ("0", "26")]
    return dots


LED_V, LED_F = ledger(VDH, True), ledger(VFH, False)
assert [d[1] for d in LED_V] == [True, True, True, False, True, True, True, True, True]
assert all(d[1] for d in LED_F) and len(LED_F) == 8
assert VDH["overall_go"] is False and VFH["overall_go"] is True
assert VFH["H2_cross_basis_descriptive_only"]["status"] == "WITHDRAWN_POST_VAL_DEV_DESCRIPTIVE_ONLY"
H2_FINAL_FAILS = sum(fd.vf()["results"]["d7_order3"]["cross_basis"][r]["B1_ClassI"]["weft_within_geom_r"] < 0.9
                     for r in fd.TEST_ROUNDS)
assert H2_FINAL_FAILS == 4


def sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


LOCK1, LOCK2 = sha("splits/LOCK_SHA256.txt")[:8], sha("splits/LOCK_VAULT_FINAL_SHA256.txt")[:8]
assert (LOCK1, LOCK2) == ("6852431f", "2c022d56")


def git(*a):
    return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=False)


OOD_PRE, OOD_RUN = "dc05636", "30fb235"
assert git("merge-base", "--is-ancestor", OOD_PRE, OOD_RUN).returncode == 0
assert git("merge-base", "--is-ancestor", "1716000", OOD_PRE).returncode == 0  # promotion (AUDIT 3 closed) first
assert git("show", "--name-only", "--format=", OOD_PRE).stdout.split() == ["splits/EXTERNAL_OOD_PREREG.md"]
assert "results/external_ood_transfer_results.json" in git("show", "--name-only", "--format=", OOD_RUN).stdout.split()
OOD = fd.ood()
assert OOD["prereg_path"] == "splits/EXTERNAL_OOD_PREREG.md"
OOD_N = {k: len(fd.ood_runs(k)) for k in (fd.SYC, fd.R72)}
assert OOD_N == {fd.SYC: 10, fd.R72: 4}
OOD_FILES = {f for k in OOD_N for r in fd.ood_runs(k).values() for f in r["file_sha256"]}
assert not any("obs_flips" in f or "measurements" in f for f in OOD_FILES), OOD_FILES
_v = subprocess.run(["python3", str(ROOT / "scripts/verify_promotion_integrity.py")], capture_output=True, text=True)
assert "21/21 SHA256 checks matched" in _v.stdout and "0 files found" in _v.stdout, _v.stdout[-300:]

TIER_N = {}
for v in fd.cache()["per_stabilizer_marginal_rates"]["runs"].values():
    TIER_N[v["split"]] = TIER_N.get(v["split"], 0) + 1
assert TIER_N == {"dev": 8, "val_dev": 16, "vault_final": 20}

# =============================================================================== domain-fit recovery leg (2026-12-11)
R6_PRE, UPG, R6_RUN, GUARD = "901a655", "13933e4", "98d190e", "c42a800"
for a_, b_ in ((R6_PRE, UPG), (UPG, GUARD), (GUARD, R6_RUN)):
    assert git("merge-base", "--is-ancestor", a_, b_).returncode == 0
assert "splits/R6_DECODING_PREREG.md" in git("show", "--name-only", "--format=", R6_PRE).stdout.split("\n")
assert "results/r2_r4_r5_r7_upgrades_results.json" in git("show", "--name-only", "--format=", UPG).stdout.split()
assert "results/r6_decoding_validation_results.json" in git("show", "--name-only", "--format=", R6_RUN).stdout.split()
_g = git("show", "--format=", GUARD).stdout
assert "-    if agree_si < 0.85 or agree_rl < 0.85:" in _g and "+        or agree_si < 0.65" in _g
R6 = fd.dec()
assert len(R6["runs"]) == 10 and len(R6["overall_summary"]["arms"]) == 9
R6_NET = R6["overall_summary"]["arms"]["pij_plus_weft_o4_a4"]["vs_base_pij"]["net_delta_errors"]
_rev = (ROOT / "docs/audit/WEFT-QEC manuscript review steers for the driver agent.md").read_text(encoding="utf-8")
assert all(f"R{k}" in _rev for k in range(1, 10))

# =============================================================================== legend
OVERVIEW = ("How the work was actually done, including every audit request and every claim that did not survive, read "
            "left to right along one shared column grid: free exploration on the development set (DEV); an external, "
            "read-only audit (AUDIT 1) whose GO was needed before the validation holdout (VAL_DEV) could be opened; one "
            "locked look at VAL_DEV (AUDIT 2); a pre-unseal check and one locked look at the final test set (VAULT_FINAL, "
            "AUDIT 3), after which it counts as spent; then manuscript preparation and, on 11 December, a domain-fit review (R1–R9) with "
            "a separately authorised decoding check (R6). Modelling and code were AI-assisted "
            "(Gemini Neon), every audit was by a separate model (Claude Fable 5.2) that read code and results but never "
            "edited them, and repository names are kept so the logs can be traced; this is "
            "repository documentation, not part of the manuscript.")
LEGEND = [
    ("a)",
     "Lines of inquiry above the rail: the confirmed hypotheses (black), the cross-basis hypothesis H2 (teal) and the "
     "claims narrowed on the way. Red × = failed on data; orange × = claim withdrawn or narrowed after an audit; grey "
     "ring = descriptive only or never run. Dots above each one-shot run are its pre-registered tests (filled = passed, "
     "open red = failed, grey ring = reported but no longer tested). Far right, the outcome of the 11 December decoding check."),
    ("b)",
     f"The rail. Circles are the {len(passes)} audit passes; the small squares under each are the auditor's numbered "
     f"requests ('steers', {len(steers)} in total, T12-S1 to T12-S18, all parsed from the committed audit log). Square "
     f"colour = the kind of problem raised (our own grouping); filled = BLOCKING, the next step could not go ahead "
     f"until it was fixed ({N_BLOCK} of them); outline = WORDING, a change to how a result may be described. No steer "
     f"was waived by the PI ({N_WAIVED} waivers). Padlocks mark SHA256 freezes and pre-registrations. "
     "Labels hanging below the rail list internal-review bug fixes (purple triangles), further narrowings and the "
     "outcome of each one-shot run, in the order they happened. Hanging below the manuscript column (dashed) is one "
     "later external check on two other processors (Fig. 5): a new, separate PI authorisation after the audits closed, "
     "not a waiver. The last column is the domain-fit recovery; note that after the decoding check was pre-registered, the script's "
     "agreement guard against Google's archived predictions was lowered from 85% to 65% (commit c42a800)."),
    ("c)",
     "Data tiers: sealed (hatched), looked at once (white dot) and spent (black). No external archive was opened "
     "during the audits. Afterwards, only for the pre-registered external check, two archives were read once (grey) "
     "from a cache outside the repository, and the logical flips of the 10 distance-7 test runs were read for the decoding "
     "check, under its own PI authorisation. The 72-qubit surface-code archives were never opened."),
]

c = fs.Canvas(panel_h_mm=160, legend=LEGEND, overview=OVERVIEW,
              width_mm=206,
              title="Repository Process Diagram | Research, audit and split timeline.")
A = c.blank(0, 0, 206, 160)
# panel letters in the left margin, one per legend paragraph (§2.4.1: a), b), c) also on Extended Data figures)
for _l, _y in (("a", 15.0), ("b", 62.4), ("c", 117.6)):
    c.label(_l, 0.7, _y)

# =============================================================================== columns
COLS = [("SANDBOX", "open climbing on DEV · 7 Dec", 4, 52), ("AUDIT 1", "read-only review; GO needed · 8–10 Dec", 52, 100),
        ("VAL_DEV", "one locked look", 100, 122), ("VAULT_FINAL", "check, one look, then spent", 122, 160),
        ("MODE C", "manuscript;\nexternal check", 160, 178),
        ("DOMAIN FIT", "R1–R9 recovery · 11 Dec", 178, 204)]
for i, (h, sub, x0, x1) in enumerate(COLS):
    if i % 2 == 0:
        A.add_patch(Rectangle((x0, 4), x1 - x0, 112, fc="#F2F2F2", ec="none", zorder=0))
    A.text((x0 + x1) / 2, 7, h, ha="center", va="center", fontsize=F_HEAD, fontweight="bold", color=INK)
    A.text((x0 + x1) / 2, 10.5, sub, ha="center", va="center", fontsize=F_TINY, color=MUTED)

RAIL = 66
A.plot([4, 204], [RAIL, RAIL], color=INK, lw=1.6, zorder=1, solid_capstyle="butt")
A.annotate("", (205.5, RAIL), (203, RAIL), arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2, mutation_scale=6))


def node(x, text, fc="#FFF3D6", ec="#9A5B00", w=8.4, h=6.2, color=INK, bold=True):
    A.add_patch(FancyBboxPatch((x - w / 2, RAIL - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.8",
                               fc=fc, ec=ec, lw=0.6, zorder=3))
    A.text(x, RAIL, text, ha="center", va="center", fontsize=F_LAB - 0.3, color=color, zorder=4,
           fontweight="bold" if bold else "normal", linespacing=0.95)


def padlock(x, y, label=None):
    A.add_patch(Rectangle((x - 1.1, y - 0.2), 2.2, 1.8, fc=ORANGE, ec="none", zorder=6))
    A.add_patch(Wedge((x, y - 0.2), 0.85, 180, 360, width=0.35, fc=ORANGE, ec="none", zorder=6,
                      transform=A.transData))
    if label:
        A.text(x, y - 1.6, label, ha="center", va="bottom", fontsize=F_TINY - 0.3, color="#9A5B00", zorder=6)


def audit(x, key, label):
    nogo = NOGO[key]
    A.add_patch(Circle((x, RAIL), 3.0, fc=VERM if nogo else INK, ec="white", lw=0.8, zorder=4))
    A.text(x, RAIL, label, ha="center", va="center", fontsize=F_LAB, color="white", fontweight="bold", zorder=5)
    p = next(p for p in passes if p["key"] == key)
    s = 1.55
    for j, (sid, tag) in enumerate(p["steers"]):
        col = KIND[CLS[sid]][1]
        xx = x - 2.5 * s + (j % 5) * s * 1.05 + 0.1
        yy = RAIL + 4.2 + (j // 5) * s * 1.05
        A.add_patch(Rectangle((xx, yy), s * 0.86, s * 0.86, fc=col if tag == "BLOCKING" else "white", ec=col, lw=0.6,
                              zorder=5))
    n = len(p["steers"])
    A.text(x, RAIL + 4.6 + ((n - 1) // 5 + 1) * s * 1.05, f"S{p['steers'][0][0]}" + (f"–{p['steers'][-1][0]}" if n > 1 else ""),
           ha="center", va="top", fontsize=F_TINY - 0.4, color=MUTED)
    A.text(x, RAIL - 4.0, "NO-GO" if nogo else ("VERIFIED" if key == "A3" else "GO"), ha="center", va="bottom",
           fontsize=F_TINY - 0.2, color=VERM if nogo else INK, fontweight="bold")


def dots(x, y, led, extra=None):
    n = len(led) + (1 if extra else 0)
    s = 1.55
    x0 = x - (n - 1) * s / 2
    for j, (h, ok) in enumerate(led):
        A.add_patch(Circle((x0 + j * s, y), 0.6, fc=INK if ok else "white", ec=INK if ok else VERM, lw=0.7, zorder=6))
    if extra:
        A.add_patch(Circle((x0 + len(led) * s, y), 0.6, fc="white", ec=GREY, lw=0.7, zorder=6))
    for h in dict.fromkeys(h for h, _ in led):
        xs = [x0 + j * s for j, (hh, _) in enumerate(led) if hh == h]
        A.text(np.mean(xs), y - 1.0, h, ha="center", va="bottom", fontsize=F_TINY - 0.6, color=MUTED)


# =============================================================================== rail nodes
node(8, "PI\nidea", fc="white", ec=INK, w=6.4)
node(16, "parity-\nspace\npivot", w=7.6, h=8.0)
padlock(20.2, RAIL - 7.5, "splits\nlocked")
node(24.5, "v0.1\n7 gates", w=7.2)
node(32, "v0.2\nprobe", w=7.2)
node(39.5, "v0.3\n4-body", w=7.2)
node(47, "v0.4\npolish", w=7.2)
padlock(52.0, RAIL - 7.5, "freeze")
audit(56.5, "A1-1", "1")
node(65.5, "v0.5\nfixes", w=7.4)
audit(74.5, "A1-2", "2")
node(83.5, "runner\nre-lock", w=8.0)
padlock(83.5, RAIL - 7.5, f"11 files\n{LOCK1}")
audit(92.5, "A1-3", "3")
node(105, f"VAL_DEV\n{TIER_N['val_dev']} runs", fc=INK, ec=INK, color="white", w=9.0)
dots(105, RAIL - 13.5, LED_V)
audit(116, "A2", "A2")
node(127.5, "Route 1\nH2 out", w=8.4)
padlock(127.5, RAIL - 7.5, LOCK2)
audit(137, "PU", "PU")
node(146.5, f"VAULT\n{TIER_N['vault_final']} runs", fc=INK, ec=INK, color="white", w=9.0)
dots(146.5, RAIL - 13.5, LED_F, extra=True)
audit(155.5, "A3", "A3")
node(165, "promote\n21/21\nSHA256", fc="#E8F5EF", ec=GREEN, w=8.6, h=8.0)
node(173.5, "M1–M6\nmanu-\nscript", fc="#E8F5EF", ec=GREEN, w=7.6, h=8.0)
node(182.6, "review\nR1–R9", w=7.4)
padlock(187.2, RAIL - 7.5, f"R6 prereg\n{R6_PRE}")
node(191.6, "R2–R7\nresults", w=7.8)
node(200, "R6\n10 runs", fc=INK, ec=INK, color="white", w=7.0)
A.text(191.6, RAIL + 4.6, UPG, ha="center", va="top", fontsize=F_TINY - 0.4, color=MUTED)
A.text(200, RAIL + 4.6, R6_RUN, ha="center", va="top", fontsize=F_TINY - 0.4, color=MUTED)
A.text(191, 33, f"R6 decoding check\nPI-authorised, separate\nledger; all 9 models\nreported", ha="center", va="center", fontsize=F_TINY)
A.text(191, 43.5, f"four-body set: {R6_NET} errors\nthree-body set: harms Z\nno model beats Google's\narchived decoder overall".replace("-340", "−340"),
       ha="center", va="center", fontsize=F_TINY, color=MUTED)
A.plot([200, 200], [RAIL - 3.2, 50.5], color=INK, lw=0.8, ls=(0, (2.5, 1.5)), zorder=2)

# =============================================================================== arms (above the rail)


def xmark(x, y, col, s=1.1):
    A.plot([x - s, x + s], [y - s, y + s], color=col, lw=1.1, zorder=7, solid_capstyle="round")
    A.plot([x - s, x + s], [y + s, y - s], color=col, lw=1.1, zorder=7, solid_capstyle="round")


def riser(x, y, col, lw=1.0, ls="-"):
    A.plot([x, x], [RAIL - 4.0, y], color=col, lw=lw, ls=ls, zorder=2, solid_capstyle="butt")


# confirmed family + H2: pre-registered at the runner re-lock, tested from the AUDIT 1 GO onward
riser(97.0, 18, INK, 1.3)
A.plot([97.0, 155.5], [18, 18], color=INK, lw=1.3, zorder=2)
A.text(95.5, 18, "H1 calibration · H3 four-/three-body ratio · H4 triples & hotspots (pre-registered)",
       ha="right", va="center", fontsize=F_TINY, color=INK, fontweight="bold")
A.add_patch(Circle((105, 18), 0.9, fc=INK, zorder=7))
A.add_patch(Circle((146.5, 18), 0.9, fc=INK, zorder=7))
A.text(155.5, 16.4, "confirmed", ha="center", va="bottom", fontsize=F_TINY, color=INK, fontweight="bold")
riser(98.8, 24, GREEN, 1.1)
A.plot([98.8, 105], [24, 24], color=GREEN, lw=1.1, zorder=2)
A.text(95.5, 24, "H2 X/Z stability of circuit-supported weights (pre-registered)", ha="right", va="center",
       fontsize=F_TINY, color=GREEN, fontweight="bold")
xmark(105, 24, VERM)
A.plot([106.2, 146.5], [24, 24], color=GREY, lw=0.9, ls=(0, (2, 1.5)), zorder=2)
A.add_patch(Circle((146.5, 24), 0.9, fc="white", ec=GREY, lw=0.8, zorder=7))
A.text(107.0, 23.3, "failed 3 of 4 rounds → withdrawn", fontsize=F_TINY, color=VERM, va="bottom")
A.text(107.0, 24.7, f"descriptive only; {H2_FINAL_FAILS}/5 below 0.90 again", fontsize=F_TINY, color=GREY, va="top")
# closed by AUDIT 1 pass 1 (risers ordered so no line crosses another)
for y, rx, lab, res in [(31, 30.5, "'SOTA' marginal-Wald baseline", "→ fair delta-method Wald added (S3)"),
                        (36, 33.5, "hits vs decoder prior as a hardware claim", "→ description of the prior only (S7)"),
                        (41, 41.0, "'genuine pure three-body' wording", "→ 'beyond the tested four-body term' (S8)"),
                        (46, 46.0, "leakage-mechanism reading of R4/3", "→ withdrawn; algebra only (S6)"),
                        (51, 48.5, "burst test that could not fail", "→ 2%/5% injection on real data (S2)")]:
    riser(rx, y, "#9A5B00", 0.8)
    A.plot([rx, 56.5], [y, y], color="#9A5B00", lw=0.8, zorder=2)
    xmark(56.5, y, ORANGE)
    A.text(58.6, y - 0.25, lab, fontsize=F_TINY, color="#9A5B00", va="bottom")
    A.text(58.6, y + 0.25, res, fontsize=F_TINY, color="#9A5B00", va="top")

# =============================================================================== comb (below the rail)
COMB = [  # (rail x, marker, text)  — LAB_NOTEBOOK Entries 002-005, audit log, AUDIT_STATE (T12-S15, T12-S18)
    (24.5, "bug", "v0.1 review: 4 code fixes"),
    (31.0, "bug", "v0.2: empty-cell stall, 100/1,236 cut"),
    (33.0, "bug", "v0.2: optimiser stall → exact gradient"),
    (39.5, "bug", "v0.3: harness ratio 10:1 → 35:1"),
    (39.5, "ring", "v0.3: Sycamore burst check never run"),
    (47.0, "bug", "v0.4: duplicate quads removed (275)"),
    (74.5, "bug", "end-to-end test: holdout flag bug"),
    (105.0, "fail", "H2 failed (3 of 4 rounds)"),
    (127.5, "narrow", "4-body bound tightened: ≤ 1.60"),
    (146.5, "ring", "H2 outliers located post hoc"),
    (155.5, "narrow", "literals: 10.752 and 4.30%"),
    (191.6, "narrow", f"agreement guard 85% → 65% ({GUARD})"),
]
COMB_Y = 80
A.plot([6, 204], [COMB_Y, COMB_Y], color=FAINT, lw=0.5, zorder=1)
lx, last = [], -99
for x, _, _ in COMB:
    xx = max(x, last + 3.0)
    lx.append(xx)
    last = xx
for (x, kind, txt), xx in zip(COMB, lx):
    A.plot([x, x, xx], [RAIL + 11.5, COMB_Y - 1.6, COMB_Y], color=FAINT, lw=0.4, zorder=1)
    if kind == "bug":
        A.plot(xx, COMB_Y, marker="^", ms=3.2, mfc=C["method"], mec="white", mew=0.3, zorder=5)
        col = C["method"]
    elif kind == "fail":
        xmark(xx, COMB_Y, VERM, 0.9)
        col = VERM
    elif kind == "narrow":
        xmark(xx, COMB_Y, ORANGE, 0.9)
        col = "#9A5B00"
    else:
        A.add_patch(Circle((xx, COMB_Y), 0.8, fc="white", ec=GREY, lw=0.8, zorder=5))
        col = GREY
    A.text(xx, COMB_Y + 1.6, txt, rotation=90, ha="right", va="center", fontsize=F_TINY, color=col, rotation_mode="anchor")

# =============================================================================== seal lanes
XO = 169.4
A.plot([XO, XO], [RAIL + 4.0, 108.5], color=INK, lw=0.8, ls=(0, (2.5, 1.5)), zorder=2)
for y, txt in [(80, "PI authorises\nseparate check"), (97.5, f"one pass · {sum(OOD_N.values())} runs\n{OOD_RUN}"),
               (106.5, "Fig. 5")]:
    A.add_patch(FancyBboxPatch((XO - 8, y - 3.0), 16, 6.0, boxstyle="round,pad=0,rounding_size=0.8", fc="white",
                               ec=INK, lw=0.6, ls=(0, (2.5, 1.5)), zorder=3))
    A.text(XO, y, txt, ha="center", va="center", fontsize=F_TINY, zorder=4, linespacing=0.95)
padlock(XO, 88.4)
A.text(XO - 1.8, 89.2, "pre-reg.", ha="right", va="center", fontsize=F_TINY - 0.4, color="#9A5B00")
A.text(XO + 1.8, 89.2, OOD_PRE, ha="left", va="center", fontsize=F_TINY - 0.4, color="#9A5B00")

LY = [118, 121.4, 124.8, 128.2, 131.6, 135.0]


def lane(y, x_look, label_sealed, label_spent):
    if x_look is None:
        A.add_patch(Rectangle((4, y), 200, 2.6, fc="white", ec=GREY, lw=0.4, hatch="//////", zorder=2))
        A.text(6, y + 1.3, label_sealed, fontsize=F_TINY, va="center", color=INK, zorder=3,
               bbox=dict(fc="white", ec="none", pad=0.4))
        return
    A.add_patch(Rectangle((4, y), x_look - 4, 2.6, fc="white", ec=GREY, lw=0.4, hatch="//////", zorder=2))
    A.add_patch(Rectangle((x_look, y), 204 - x_look, 2.6, fc=INK, ec=INK, lw=0.4, zorder=2))
    A.add_patch(Circle((x_look, y + 1.3), 1.3, fc="white", ec=INK, lw=0.6, zorder=4))
    A.text(6, y + 1.3, label_sealed, fontsize=F_TINY, va="center", color=INK, zorder=3,
           bbox=dict(fc="white", ec="none", pad=0.4))
    A.text(x_look + 2.2, y + 1.3, label_spent, fontsize=F_TINY, va="center", color="white", zorder=3)


A.add_patch(Rectangle((4, LY[0]), 200, 2.6, fc="#DADADA", ec="none", zorder=2))
A.text(6, LY[0] + 1.3, f"DEV · {TIER_N['dev']} runs (50, 70 cycles) · open throughout", fontsize=F_TINY,
       va="center", color=INK, zorder=3)
lane(LY[1], 105, f"VAL_DEV · {TIER_N['val_dev']} runs (90–150 cycles) · sealed", "looked at once, then spent")
lane(LY[2], 146.5, f"VAULT_FINAL · {TIER_N['vault_final']} runs (170–250 cycles) · sealed", "looked at once, then spent")
A.add_patch(Rectangle((4, LY[3]), XO - 4, 2.6, fc="white", ec=GREY, lw=0.4, hatch="//////", zorder=2))
A.add_patch(Rectangle((XO, LY[3]), 204 - XO, 2.6, fc="#9A9A9A", ec=GREY, lw=0.4, zorder=2))
A.add_patch(Circle((XO, LY[3] + 1.3), 1.3, fc="white", ec=INK, lw=0.6, zorder=4))
A.text(6, LY[3] + 1.3, "Sycamore 6804040 (d=5) · 72Q repetition code 13273331 (d=29) — sealed through AUDITs 1–3, "
                       "0 files; read once afterwards for the external check (outside the repository)", fontsize=F_TINY,
       va="center", color=INK, zorder=3, bbox=dict(fc="white", ec="none", pad=0.4))
lane(LY[4], 200, "Logical flips of the 10 distance-7 test runs — sealed through AUDITs 1–3; read for R6 under its own PI "
                 "authorisation (outside the repository)", "")
lane(LY[5], None, "72Q surface-code archives (set 1, set 2) — sealed throughout, 0 files opened", "")

# =============================================================================== key
for row, ks in enumerate(("PSK", "RBW")):
    ky = 141.5 + row * 3.8
    A.text(4, ky, "Steer kind:" if row == 0 else "", fontsize=F_LAB, fontweight="bold", va="center")
    for k, x in zip(ks, (22, 74, 126)):
        lab, col = KIND[k]
        A.add_patch(Rectangle((x, ky - 0.8), 1.6, 1.6, fc=col, ec=col, lw=0.5))
        A.text(x + 2.4, ky, f"{lab} ({sum(CLS[s] == k for s in CLS)})", fontsize=F_LAB - 0.3, va="center")
ky2 = 149.6
A.text(4, ky2, "Tags:", fontsize=F_LAB, fontweight="bold", va="center")
A.add_patch(Rectangle((13, ky2 - 0.8), 1.6, 1.6, fc=INK, ec=INK))
A.text(15.4, ky2, f"BLOCKING ({N_BLOCK})", fontsize=F_LAB - 0.3, va="center")
A.add_patch(Rectangle((32, ky2 - 0.8), 1.6, 1.6, fc="white", ec=INK, lw=0.6))
A.text(34.4, ky2, f"WORDING ({len(steers) - N_BLOCK})", fontsize=F_LAB - 0.3, va="center")
A.text(52, ky2, f"PI waivers: {N_WAIVED}", fontsize=F_LAB - 0.3, va="center")
A.text(70, ky2, "Audit:", fontsize=F_LAB, fontweight="bold", va="center")
A.add_patch(Circle((81, ky2), 1.1, fc=VERM))
A.text(82.8, ky2, "NO-GO", fontsize=F_LAB - 0.3, va="center")
A.add_patch(Circle((94, ky2), 1.1, fc=INK))
A.text(95.8, ky2, "GO / VERIFIED", fontsize=F_LAB - 0.3, va="center")
padlock(117, ky2 - 0.6)
A.text(119, ky2, "SHA256 freeze", fontsize=F_LAB - 0.3, va="center")
A.add_patch(Circle((135, ky2), 0.6, fc=INK))
A.add_patch(Circle((137, ky2), 0.6, fc="white", ec=VERM, lw=0.7))
A.text(138.6, ky2, "test passed / failed", fontsize=F_LAB - 0.3, va="center")
A.plot(161, ky2, marker="^", ms=3.2, mfc=C["method"], mec="white", mew=0.3)
A.text(162.6, ky2, "bug fixed", fontsize=F_LAB - 0.3, va="center")
ky3 = 153.2
A.text(4, ky3, "Closed:", fontsize=F_LAB, fontweight="bold", va="center")
xmark(17, ky3, VERM, 0.8)
A.text(18.8, ky3, "failed on data", fontsize=F_LAB - 0.3, va="center")
xmark(37, ky3, ORANGE, 0.8)
A.text(38.8, ky3, "withdrawn / narrowed after audit", fontsize=F_LAB - 0.3, va="center")
A.add_patch(Circle((67, ky3), 0.8, fc="white", ec=GREY, lw=0.8))
A.text(68.8, ky3, "descriptive only / never run", fontsize=F_LAB - 0.3, va="center")

c.save("process_governance")
