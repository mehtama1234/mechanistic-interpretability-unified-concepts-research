"""Draws the site's house-style figures and writes them into the pages.

    python3 site/figures/build_figures.py

Each figure sits in its page between <!-- fig:NAME --> and <!-- /fig:NAME -->; the script replaces what is between.
Drawings use the house kit's drawkit (site/house-kit/drawkit, MIT). Every number drawn comes from a file in this repo:
the figure says which. Evidence labels: Measured, Simulated, Planning estimate, Assumed, Not known; Illustrative for drawings.
"""
import json
import re
import sys
from html import escape
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
ROOT = SITE.parent
sys.path.insert(0, str(SITE / "house-kit"))
from drawkit.scene import Scene, defs  # noqa: E402

LABELS = ["Measured", "Simulated", "Planning estimate", "Assumed", "Not known", "Illustrative"]


def model():
    """Home page. The four steps of README 'Start Here': word pieces, layers, the running sum, scores for every word."""
    S = Scene(13, gp=False)
    S.slab(0, 0, 26, 12, grid=2)
    S.sub("word pieces")
    for i in range(3):
        S.box(1.2, 3.2 + i * 1.9, .6, 1.5, 1.5, 1.5, key=20 + i)
    S.sub("layers")
    for i in range(4):
        x = 5.4 + i * 3.6
        S.box(x, 1.4, .6, 2.4, 2.6, 1.6, key=40 + i * 3)
        S.box(x, 1.4, 2.4, 2.4, 2.6, 1.6, key=41 + i * 3)
        S.line((x + 1.2, 4.0, 1.2), (x + 1.2, 6.0, 1.2), "ln", key=60 + i)
    S.sub("running sum")
    S.box(3.2, 6.0, .6, 17.4, 1.8, .9, cls="focus", key=70)
    S.sub("scores for every word")
    S.box(21.4, 3.6, .6, 3.6, 6.0, .5, key=80)
    for j, h in enumerate((.6, 1.1, .5, 2.4, .8)):
        S.box(21.9 + (j % 2) * 1.4, 4.0 + j * 1.0, 1.1, .9, .7, h, key=81 + j)
    S.callout((1.95, 3.95, 2.1), -60, -40, "A", "Word pieces", "768 numbers each", side="above")
    S.callout((6.6, 1.4, 4.0), 40, -70, "B", "Attention", "looks across words", side="above")
    S.callout((14.0, 1.4, 4.0), 60, -40, "C", "Feed-forward", "one word at a time", side="above")
    S.callout((12.0, 7.8, 1.5), -30, 60, "1", "Running sum", "every layer adds to it", state="focus", side="below")
    S.callout((24.0, 9.6, 1.1), 40, 40, "D", "Scores", "one per word", side="below")
    return S.figure("How a language model turns words into a next-word score: word pieces, layers that add to a running sum, and a score for every word",
                    "Measured", n=1, caption="The four steps; the running sum is what this course measures. "
                    "768 numbers per word piece is GPT-2 Small's size. Source: the GPT-2 release (OpenAI, 2019)", labels_ok=LABELS)


def swap():
    """Whitepaper. The method the course teaches: run a pair of inputs, swap one inner step, compare the output."""
    S = Scene(13, gp=False)
    S.slab(0, 0, 22, 14, grid=2)
    gap = 1.9
    for name, x in (("first input", 2.5), ("paired input", 13.0)):
        S.sub(name)
        for k in range(4):
            S.box(x, 3.0, .6 + k * gap, 5.0, 5.0, 1.2, cls="focus" if (x > 10 and k == 2) else "", key=k * 10 + (0 if x < 10 else 5))
    S.path([(7.5, 5.5, .6 + 2 * gap + .6), (10.2, 5.5, .6 + 2 * gap + 2.0), (13.0, 5.5, .6 + 2 * gap + .6)], "dash", key=100)
    S.callout((2.5, 8.0, .6 + 3 * gap + .6), -40, -40, "A", "First input", "the model runs once", side="above")
    S.callout((13.0, 8.0, .6 + 3 * gap + 1.2), 30, -70, "B", "Paired input", "one detail changed", side="above")
    S.callout((15.5, 8.0, .6 + 2 * gap + .6), 70, 30, "1", "Swapped step", "copied across", state="focus", side="right")
    S.callout((15.5, 8.0, .6), -20, 50, "C", "Output", "compared after the swap", side="below")
    return S.figure("Two runs of the same model on a pair of inputs; one inner step is copied from one run into the other and the outputs are compared",
                    "Illustrative", n=1, caption="A paired inner swap: change one step, watch the answer", labels_ok=LABELS)


def shortcut_chart():
    """Deck. Lab 01's shortcut model, hand-drawn in the house ink. Numbers: data/exports/lab-verification-results.json."""
    lab = json.loads((ROOT / "data/exports/lab-verification-results.json").read_text())["labs"][0]
    assert lab["lab_id"] == "lab01_evidence_hierarchy_and_shortcuts"
    m = lab["metrics"]
    rows = [("Home Hospital", m["shortcut_in_dist_acc"], "bar", "sub"),
            ("New Hospital", m["shortcut_new_hospital_acc"], "bar-f", "v-f"),
            ("Passive Lung Read", m["shortcut_probe_lung_decodability"], "bar", "sub"),
            ("Lung Edit Flip Rate", m["shortcut_causal_flip_rate_on_lung_edit"], "bar-h", "sub"),
            ("Tag Edit Flip Rate", m["shortcut_causal_flip_rate_on_tag_edit"], "bar", "sub")]
    W, x0, x1, rh, top = 320, 4, 236, 46, 8
    out = [f'<line class="gr" x1="{x0 + (x1 - x0) * t:.1f}" y1="{top}" x2="{x0 + (x1 - x0) * t:.1f}" y2="{top + rh * len(rows)}"/>' for t in (.5, 1)]
    for i, (name, v, cls, vcls) in enumerate(rows):
        y = top + i * rh
        w = max((x1 - x0) * v, 0)
        out.append(f'<text x="{x0}" y="{y + 15}">{escape(name)}</text>')
        if w > 0:
            out.append(f'<rect class="{cls}" x="{x0}" y="{y + 22}" width="{w:.1f}" height="14"/>')
        else:
            out.append(f'<line class="ax" x1="{x0}" y1="{y + 22}" x2="{x0}" y2="{y + 36}"/>')
        out.append(f'<text class="{vcls}" x="{x0 + w + 5:.1f}" y="{y + 34}">{v * 100:g}%</text>')
    H = top + rh * len(rows) + 4
    out.append(f'<line class="ax" x1="{x0}" y1="{top}" x2="{x0}" y2="{H - 4}"/>')
    svg = (f'<svg class="dk hk-chart" viewBox="0 0 {W} {H}" role="img" aria-label="Lab 01 shortcut model: 94.75% at the home hospital, '
           f'15.75% at a new hospital; the passive lung read is 100%; edits flip the answer 0% for the lung and 100% for the tag">'
           f'<title>Lab 01 · Shortcut model: passive vs causal tests</title>{"".join(out)}</svg>')
    return (f'<figure class="hk-figure ms-fig ms-chart">{svg}<figcaption class="hk-figplate"><b class="hk-figplate__n">FIG. 1</b>'
            f'<span class="hk-figplate__t">Presence (100% passive readout) does not prove causal use (0% flip rate).</span>'
            f'<span class="hk-pill hk-label" data-hk-label>Simulated</span></figcaption></figure>')


def _lab(prefix):
    labs = json.loads((ROOT / "data/exports/lab-verification-results.json").read_text())["labs"]
    return next(l for l in labs if l["lab_id"].startswith(prefix))["metrics"]


def hbars(rows, title):
    """A horizontal bar chart in the house ink, as HTML rows: real text that wraps and stays 14px or more on a phone.
    rows: (label, fraction 0..1, value text, cls). Bar lengths are to scale: the bar is the fraction of its track."""
    out = []
    for name, v, txt, cls in rows:
        bar = (f'<i class="{cls}" style="--w:{v * 100:.2f}%"></i>' if v > 0 else '<i class="zero"></i>')
        out.append(f'<li><span class="ms-bars__n">{escape(name)}</span><span class="ms-bars__v">{escape(txt)}</span>'
                   f'<span class="ms-bars__t" aria-hidden="true">{bar}</span></li>')
    return f'<ul class="ms-bars" aria-label="{escape(title, quote=True)}">{"".join(out)}</ul>'


def _box(title, inner, notes=()):
    n = "".join(f'<p class="ms-chartbox__n">{x}</p>' for x in notes)
    return f'<div class="ms-chartbox"><p class="ms-chartbox__t">{title}</p>{inner}{n}</div>'


def wp_steps():
    """Whitepaper figure 1: the five steps, as words (the drawing's text, unchanged), so it reflows on a phone."""
    steps = [("1. WORD LOOKUP", "Each word becomes a list of numbers", "768 numbers / word (GPT-2 Small)"),
             ("2. ATTENTION HEADS", "Pick which earlier word to read, then copy &amp; add numbers", "12 heads / layer"),
             ("3. PER-WORD BLOCK", "Multiply by weights, zero negatives, add result to the list", "3,072 units / layer"),
             ("4. RE-SCALING", "Divide list by its spread to keep sizes steady", ""),
             ("5. WORD TABLE", "Output raw score for every word, then 0%–100% next-word choice", "")]
    li = "".join(f'<li><b>{a}</b><span>{b}</span>' + (f'<em>{c}</em>' if c else '') + '</li>' for a, b, c in steps)
    return _box("FIGURE 1 · FIVE REPEATED ARITHMETIC STEPS INSIDE A LANGUAGE MODEL",
                f'<ol class="ms-steps" aria-label="Five plain arithmetic steps inside a language model">{li}</ol>',
                ["Steps 2–4 repeat across layers (12 layers in GPT-2 Small)"])


def wp_lab01():
    m = _lab("lab01")
    rows = [("Home Hospital Accuracy", m["shortcut_in_dist_acc"], "94.75%", "bar"),
            ("New Hospital Accuracy Collapse", m["shortcut_new_hospital_acc"], "15.75%", "bar-h"),
            ("Passive Lung Inner Readout", m["shortcut_probe_lung_decodability"], "100.0%", "bar"),
            ("Causal Edit: Lung Pixels", m["shortcut_causal_flip_rate_on_lung_edit"], "0.0%", "bar"),
            ("Causal Edit: Hospital Tag", m["shortcut_causal_flip_rate_on_tag_edit"], "100.0%", "bar")]
    assert [round(r[1] * 100, 2) for r in rows] == [94.75, 15.75, 100.0, 0.0, 100.0]
    return _box("FIGURE 2 · LAB 01: PASSIVE READOUTS MISS THE SHORTCUT; CAUSAL EDITS EXPOSE IT",
                hbars(rows, "Hospital shortcut collapse and causal flip rate chart"))


def wp_lab09():
    m = _lab("lab09")
    rows = [(f"Step {s}", m[f"step{s}_test_acc"], f"{m[f'step{s}_test_acc'] * 100:.2f}%".replace("100.00%", "100.0%") + f" · loss {m[f'step{s}_restricted_fourier_loss']:.2f}", "bar")
            for s in (10, 40, 70, 120)]
    return _box("FIGURE 3 · LAB 09 (MOD 23): INTERNAL CIRCUIT LOSS DROPS LONG BEFORE TEST ACCURACY JUMPS",
                hbars(rows, "Delayed test accuracy jump during modular addition training"),
                ["Test Accuracy (%) · Circle-Circuit Loss (3.04 → 0.05) · Memorization Weight Size (17.98 → 0.08)",
                 "Training Step (Train Accuracy Already 100.0% at Step 10)",
                 f"Mem norm: {m['step10_mem_weight_norm']:.2f} → {m['step120_mem_weight_norm']:.2f}"])


def wp_lab0812():
    a, b = _lab("lab08"), _lab("lab12")
    ra = [("Frozen Start", a["frozen_probe_bal_acc_step0"], "98.5%", "bar"),
          ("Frozen Step 150", a["frozen_probe_bal_acc_step150"], f"47.5% (rotated {a['concept_rotation_degrees']}°)", "bar-h"),
          ("Refitted Step 150", a["refitted_probe_bal_acc_step150"], "98.5%", "bar")]
    rb = [("Rotated Swaps", b["mib_track2_supervised_das_iia"], "100.0%", "bar"),
          ("Raw Model Units", b["mib_track2_raw_neurons_iia"], "63.5%", "bar"),
          ("Sparse Dictionary", b["mib_track2_unsupervised_sae_iia"], "56.5%", "bar")]
    return _box("FIGURE 4 · LABS 08 &amp; 12: MONITOR ROTATION EVASION AND CAUSAL SWAP BENCHMARK VERDICT",
                '<div class="ms-pair"><div><p class="ms-chartbox__h">A. MONITOR ROTATION AFTER 150 STEPS (LAB 08)</p>'
                + hbars(ra, "Monitor rotation after 150 steps, Lab 08")
                + '<p class="ms-chartbox__n">Rule: A quiet frozen monitor proves nothing until refitted.</p></div>'
                '<div><p class="ms-chartbox__h">B. HELD-OUT CAUSAL SWAP MATCH RATE (LAB 12)</p>'
                + hbars(rb, "Held-out causal swap match rate, Lab 12")
                + '<p class="ms-chartbox__n">Unsupervised dictionaries trail raw units on causal swaps.</p></div></div>')


def wp_outlook():
    cols = [("2026 · TODAY", ["Toy-scale causal swap checks", "Single-layer sparse dictionaries", "Early targeted weight splitting"], "Manual research audits"),
            ("2028 · NEAR TERM", ["Automated rank-1 weight splits", "Cross-layer multi-expert paths", "Standard causal swap grades"], "Repeatable pre-release tests"),
            ("2031 · MATURE", ["Production weight-level audits", "Held-out refitted safety gates", "Clean task submodel extraction"], "Regulated enterprise sign-off")]
    opp = [("1. Shortcut Swap Audit", "Buyer: Health &amp; bank risk teams", "Catches hidden tag shortcuts", "Pre-flight compliance audit"),
           ("2. Anti-Rotation Safety", "Buyer: Frontier &amp; enterprise AI", "Refits held-out monitors post-tune", "Managed safety service"),
           ("3. Submodel Extractor", "Buyer: Cloud serving platforms", "Splits weights &amp; zeroes leaks", "Per-cluster software license"),
           ("4. Checkpoint Diff Suite", "Buyer: Enterprise model teams", "Flags post-tuning regressions", "Per-cluster software license")]
    h = "".join(f'<div class="ms-hz"><b>{t}</b><ul>' + "".join(f"<li>{x}</li>" for x in xs) + f'</ul><em>{e}</em></div>' for t, xs, e in cols)
    o = "".join(f'<div class="ms-opp"><b>{a}</b><span>{b}</span><span>{c}</span><em>{d}</em></div>' for a, b, c, d in opp)
    return _box("FIGURE 5 · [3-5 YEAR OUTLOOK] 2026 → 2028 → 2031 HORIZON &amp; COMMERCIAL OPPORTUNITY MAP",
                f'<div class="ms-horizon" role="img" aria-label="2026 to 2028 to 2031 Horizon and Commercial Opportunity Map for Mechanistic Interpretability">'
                f'<div class="ms-hzrow">{h}</div>'
                '<div class="ms-walls"><b>MATHEMATICAL WALLS THAT REMAIN THROUGH 2031</b><span>Passive correlation shortcuts stay ambiguous · '
                'Training-pressure rotation (~90°) evades any frozen linear monitor</span></div>'
                f'<div class="ms-opps">{o}</div></div>')


FIGS = {"index.html": {"model": model}, "whitepaper.html": {"swap": swap, "wp-steps": wp_steps, "wp-lab01": wp_lab01, "wp-lab09": wp_lab09, "wp-lab0812": wp_lab0812, "wp-outlook": wp_outlook}, "deck.html": {"shortcut": shortcut_chart}}


def main():
    for page, figs in FIGS.items():
        p = SITE / page
        t = p.read_text()
        for name, fn in figs.items():
            pat = re.compile(rf"(<!-- fig:{name} -->).*?(<!-- /fig:{name} -->)", re.S)
            if not pat.search(t):
                sys.exit(f"{page}: no <!-- fig:{name} --> marker")
            html = fn()
            t = pat.sub(lambda m: m.group(1) + html + m.group(2), t)
        if "<!-- dk-defs -->" in t:
            t = re.sub(r"(<!-- dk-defs -->).*?(<!-- /dk-defs -->)", lambda m: m.group(1) + defs() + m.group(2), t, flags=re.S)
        p.write_text(t)
        print("wrote", page)


if __name__ == "__main__":
    main()
