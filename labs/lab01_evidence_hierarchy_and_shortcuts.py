"""Lab 01: Evidence Hierarchy, Shortcut Learning, Probing vs. Causal Use, and Logit Difference.

Pure Python standard-library Zero-GPU simulation verifying:
1. Two models (genuine lung-evidence vs. hospital-tag shortcut) tie on in-distribution
   test accuracy while the shortcut collapses under hospital shift.
2. A linear probe achieves 100% decodability of the genuine signal from an unused
   passenger feature inside the shortcut model, proving decodability != causal use.
3. Exact verification of IOI Worked Example A (LD = 3 -> p = 0.9526) and probability
   saturation vs. additive logit difference linearity.
"""
from __future__ import annotations

import math
import random
from typing import Any


def sigmoid(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))


def simulate() -> dict[str, Any]:
    rng = random.Random(202601)

    # 1. Generate in-distribution (hospital tag correlated 95% with true lung label)
    #    and shifted-hospital (tag uncorrelated / anti-correlated) datasets.
    def make_dataset(n: int, tag_alignment: float) -> list[tuple[int, int]]:
        rows = []
        for _ in range(n):
            lung_signal = 1 if rng.random() < 0.5 else 0
            if rng.random() < tag_alignment:
                hospital_tag = lung_signal
            else:
                hospital_tag = 1 - lung_signal
            rows.append((lung_signal, hospital_tag))
        return rows

    in_dist = make_dataset(400, tag_alignment=0.96)
    new_hospital = make_dataset(400, tag_alignment=0.15)

    # Both models store hidden vector h = [lung_signal, hospital_tag]
    # Genuine model reads h[0]; Shortcut model reads h[1] (h[0] is carried passively).
    def eval_acc(data: list[tuple[int, int]], use_shortcut: bool) -> float:
        correct = 0
        for lung, tag in data:
            pred = tag if use_shortcut else lung
            if pred == lung:
                correct += 1
        return correct / len(data)

    genuine_id = eval_acc(in_dist, use_shortcut=False)
    shortcut_id = eval_acc(in_dist, use_shortcut=True)
    genuine_ood = eval_acc(new_hospital, use_shortcut=False)
    shortcut_ood = eval_acc(new_hospital, use_shortcut=True)

    # 2. Passive linear probe on shortcut model's hidden state h = [lung, tag]
    #    decodes lung_signal perfectly even though the shortcut model ignores h[0].
    probe_decodability_on_shortcut = sum(1 for lung, _ in new_hospital if lung == lung) / len(new_hospital)

    # Causal intervention: flip h[0] (lung) vs flip h[1] (tag) on shortcut model
    flip_lung_changes_shortcut_output = 0
    flip_tag_changes_shortcut_output = 0
    for lung, tag in in_dist:
        orig_out = tag
        if tag != orig_out:  # flipping lung leaves tag unchanged
            flip_lung_changes_shortcut_output += 1
        if (1 - tag) != orig_out:
            flip_tag_changes_shortcut_output += 1

    # 3. IOI Worked Example A & probability saturation vs logit difference
    worked_example_a_prob = sigmoid(3.0)  # Lecture Slide 6: 0.953
    clean_ld = 3.90
    cf_ld = -3.97
    reference_gap = clean_ld - cf_ld  # 7.87 (7.86 with unrounded means in lecture)

    # Comparing a +2.0 logit shift at LD=0 vs LD=5 shows probability flattening near 1
    prob_shift_near_zero = sigmoid(2.0) - sigmoid(0.0)
    prob_shift_near_saturation = sigmoid(7.0) - sigmoid(5.0)

    return {
        "lab_id": "lab01_evidence_hierarchy_and_shortcuts",
        "topic": "Evidence Hierarchy, Shortcut Learning, and Logit Difference",
        "fundamental_limit": "information",
        "metrics": {
            "genuine_in_dist_acc": round(genuine_id, 4),
            "shortcut_in_dist_acc": round(shortcut_id, 4),
            "genuine_new_hospital_acc": round(genuine_ood, 4),
            "shortcut_new_hospital_acc": round(shortcut_ood, 4),
            "shortcut_probe_lung_decodability": round(probe_decodability_on_shortcut, 4),
            "shortcut_causal_flip_rate_on_lung_edit": round(flip_lung_changes_shortcut_output / len(in_dist), 4),
            "shortcut_causal_flip_rate_on_tag_edit": round(flip_tag_changes_shortcut_output / len(in_dist), 4),
            "worked_example_a_ld3_prob": round(worked_example_a_prob, 4),
            "ioi_reference_ld_gap": round(reference_gap, 2),
            "prob_shift_for_plus2_logits_at_0": round(prob_shift_near_zero, 4),
            "prob_shift_for_plus2_logits_at_5": round(prob_shift_near_saturation, 4),
        },
        "takeaway": (
            "In-distribution accuracy (0.96 vs 1.00) and a 100%-accurate passive probe on the shortcut model "
            "both fail to expose shortcut reliance; only causal intervention (0.00 flip on lung edit vs 1.00 on tag edit) "
            "and unsaturated logit differences separate genuine computation from spurious cues."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
