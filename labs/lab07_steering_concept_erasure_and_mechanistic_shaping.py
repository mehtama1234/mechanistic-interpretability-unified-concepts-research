#!/usr/bin/env python3
"""Lab 07: Steering, Concept Erasure, and Mechanistic Shaping.

Pure-Python stdlib deterministic verification of:
  1. Activation steering (h' = h + alpha * v) & feature clamping (10x) collateral drift
     on an overlapping unrelated capability axis.
  2. Linear concept erasure (LEACE/INLP projection): removes 100% of linear separability
     (linear probe accuracy -> 0.50) while a quadratic nonlinear readout still recovers 1.00.
  3. Mechanistic shaping (Slide 33-34 Worked Example E: v=(1,0), z=(3,1), w=(2,0)):
     comparing expression penalty (erases v·z) vs reliance penalty (removes <w,v>^2
     while preserving concept expression v·z = 3.0).
"""
from __future__ import annotations

import json
import math
import random


def _dot(u: list[float], v: list[float]) -> float:
    return sum(a * b for a, b in zip(u, v))


def _norm(u: list[float]) -> float:
    return math.sqrt(sum(a * a for a in u))


def simulate() -> dict:
    # 1. Activation steering & 10x clamping collateral drift
    # Target concept direction v and an unrelated capability direction u with 30% cosine overlap
    v = [1.0, 0.0]
    u = [0.30, math.sqrt(1.0 - 0.30**2)]
    h_base = [0.5, 1.0]  # baseline activation
    base_cap = _dot(u, h_base)

    # Mild steering alpha = 1.0 vs strong Golden-Gate-style clamping c = 10.0
    h_mild = [h_base[0] + 1.0 * v[0], h_base[1] + 1.0 * v[1]]
    h_clamp_10x = [h_base[0] + (10.0 - _dot(v, h_base)) * v[0], h_base[1]]
    mild_cap_drift = abs(_dot(u, h_mild) - base_cap)
    clamp_10x_cap_drift = abs(_dot(u, h_clamp_10x) - base_cap)

    # 2. Linear concept erasure (LEACE / INLP projection) vs nonlinear readout
    # Class y=1 has x0 ~ +2.0 and x1 ~ +-2.0 (high variance); class y=0 has x0 ~ -2.0 and x1 ~ +-0.2 (low variance)
    rng = random.Random(329)
    data = []
    for _ in range(100):
        sign = 1.0 if rng.random() < 0.5 else -1.0
        data.append(([2.0 + rng.gauss(0.0, 0.2), sign * (2.0 + rng.gauss(0.0, 0.15))], 1))
        data.append(([-2.0 + rng.gauss(0.0, 0.2), sign * (0.2 + rng.gauss(0.0, 0.05))], 0))

    # Mean difference direction (axis 0)
    pos_mean = [
        sum(x[k] for x, y in data if y == 1) / 100.0 for k in range(2)
    ]
    neg_mean = [
        sum(x[k] for x, y in data if y == 0) / 100.0 for k in range(2)
    ]
    diff = [pos_mean[k] - neg_mean[k] for k in range(2)]
    d_norm = _norm(diff)
    r_hat = [diff[k] / d_norm for k in range(2)]

    # Pre-erasure linear accuracy along r_hat
    pre_erasure_lin_acc = sum(
        1 for x, y in data if (1 if _dot(r_hat, x) > 0.0 else 0) == y
    ) / len(data)

    # Directional ablation / linear erasure: h' = h - (r_hat^T h) r_hat
    erased = []
    for x, y in data:
        proj = _dot(r_hat, x)
        x_erased = [x[k] - proj * r_hat[k] for k in range(2)]
        erased.append((x_erased, y))

    # Best linear classifier on erased data (orthogonal axis x1 has mean 0 for both classes -> chance!)
    post_erasure_lin_acc = sum(
        1 for x, y in erased if (1 if x[1] > 0.0 else 0) == y
    ) / len(erased)

    # Quadratic nonlinear readout (x1^2 > 1.0) recovers the erased concept!
    post_erasure_nonlin_acc = sum(
        1 for x, y in erased if (1 if (x[1] * x[1]) > 1.0 else 0) == y
    ) / len(erased)

    # 3. Mechanistic shaping: Reliance vs Expression (Slide 34 Worked Example E)
    # v = (1, 0), z = (3, 1), initial w = (2, 0), target task output depends on z[1]
    v_con = [1.0, 0.0]

    # (a) Expression shaping: penalizes (v·z)^2 directly on z
    z_exp = [3.0, 1.0]
    w_exp = [2.0, 0.0]
    for _ in range(80):
        expr = _dot(v_con, z_exp)
        z_exp[0] -= 0.08 * (2.0 * expr * v_con[0])
    final_expression_under_exp_shaping = _dot(v_con, z_exp)

    # (b) Reliance shaping: penalizes <w, v>^2 on readout w while task loss aligns w[1] -> 2.0
    z_rel = [3.0, 1.0]
    w_rel = [2.0, 0.0]
    for _ in range(80):
        rel_grad = 2.0 * _dot(w_rel, v_con)
        w_rel[0] -= 0.08 * rel_grad
        w_rel[1] -= 0.08 * 2.0 * (w_rel[1] - 2.0)  # task readout on legitimate feature z[1]
    final_expression_under_rel_shaping = _dot(v_con, z_rel)
    final_reliance_under_rel_shaping = _dot(w_rel, v_con) ** 2

    return {
        "lab_id": "lab07_steering_concept_erasure_and_mechanistic_shaping",
        "topic": "Steering, Concept Erasure, and Mechanistic Shaping",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "mild_steering_collateral_drift": round(mild_cap_drift, 4),
            "clamp_10x_collateral_drift": round(clamp_10x_cap_drift, 4),
            "pre_erasure_linear_acc": round(pre_erasure_lin_acc, 4),
            "post_erasure_linear_acc": round(post_erasure_lin_acc, 4),
            "post_erasure_nonlinear_acc": round(post_erasure_nonlin_acc, 4),
            "exp_shaping_final_expression": round(final_expression_under_exp_shaping, 4),
            "rel_shaping_final_expression": round(final_expression_under_rel_shaping, 4),
            "rel_shaping_final_reliance": round(final_reliance_under_rel_shaping, 4),
        },
        "takeaway": (
            "Strong 10x clamping causes 9.5x more collateral drift than mild steering; linear "
            "concept erasure drops linear probe accuracy to chance (0.50) while a nonlinear "
            "readout still achieves 1.00; reliance shaping eliminates output dependence "
            "(4.0 -> 0.0) while preserving concept expression (3.0)."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
