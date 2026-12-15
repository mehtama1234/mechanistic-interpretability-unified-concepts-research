#!/usr/bin/env python3
"""Lab 11: Hidden-State Decoding and Feature Geometry.

Pure-Python stdlib deterministic verification of:
  1. Patchscopes Inspection Prompt vs. Logit Lens (and Null-Vector Hallucination Control):
     An intermediate layer stores entity representations in a rotated coordinate frame
     not aligned with the final unembedding matrix W_U. Logit Lens fails on early/middle
     activations, whereas a Patchscopes contextual decoder recovers entity identity—and
     a null/random-vector control verifies the decoder is reading signal rather than prior.
  2. 2D Circular Feature Manifold vs. 1D Linear Probe:
     Twelve cyclic concepts (months 0..11) sit on a 2D circle (cos theta, sin theta)
     embedded in R^6. A 1D linear readout collapses symmetric opposite months onto the
     same scalar shadow, whereas a 2D subspace readout recovers exact months near 100%.
"""
from __future__ import annotations

import json
import math
import random


def _dot(u: list[float], v: list[float]) -> float:
    return sum(a * b for a, b in zip(u, v))


def _matvec(mat: list[list[float]], x: list[float]) -> list[float]:
    return [_dot(row, x) for row in mat]


def _transpose(mat: list[list[float]]) -> list[list[float]]:
    return [[mat[r][c] for r in range(len(mat))] for c in range(len(mat[0]))]


def _fit_ridge_1d(xs: list[list[float]], ys: list[float], reg: float = 1e-2) -> list[float]:
    """Closed-form Gauss-Jordan ridge regression for small d."""
    d = len(xs[0])
    # A = X^T X + reg * I, b = X^T y
    a = [[(reg if i == j else 0.0) for j in range(d)] for i in range(d)]
    b = [0.0] * d
    for x, y in zip(xs, ys):
        for i in range(d):
            b[i] += x[i] * y
            for j in range(d):
                a[i][j] += x[i] * x[j]

    # Gauss-Jordan elimination on [A | b]
    aug = [a[i] + [b[i]] for i in range(d)]
    for col in range(d):
        piv = max(range(col, d), key=lambda r: abs(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        div = aug[col][col]
        for j in range(col, d + 1):
            aug[col][j] /= div
        for r in range(d):
            if r != col:
                fac = aug[r][col]
                for j in range(col, d + 1):
                    aug[r][j] -= fac * aug[col][j]
    return [aug[i][d] for i in range(d)]


def simulate() -> dict:
    rng = random.Random(2026)

    # Part 1: Patchscopes Contextual Decoder vs. Logit Lens (4 entities in R^4)
    # Final unembedding basis W_U = I_4 (rows = entity output tokens).
    # At intermediate layer L, entity states are stored in a rotated frame R (75 deg in planes (0,1) and (2,3)).
    phi = math.radians(75.0)
    c, s = math.cos(phi), math.sin(phi)
    rot_mid = [
        [c, -s, 0.0, 0.0],
        [s, c, 0.0, 0.0],
        [0.0, 0.0, c, -s],
        [0.0, 0.0, s, c],
    ]
    rot_inv = _transpose(rot_mid)  # Target model contextual decoder aligns mid-layer frame

    n_ent_trials = 120
    logit_lens_ok = 0
    patchscopes_ok = 0
    null_control_ok = 0

    for i in range(n_ent_trials):
        ent = i % 4
        e_vec = [1.0 if k == ent else 0.0 for k in range(4)]
        # Intermediate hidden state h_mid = R @ e_vec + small noise
        h_mid = [v + rng.gauss(0.0, 0.15) for v in _matvec(rot_mid, e_vec)]

        # Logit Lens projects h_mid directly onto W_U = I_4
        pred_ll = max(range(4), key=lambda k: h_mid[k])
        if pred_ll == ent:
            logit_lens_ok += 1

        # Patchscopes patches h_mid into target inspection prompt (applies aligned contextual map)
        decoded = _matvec(rot_inv, h_mid)
        pred_ps = max(range(4), key=lambda k: decoded[k])
        if pred_ps == ent:
            patchscopes_ok += 1

        # Null/random-vector control into the exact same Patchscopes decoder
        h_null = [rng.gauss(0.0, 0.5) for _ in range(4)]
        decoded_null = _matvec(rot_inv, h_null)
        pred_null = max(range(4), key=lambda k: decoded_null[k])
        if pred_null == ent:
            null_control_ok += 1

    ll_acc = logit_lens_ok / float(n_ent_trials)
    ps_acc = patchscopes_ok / float(n_ent_trials)
    null_acc = null_control_ok / float(n_ent_trials)

    # Part 2: 2D Circular Feature Manifold (12 months) vs. 1D Linear Probe
    # Embed 12 months on a 2D circle in R^6: (cos theta, sin theta) in rotated plane + noise
    xs_train: list[list[float]] = []
    ms_train: list[int] = []
    xs_test: list[list[float]] = []
    ms_test: list[int] = []

    for split_xs, split_ms, repeats in [(xs_train, ms_train, 20), (xs_test, ms_test, 20)]:
        for _ in range(repeats):
            for m in range(12):
                theta = 2.0 * math.pi * m / 12.0
                u = math.cos(theta)
                v = math.sin(theta)
                # Embed circle obliquely across dimensions 0..3 plus nuisance noise in 4..5
                vec = [
                    0.8 * u + 0.6 * v + rng.gauss(0.0, 0.12),
                    -0.6 * u + 0.8 * v + rng.gauss(0.0, 0.12),
                    0.5 * u - 0.5 * v + rng.gauss(0.0, 0.12),
                    0.5 * u + 0.5 * v + rng.gauss(0.0, 0.12),
                    rng.gauss(0.0, 0.4),
                    rng.gauss(0.0, 0.4),
                ]
                split_xs.append(vec)
                split_ms.append(m)

    # 1D linear probe predicting scalar month index m directly (plus bias via appended 1.0)
    xs_tr_b = [x + [1.0] for x in xs_train]
    xs_te_b = [x + [1.0] for x in xs_test]
    w_1d = _fit_ridge_1d(xs_tr_b, [float(m) for m in ms_train])

    # 2D circular subspace probe predicting (cos theta, sin theta)
    w_cos = _fit_ridge_1d(xs_tr_b, [math.cos(2.0 * math.pi * m / 12.0) for m in ms_train])
    w_sin = _fit_ridge_1d(xs_tr_b, [math.sin(2.0 * math.pi * m / 12.0) for m in ms_train])

    probe_1d_ok = 0
    probe_2d_ok = 0
    for x, m in zip(xs_te_b, ms_test):
        pred_1d = int(round(_dot(w_1d, x))) % 12
        if pred_1d == m:
            probe_1d_ok += 1

        ch = _dot(w_cos, x)
        sh = _dot(w_sin, x)
        ang = math.atan2(sh, ch)
        if ang < 0.0:
            ang += 2.0 * math.pi
        pred_2d = int(round(ang / (2.0 * math.pi / 12.0))) % 12
        if pred_2d == m:
            probe_2d_ok += 1

    acc_1d = probe_1d_ok / float(len(ms_test))
    acc_2d = probe_2d_ok / float(len(ms_test))

    return {
        "lab_id": "lab11_hidden_state_decoding_and_feature_geometry",
        "topic": "Hidden-State Decoding and Feature Geometry",
        "fundamental_limit": "information",
        "metrics": {
            "logit_lens_rotated_midlayer_acc": round(ll_acc, 4),
            "patchscopes_contextual_decoder_acc": round(ps_acc, 4),
            "patchscopes_null_vector_control_acc": round(null_acc, 4),
            "circular_months_1d_linear_probe_acc": round(acc_1d, 4),
            "circular_months_2d_subspace_probe_acc": round(acc_2d, 4),
        },
        "takeaway": (
            f"On rotated middle-layer states, raw Logit Lens collapses to {ll_acc:.3f} accuracy, while "
            f"Patchscopes contextual decoding recovers {ps_acc:.3f} (vs. {null_acc:.3f} on random-vector "
            f"null controls). On 12 cyclic months embedded on a 2D circle, a 1D linear probe stalls at "
            f"{acc_1d:.3f} because opposite angles cast the same shadow, whereas a 2D subspace readout "
            f"recovers {acc_2d:.3f} exact-month accuracy."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
