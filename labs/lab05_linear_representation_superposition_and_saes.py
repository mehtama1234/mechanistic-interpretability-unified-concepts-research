#!/usr/bin/env python3
"""Lab 05: Linear Representation, Superposition, and Sparse Autoencoders.

Pure-Python stdlib deterministic verification of:
  1. Slide 25 non-orthogonal interference (60-degree overlap -> cos(60)=0.5 -> readout 1.5).
  2. Slide 26 Worked Example C: 3 features at 120 degrees in 2D (cos(120)=-0.5),
     comparing 1-sparse ReLU recovery vs 2-sparse collision error.
  3. Overcomplete sparse dictionary (SAE-style L1 soft-thresholding with unit-norm decoder)
     measuring reconstruction residual ("dark matter") and support recovery across sparsity.
"""
from __future__ import annotations

import json
import math
import random


def _dot(u: list[float], v: list[float]) -> float:
    return sum(a * b for a, b in zip(u, v))


def _add(u: list[float], v: list[float]) -> list[float]:
    return [a + b for a, b in zip(u, v)]


def _scale(u: list[float], s: float) -> list[float]:
    return [a * s for a in u]


def _sub(u: list[float], v: list[float]) -> list[float]:
    return [a - b for a, b in zip(u, v)]


def _norm2_sq(u: list[float]) -> float:
    return sum(a * a for a in u)


def _relu(x: float) -> float:
    return x if x > 0.0 else 0.0


def _soft_threshold(x: float, lam: float) -> float:
    return max(0.0, x - lam)


def _ista_encode(
    x: list[float],
    dictionary: list[list[float]],
    lam: float,
    steps: int = 40,
    lr: float = 0.25,
) -> list[float]:
    """Deterministic nonnegative sparse coding (L1-penalized SAE inference) with unit-norm decoder."""
    m = len(dictionary)
    d = len(x)
    code = [0.0] * m
    for _ in range(steps):
        recon = [0.0] * d
        for i in range(m):
            if code[i] != 0.0:
                for k in range(d):
                    recon[k] += code[i] * dictionary[i][k]
        err = _sub(recon, x)
        for i in range(m):
            grad = _dot(dictionary[i], err)
            code[i] = _soft_threshold(code[i] - lr * grad, lr * lam)
    return code


def simulate() -> dict:
    # 1. Slide 25: Two unit directions 60 degrees apart
    d_a = [1.0, 0.0]
    d_b = [math.cos(math.radians(60.0)), math.sin(math.radians(60.0))]
    h_60 = _add(d_a, d_b)
    readout_60_deg = _dot(d_a, h_60)

    # 2. Slide 26 Worked Example C: 3 unit features 120 degrees apart in 2D
    angles = [0.0, 120.0, 240.0]
    dirs_120 = [
        [math.cos(math.radians(a)), math.sin(math.radians(a))] for a in angles
    ]
    pairwise_cos_120 = _dot(dirs_120[0], dirs_120[1])

    # Only feature 2 active (index 1, strength 1.0)
    h_single = dirs_120[1]
    raw_read_f1_when_f2_active = _dot(dirs_120[0], h_single)
    relu_read_f1_when_f2_active = _relu(raw_read_f1_when_f2_active)
    single_active_errors = [
        abs(_relu(_dot(dirs_120[i], h_single)) - (1.0 if i == 1 else 0.0))
        for i in range(3)
    ]

    # Two features active simultaneously (indices 0 and 1, strength 1.0 each)
    h_pair = _add(dirs_120[0], dirs_120[1])
    pair_active_readouts = [_relu(_dot(dirs_120[i], h_pair)) for i in range(3)]
    pair_active_mean_err = sum(
        abs(pair_active_readouts[i] - (1.0 if i in (0, 1) else 0.0))
        for i in range(3)
    ) / 3.0

    # 3. Overcomplete SAE-style L1 recovery on synthetic 1-sparse vs 2-sparse 2D signals
    rng = random.Random(221)
    n_samples = 200
    lam = 0.08

    def eval_regime(k_active: int) -> tuple[float, float]:
        exact_support = 0
        total_err_sq = 0.0
        total_sig_sq = 0.0
        for _ in range(n_samples):
            idxs = rng.sample(range(3), k_active)
            amps = [0.0, 0.0, 0.0]
            for idx in idxs:
                amps[idx] = rng.uniform(0.8, 1.4)
            x = [0.0, 0.0]
            for i in range(3):
                x = _add(x, _scale(dirs_120[i], amps[i]))
            code = _ista_encode(x, dirs_120, lam=lam)
            recon = [0.0, 0.0]
            for i in range(3):
                recon = _add(recon, _scale(dirs_120[i], code[i]))
            total_err_sq += _norm2_sq(_sub(x, recon))
            total_sig_sq += _norm2_sq(x)
            recovered = {i for i, c in enumerate(code) if c > 0.15}
            if recovered == set(idxs):
                exact_support += 1
        return exact_support / n_samples, total_err_sq / total_sig_sq

    sae_1sparse_support_acc, sae_1sparse_dark_matter = eval_regime(1)
    sae_2sparse_support_acc, sae_2sparse_dark_matter = eval_regime(2)

    return {
        "lab_id": "lab05_linear_representation_superposition_and_saes",
        "topic": "Linear Representation, Superposition, and Sparse Autoencoders",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "interference_60deg_readout": round(readout_60_deg, 4),
            "superposition_120deg_cosine": round(pairwise_cos_120, 4),
            "worked_ex_c_raw_cross_talk": round(raw_read_f1_when_f2_active, 4),
            "worked_ex_c_relu_false_positive": round(relu_read_f1_when_f2_active, 4),
            "worked_ex_c_1active_max_err": round(max(single_active_errors), 4),
            "worked_ex_c_2active_mean_err": round(pair_active_mean_err, 4),
            "sae_1sparse_support_recovery": round(sae_1sparse_support_acc, 4),
            "sae_1sparse_dark_matter_ratio": round(sae_1sparse_dark_matter, 4),
            "sae_2sparse_support_recovery": round(sae_2sparse_support_acc, 4),
            "sae_2sparse_dark_matter_ratio": round(sae_2sparse_dark_matter, 4),
        },
        "takeaway": (
            "Three 120-degree features in 2D achieve zero false-positive readout error "
            "under ReLU when 1-sparse (cross-talk -0.5 -> 0.0), but suffer immediate "
            "collision distortion when 2-sparse; L1 sparse coding unpacks 1-sparse signals "
            "cleanly while leaving measurable residual error ('dark matter')."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
