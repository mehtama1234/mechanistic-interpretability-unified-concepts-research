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
                    "Illustrative", n=1, caption="The four steps; the running sum is what this course measures", labels_ok=LABELS)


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


FIGS = {"index.html": {"model": model}, "whitepaper.html": {"swap": swap}, "deck.html": {"shortcut": shortcut_chart}}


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
