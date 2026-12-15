#!/usr/bin/env python3
"""Lab 12: Weight-Space Interpretability and Evaluation Benchmarks.

Pure-Python stdlib deterministic verification of:
  1. Targeted Rank-1 Parameter Decomposition (tPD: W = sum_c U_c V_c^T):
     Decomposes an 8x8 superposed weight matrix into 3 target-task rank-1 subcomponents
     + 4 background subcomponents + 1 memorized-sequence subcomponent. Extracts the
     3-component target submodel (37.5% active FLOPs, near-zero target error) and
     surgically ablates the memorized rank-1 subcomponent without harming target behavior.
  2. MIB Track 2 Causal Variable Localization (Supervised DAS vs. SAE vs. Raw Neurons):
     On a 2-variable causal task encoded in a 35-degree rotated subspace in R^4,
     evaluating counterfactual Interchange Intervention Accuracy (IIA) on held-out pairs
     shows supervised DAS reaches ~1.00 IIA while unsupervised SAE features do not beat
     raw neurons (exposing the reconstruction-vs-causation proxy gap).
"""
from __future__ import annotations

import json
import math
import random


def _dot(u: list[float], v: list[float]) -> float:
    return sum(a * b for a, b in zip(u, v))


def _outer(u: list[float], v: list[float]) -> list[list[float]]:
    return [[ui * vj for vj in v] for ui in u]


def _mat_add(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def _matvec(m: list[list[float]], x: list[float]) -> list[float]:
    return [_dot(row, x) for row in m]


def _frob_norm(m: list[list[float]]) -> float:
    return math.sqrt(sum(v * v for row in m for v in row))


def _rotate_plane01(x: list[float], angle: float) -> list[float]:
    c, s = math.cos(angle), math.sin(angle)
    return [c * x[0] - s * x[1], s * x[0] + c * x[1], x[2], x[3]]


def simulate() -> dict:
    rng = random.Random(2026)

    # Part 1: Rank-1 Parameter Decomposition W = sum_{c=0}^{7} U_c V_c^T (tPD)
    # 8 orthogonal unit directions in R^8 (so subcomponents are cleanly identifiable):
    # c = 0,1,2 -> target task submodel (3/8 = 37.5% of subcomponents / FLOPs)
    # c = 3,4,5,6 -> general background circuits
    # c = 7 -> memorized sequence subcomponent
    d = 8
    us = [[1.0 if i == c else 0.0 for i in range(d)] for c in range(d)]
    vs = [[(2.0 if c == 7 else 1.5) if i == c else 0.0 for i in range(d)] for c in range(d)]
    subcomponents = [_outer(us[c], vs[c]) for c in range(d)]

    w_full = [[0.0] * d for _ in range(d)]
    for wc in subcomponents:
        w_full = _mat_add(w_full, wc)

    # Check exact additive reconstruction W = sum U_c V_c^T
    w_reconstructed = [[0.0] * d for _ in range(d)]
    for c in range(d):
        w_reconstructed = _mat_add(w_reconstructed, _outer(us[c], vs[c]))
    recon_err = _frob_norm(
        [[w_full[i][j] - w_reconstructed[i][j] for j in range(d)] for i in range(d)]
    )

    # Extract 3-component target submodel (c in {0, 1, 2})
    w_target_submodel = [[0.0] * d for _ in range(d)]
    for c in (0, 1, 2):
        w_target_submodel = _mat_add(w_target_submodel, subcomponents[c])
    target_flops_fraction = 3.0 / float(d)

    # Evaluate target-distribution inputs (support on dims 0, 1, 2)
    target_mse = 0.0
    for _ in range(40):
        x = [rng.gauss(0.0, 1.0) if i < 3 else 0.0 for i in range(d)]
        y_full = _matvec(w_full, x)
        y_sub = _matvec(w_target_submodel, x)
        target_mse += sum((a - b) ** 2 for a, b in zip(y_full, y_sub)) / d
    target_mse /= 40.0

    # Surgically ablate memorized-sequence rank-1 component (c = 7)
    w_ablated = [
        [w_full[i][j] - subcomponents[7][i][j] for j in range(d)]
        for i in range(d)
    ]
    x_memo = [0.0] * 7 + [1.0]
    memo_before = _matvec(w_full, x_memo)[7]
    memo_after = _matvec(w_ablated, x_memo)[7]
    # Verify target task is completely preserved after surgical ablation
    x_tgt = [1.0, -0.5, 0.8, 0.0, 0.0, 0.0, 0.0, 0.0]
    y_tgt_before = _matvec(w_full, x_tgt)
    y_tgt_after = _matvec(w_ablated, x_tgt)
    target_drift_after_ablation = math.sqrt(
        sum((a - b) ** 2 for a, b in zip(y_tgt_before, y_tgt_after))
    )

    # Part 2: MIB Track 2 Causal Variable Localization (Supervised DAS vs. SAE vs. Raw Neurons)
    # True causal variables: A in {-1, +1}, B in {-1, +1}; output depends on A (sign of rotated axis 0).
    # Hidden state h = R(35 deg) @ [A, B, noise1, noise2].
    true_theta = math.radians(35.0)

    def make_state(a_val: float, b_val: float) -> list[float]:
        raw = [a_val, b_val, rng.gauss(0.0, 0.2), rng.gauss(0.0, 0.2)]
        return _rotate_plane01(raw, true_theta)

    def model_predict_a(h: list[float]) -> int:
        # True readout reads unrotated coordinate 0 (variable A)
        unrot = _rotate_plane01(h, -true_theta)
        return 1 if unrot[0] >= 0.0 else -1

    # Generate held-out counterfactual pairs with varying |A|, |B| so exact alignment matters
    pairs: list[tuple[list[float], list[float], int]] = []
    for _ in range(200):
        a1_sign = rng.choice([-1, 1])
        a1 = a1_sign * rng.uniform(0.3, 1.5)
        b1 = rng.choice([-1, 1]) * rng.uniform(0.3, 2.0)
        a2_sign = -a1_sign
        a2 = a2_sign * rng.uniform(0.3, 1.5)
        b2 = rng.choice([-1, 1]) * rng.uniform(0.3, 2.0)
        pairs.append((make_state(a1, b1), make_state(a2, b2), a2_sign))

    # 1. Raw neurons baseline: swap coordinate 0 directly (axis-aligned, 35 deg off)
    raw_ok = 0
    for h_base, h_src, expected_a in pairs:
        h_swap = [h_src[0], h_base[1], h_base[2], h_base[3]]
        if model_predict_a(h_swap) == expected_a:
            raw_ok += 1
    raw_iia = raw_ok / float(len(pairs))

    # 2. Unsupervised SAE proxy baseline:
    # Unsupervised dictionary aligns with a high-variance diagonal (~75 deg, 40 deg off true 35 deg)
    sae_theta = math.radians(75.0)
    sae_ok = 0
    for h_base, h_src, expected_a in pairs:
        z_base = _rotate_plane01(h_base, -sae_theta)
        z_src = _rotate_plane01(h_src, -sae_theta)
        z_swap = [z_src[0], z_base[1], z_base[2], z_base[3]]
        h_swap = _rotate_plane01(z_swap, sae_theta)
        if model_predict_a(h_swap) == expected_a:
            sae_ok += 1
    sae_iia = sae_ok / float(len(pairs))

    # 3. Supervised DAS: optimize orthogonal rotation angle theta on a separate train split
    # directly maximizing counterfactual Interchange Intervention Accuracy (IIA)
    train_pairs = []
    for _ in range(120):
        a1_sign = rng.choice([-1, 1])
        a1 = a1_sign * rng.uniform(0.3, 1.5)
        b1 = rng.choice([-1, 1]) * rng.uniform(0.3, 2.0)
        a2_sign = -a1_sign
        a2 = a2_sign * rng.uniform(0.3, 1.5)
        b2 = rng.choice([-1, 1]) * rng.uniform(0.3, 2.0)
        train_pairs.append((make_state(a1, b1), make_state(a2, b2), a2_sign))

    best_theta = 0.0
    best_train_score = -1.0
    for deg in range(0, 91, 5):
        cand = math.radians(float(deg))
        hits = 0
        for h_base, h_src, expected_a in train_pairs:
            zb = _rotate_plane01(h_base, -cand)
            zs = _rotate_plane01(h_src, -cand)
            h_sw = _rotate_plane01([zs[0], zb[1], zb[2], zb[3]], cand)
            if model_predict_a(h_sw) == expected_a:
                hits += 1
        score = hits / float(len(train_pairs))
        if score > best_train_score:
            best_train_score = score
            best_theta = cand

    das_ok = 0
    for h_base, h_src, expected_a in pairs:
        zb = _rotate_plane01(h_base, -best_theta)
        zs = _rotate_plane01(h_src, -best_theta)
        h_sw = _rotate_plane01([zs[0], zb[1], zb[2], zb[3]], best_theta)
        if model_predict_a(h_sw) == expected_a:
            das_ok += 1
    das_iia = das_ok / float(len(pairs))

    return {
        "lab_id": "lab12_weight_space_interpretability_and_eval_benchmarks",
        "topic": "Weight-Space Interpretability and Evaluation Benchmarks",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "tpd_weight_reconstruction_frob_err": round(recon_err, 6),
            "tpd_target_submodel_flops_fraction": round(target_flops_fraction, 4),
            "tpd_target_submodel_mse": round(target_mse, 6),
            "tpd_memorized_output_before_ablation": round(memo_before, 4),
            "tpd_memorized_output_after_ablation": round(memo_after, 4),
            "tpd_target_drift_after_ablation": round(target_drift_after_ablation, 6),
            "mib_track2_raw_neurons_iia": round(raw_iia, 4),
            "mib_track2_unsupervised_sae_iia": round(sae_iia, 4),
            "mib_track2_supervised_das_iia": round(das_iia, 4),
            "das_recovered_angle_deg": round(math.degrees(best_theta), 1),
        },
        "takeaway": (
            f"Rank-1 parameter decomposition reconstructs W exactly (err={recon_err:.1e}), extracts a "
            f"target submodel at {target_flops_fraction*100:.1f}% FLOPs (MSE={target_mse:.1e}), and "
            f"surgically zeroes the memorized component ({memo_before:.2f} -> {memo_after:.2f}) with "
            f"{target_drift_after_ablation:.1e} target drift. On held-out MIB Track 2 swaps, supervised "
            f"DAS recovers {math.degrees(best_theta):.0f} deg and hits {das_iia:.3f} IIA, whereas "
            f"unsupervised SAE features ({sae_iia:.3f}) fail to beat raw neurons ({raw_iia:.3f})."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
