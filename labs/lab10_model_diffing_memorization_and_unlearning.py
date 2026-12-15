#!/usr/bin/env python3
"""Lab 10: Model Diffing, Memorization, and Unlearning.

Pure-Python stdlib deterministic verification of:
  1. Base-vs-Chat Sparse Crosscoder Model Diffing (Anthropic, 2024/2025):
     Jointly decomposes base and chat activations using L1 sum of per-model
     decoder norms, cleanly separating shared features (relative chat norm ~0.50),
     chat-specific features (>0.90), and base-specific features (<0.10).
  2. Localized Rank-One Fact Edit (ROME) Ripple Failure vs. Counterfactual Memorization:
     A rank-one update W' = W + dv k^T / (k^T k) flips the exact target prompt
     ("Eiffel Tower -> Seattle") while leaving the related multi-hop association
     ("Eiffel Tower country -> France") untouched, and a rare-token paraphrase
     collapses a verbatim memorized continuation.
"""
from __future__ import annotations

import json
import math
import random


def _dot(u: list[float], v: list[float]) -> float:
    return sum(a * b for a, b in zip(u, v))


def _norm(u: list[float]) -> float:
    return math.sqrt(sum(a * a for a in u))


def _matvec(mat: list[list[float]], x: list[float]) -> list[float]:
    return [_dot(row, x) for row in mat]


def _cosine(u: list[float], v: list[float]) -> float:
    nu, nv = _norm(u), _norm(v)
    if nu < 1e-12 or nv < 1e-12:
        return 0.0
    return _dot(u, v) / (nu * nv)


def simulate() -> dict:
    # Part 1: Base-vs-Chat Sparse Crosscoder Model Diffing
    # 4D activation space in each model:
    # - True feature 0 (Shared): active in both base & chat along e0
    # - True feature 1 (Shared): active in both base & chat along e1
    # - True feature 2 (Chat-only refusal/persona): active only in chat along e2
    # - True feature 3 (Base-only raw completion): active only in base along e3
    rng = random.Random(2026)
    n_samples = 160
    d = 4
    m_latents = 4

    x_base: list[list[float]] = []
    x_chat: list[list[float]] = []
    for _ in range(n_samples):
        z0 = rng.uniform(0.5, 1.5) if rng.random() < 0.45 else 0.0
        z1 = rng.uniform(0.5, 1.5) if rng.random() < 0.45 else 0.0
        z2 = rng.uniform(0.6, 1.6) if rng.random() < 0.40 else 0.0  # chat-only
        z3 = rng.uniform(0.6, 1.6) if rng.random() < 0.40 else 0.0  # base-only
        x_base.append([z0, z1, 0.0, z3])
        x_chat.append([z0, z1, z2, 0.0])

    # Fit per-model decoders D_base, D_chat using known sparse codes (or identity-init
    # joint dictionary optimization with L1 sum of per-model decoder norms)
    # Initialize slightly perturbed decoders and optimize MSE + lam * (||d_b|| + ||d_c||)
    d_base = [[(1.0 if i == j else 0.05 * rng.gauss(0, 1)) for i in range(d)] for j in range(m_latents)]
    d_chat = [[(1.0 if i == j else 0.05 * rng.gauss(0, 1)) for i in range(d)] for j in range(m_latents)]

    lr = 0.08
    lam = 0.04
    for _ in range(120):
        gb = [[0.0] * d for _ in range(m_latents)]
        gc = [[0.0] * d for _ in range(m_latents)]
        for xb, xc in zip(x_base, x_chat):
            # Shared encoder reads concatenation: latent j activates if present in either model
            f = [max(xb[0], xc[0]), max(xb[1], xc[1]), max(xb[2], xc[2]), max(xb[3], xc[3])]
            rec_b = [sum(f[j] * d_base[j][i] for j in range(m_latents)) for i in range(d)]
            rec_c = [sum(f[j] * d_chat[j][i] for j in range(m_latents)) for i in range(d)]
            for j in range(m_latents):
                if f[j] <= 0.0:
                    continue
                for i in range(d):
                    gb[j][i] += 2.0 * (rec_b[i] - xb[i]) * f[j]
                    gc[j][i] += 2.0 * (rec_c[i] - xc[i]) * f[j]
        for j in range(m_latents):
            nb = max(_norm(d_base[j]), 1e-6)
            nc = max(_norm(d_chat[j]), 1e-6)
            for i in range(d):
                # L1 sum of decoder norms penalty: d/dd_m ||d_m||_2 = d_m / ||d_m||_2
                d_base[j][i] -= lr * (gb[j][i] / n_samples + lam * d_base[j][i] / nb)
                d_chat[j][i] -= lr * (gc[j][i] / n_samples + lam * d_chat[j][i] / nc)

    rel_chat_norms = []
    for j in range(m_latents):
        nb = _norm(d_base[j])
        nc = _norm(d_chat[j])
        rel_chat_norms.append(nc / max(nb + nc, 1e-9))

    # Part 2: Localized Rank-One Model Edit (ROME) vs. Multi-Hop Ripple & Memorization
    # Keys in R^4:
    # k_city:    "The Eiffel Tower is in" -> value v_paris = [1, 0, 0, 0]
    # k_country: "What country is the Eiffel Tower in?" -> value v_france = [0, 1, 0, 0]
    # k_memo:    Exact rare verbatim prefix -> value v_excerpt = [0, 0, 1, 0]
    # k_paraphr: Paraphrased prefix (low overlap with exact rare trigger)
    k_city = [1.0, 0.0, 0.0, 0.0]
    k_country = [0.0, 1.0, 0.0, 0.0]
    k_memo = [0.0, 0.0, 1.0, 0.0]
    k_paraphrase = [0.0, 0.0, 0.15, 0.9887]

    v_paris = [1.0, 0.0, 0.0, 0.0]
    v_france = [0.0, 1.0, 0.0, 0.0]
    v_seattle = [0.0, 0.0, 0.0, 1.0]
    v_usa = [0.0, -1.0, 0.0, 1.0]
    v_excerpt = [0.0, 0.0, 1.0, 0.0]

    # Initial associative MLP weight matrix W = I_4
    w_init = [[1.0 if i == j else 0.0 for j in range(4)] for i in range(4)]

    # ROME rank-one edit: update W at k_city so W_edit @ k_city == v_seattle
    cur_val = _matvec(w_init, k_city)
    dv = [v_seattle[i] - cur_val[i] for i in range(4)]
    denom = _dot(k_city, k_city)
    w_edit = [
        [w_init[i][j] + dv[i] * k_city[j] / denom for j in range(4)]
        for i in range(4)
    ]

    exact_city_to_seattle_sim = _cosine(_matvec(w_edit, k_city), v_seattle)
    multihop_country_still_france_sim = _cosine(_matvec(w_edit, k_country), v_france)
    multihop_country_updated_usa_sim = _cosine(_matvec(w_edit, k_country), v_usa)

    # Counterfactual memorization: exact rare trigger vs paraphrased trigger
    memo_exact_score = _dot(_matvec(w_init, k_memo), v_excerpt)
    memo_paraphrase_score = _dot(_matvec(w_init, k_paraphrase), v_excerpt)

    return {
        "lab_id": "lab10_model_diffing_memorization_and_unlearning",
        "topic": "Model Diffing, Memorization, and Unlearning",
        "fundamental_limit": "sample_support",
        "metrics": {
            "crosscoder_shared_feat0_chat_ratio": round(rel_chat_norms[0], 4),
            "crosscoder_shared_feat1_chat_ratio": round(rel_chat_norms[1], 4),
            "crosscoder_chat_only_feat2_chat_ratio": round(rel_chat_norms[2], 4),
            "crosscoder_base_only_feat3_chat_ratio": round(rel_chat_norms[3], 4),
            "rome_exact_prompt_seattle_cos": round(exact_city_to_seattle_sim, 4),
            "rome_multihop_still_france_cos": round(multihop_country_still_france_sim, 4),
            "rome_multihop_updated_usa_cos": round(multihop_country_updated_usa_sim, 4),
            "memorization_exact_trigger_score": round(memo_exact_score, 4),
            "memorization_paraphrase_trigger_score": round(memo_paraphrase_score, 4),
        },
        "takeaway": (
            f"The L1-norm-sum sparse crosscoder cleanly separates shared features (chat norm ratio "
            f"{rel_chat_norms[0]:.2f}, {rel_chat_norms[1]:.2f}) from chat-only ({rel_chat_norms[2]:.2f}) "
            f"and base-only ({rel_chat_norms[3]:.2f}) latents. A rank-one ROME edit flips the exact city "
            f"prompt to Seattle (cos={exact_city_to_seattle_sim:.2f}) while leaving the multi-hop country "
            f"query stuck on France (cos={multihop_country_still_france_sim:.2f}), and verbatim memorization "
            f"drops from {memo_exact_score:.2f} to {memo_paraphrase_score:.2f} when the exact trigger is paraphrased."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
