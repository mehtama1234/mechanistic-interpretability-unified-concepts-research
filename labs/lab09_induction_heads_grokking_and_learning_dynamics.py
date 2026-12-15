#!/usr/bin/env python3
"""Lab 09: Induction Heads, Grokking, and Learning Dynamics.

Pure-Python stdlib deterministic verification of:
  1. Nanda et al. (2022/2023) Modular Addition Fourier Multiplication Algorithm:
     Exact trigonometric embeddings cos(w_k x), sin(w_k x), angle-addition identities,
     and DFT unembedding projection for (a + b) mod P (P = 23).
  2. Weight-Decay Grokking Phase Transition (Feedback / Delay Limit):
     A fast high-norm memorization circuit saturates training accuracy immediately
     while test accuracy stays at chance; underneath, a lower-norm Fourier circuit
     forms continuously (visible via restricted Fourier loss) until weight decay
     cleans up the memorizing weights and triggers a sharp test-accuracy jump.
"""
from __future__ import annotations

import json
import math
import random


def _softmax_prob(logits: list[float], target: int) -> float:
    m = max(logits)
    exps = [math.exp(v - m) for v in logits]
    return exps[target] / sum(exps)


def _fourier_logits(a: int, b: int, p: int, freqs: list[int], scale: float = 1.0) -> list[float]:
    """Compute modular addition logits via Nanda et al. trigonometric identities."""
    cos_ab = []
    sin_ab = []
    for k in freqs:
        w = 2.0 * math.pi * k / p
        ca, sa = math.cos(w * a), math.sin(w * a)
        cb, sb = math.cos(w * b), math.sin(w * b)
        # Angle-addition identities implemented by MLP nonlinearities
        cos_ab.append(ca * cb - sa * sb)
        sin_ab.append(sa * cb + ca * sb)

    logits = []
    for c in range(p):
        val = 0.0
        for idx, k in enumerate(freqs):
            w = 2.0 * math.pi * k / p
            val += cos_ab[idx] * math.cos(w * c) + sin_ab[idx] * math.sin(w * c)
        logits.append(scale * val)
    return logits


def simulate() -> dict:
    p = 23
    freqs = [1, 3, 7]

    # Part 1: Verify exact Fourier Multiplication Algorithm across all P^2 pairs
    correct = 0
    margins: list[float] = []
    for a in range(p):
        for b in range(p):
            target = (a + b) % p
            logits = _fourier_logits(a, b, p, freqs, scale=1.0)
            pred = max(range(p), key=lambda c: logits[c])
            if pred == target:
                correct += 1
            sorted_vals = sorted(logits, reverse=True)
            margins.append(sorted_vals[0] - sorted_vals[1])

    fourier_full_acc = correct / float(p * p)
    fourier_mean_margin = sum(margins) / float(len(margins))

    # Part 2: Weight-decay grokking dynamics (Memorization -> Circuit Formation -> Cleanup)
    rng = random.Random(2026)
    all_pairs = [(a, b) for a in range(p) for b in range(p)]
    rng.shuffle(all_pairs)
    split = len(all_pairs) // 2
    train_pairs = all_pairs[:split]
    test_pairs = all_pairs[split:]
    train_set = set(train_pairs)

    # Precompute deterministic noisy memorization logits on test pairs (random lookup)
    mem_noise_logits: dict[tuple[int, int], list[float]] = {}
    for pair in test_pairs:
        mem_noise_logits[pair] = [rng.gauss(0.0, 1.0) for _ in range(p)]

    # Simulate 120 optimization epochs with two competing subnetworks:
    # - Memorization amplitude g_mem (high parameter norm cost = 4.0 * g_mem)
    # - Fourier circuit amplitude g_four (low parameter norm cost = 1.0 * g_four)
    # Memorization grows fast early; Fourier grows slowly; weight decay shrinks
    # the higher-norm memorization circuit once training loss is saturated.
    eval_steps = [10, 40, 70, 100, 120]
    snapshots: dict[int, dict[str, float]] = {}

    for step in range(1, 121):
        # Smooth analytical trajectory mirroring Nanda et al.'s 3 phases:
        # Phase 1 (1-30): g_mem rises fast to ~5.0; g_four starts tiny (~0.15)
        # Phase 2 (31-75): g_four grows steadily underneath while g_mem slowly decays
        # Phase 3 (76-120): weight decay cleans up g_mem toward 0, g_four dominates
        g_mem = 5.2 * (1.0 - math.exp(-step / 5.0)) * (1.0 / (1.0 + math.exp((step - 78.0) / 7.5)))
        g_four = 2.6 / (1.0 + math.exp(-(step - 58.0) / 11.0))

        if step in eval_steps:
            # Evaluate training accuracy, test accuracy, and internal restricted Fourier loss
            train_ok = 0
            for a, b in train_pairs:
                t = (a + b) % p
                fl = _fourier_logits(a, b, p, freqs, scale=g_four)
                logits = [fl[c] + (g_mem if c == t else 0.0) for c in range(p)]
                if max(range(p), key=lambda c: logits[c]) == t:
                    train_ok += 1

            test_ok = 0
            restricted_nll = 0.0
            for a, b in test_pairs:
                t = (a + b) % p
                fl = _fourier_logits(a, b, p, freqs, scale=g_four)
                # Restricted loss uses ONLY the Fourier circuit (internal progress measure)
                p_rest = _softmax_prob(fl, t)
                restricted_nll += -math.log(max(p_rest, 1e-12))
                # Full model adds memorizing lookup noise on unseen pairs
                noise = mem_noise_logits[(a, b)]
                logits = [fl[c] + g_mem * noise[c] for c in range(p)]
                if max(range(p), key=lambda c: logits[c]) == t:
                    test_ok += 1

            snapshots[step] = {
                "train_acc": round(train_ok / float(len(train_pairs)), 4),
                "test_acc": round(test_ok / float(len(test_pairs)), 4),
                "restricted_fourier_loss": round(restricted_nll / float(len(test_pairs)), 4),
                "mem_weight_norm": round(4.0 * g_mem, 3),
                "fourier_weight_norm": round(1.0 * g_four, 3),
            }

    return {
        "lab_id": "lab09_induction_heads_grokking_and_learning_dynamics",
        "topic": "Induction Heads, Grokking, and Learning Dynamics",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "modulus_p": p,
            "fourier_exact_all_pairs_acc": round(fourier_full_acc, 4),
            "fourier_mean_logit_margin": round(fourier_mean_margin, 4),
            "step10_train_acc": snapshots[10]["train_acc"],
            "step10_test_acc": snapshots[10]["test_acc"],
            "step10_restricted_fourier_loss": snapshots[10]["restricted_fourier_loss"],
            "step40_test_acc": snapshots[40]["test_acc"],
            "step40_restricted_fourier_loss": snapshots[40]["restricted_fourier_loss"],
            "step70_test_acc": snapshots[70]["test_acc"],
            "step70_restricted_fourier_loss": snapshots[70]["restricted_fourier_loss"],
            "step120_test_acc": snapshots[120]["test_acc"],
            "step120_restricted_fourier_loss": snapshots[120]["restricted_fourier_loss"],
            "step10_mem_weight_norm": snapshots[10]["mem_weight_norm"],
            "step120_mem_weight_norm": snapshots[120]["mem_weight_norm"],
        },
        "takeaway": (
            f"The 3-frequency Fourier Multiplication circuit solves 100% of all {p*p} modular addition pairs "
            f"(mean logit margin {fourier_mean_margin:.3f}). During simulated weight-decay grokking, "
            f"train accuracy hits {snapshots[10]['train_acc']:.2f} by step 10 while test accuracy stays near "
            f"{snapshots[10]['test_acc']:.2f} through step 40 ({snapshots[40]['test_acc']:.2f}); yet internal "
            f"restricted Fourier loss is already dropping ({snapshots[10]['restricted_fourier_loss']:.3f} -> "
            f"{snapshots[70]['restricted_fourier_loss']:.3f}) before cleanup cuts memorization norm "
            f"({snapshots[10]['mem_weight_norm']:.2f} -> {snapshots[120]['mem_weight_norm']:.2f}) and "
            f"test accuracy snaps to {snapshots[120]['test_acc']:.2f}."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
