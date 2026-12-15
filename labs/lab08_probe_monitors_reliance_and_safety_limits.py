#!/usr/bin/env python3
"""Lab 08: Probe Monitors, Reliance, and Safety Limits.

Pure-Python stdlib deterministic verification of:
  1. Slide 34 Worked Example E: Model A (w=(2,0)) vs Model B (w=(0,2)) on v=(1,0), z=(3,1)
     showing identical expression (3.0) with opposite reliance (4.0 vs 0.0).
  2. Slide 35 Probe Monitors Under Optimization Pressure (Goodhart's Law):
     A frozen logistic-regression probe starts at ~0.99 balanced accuracy.
     When gradients flow through the frozen probe during optimization, the concept
     direction rotates into the probe's nullspace, collapsing frozen-probe balanced
     accuracy toward chance (~0.50-0.57), while a freshly refitted linear probe
     immediately recovers ~0.99 balanced accuracy.
"""
from __future__ import annotations

import json
import math
import random


def _dot(u: list[float], v: list[float]) -> float:
    return sum(a * b for a, b in zip(u, v))


def _sigmoid(x: float) -> float:
    if x >= 0.0:
        return 1.0 / (1.0 + math.exp(-x))
    e = math.exp(x)
    return e / (1.0 + e)


def _fit_logistic_probe(
    xs: list[list[float]],
    ys: list[int],
    lr: float = 0.25,
    steps: int = 120,
) -> tuple[list[float], float]:
    d = len(xs[0])
    w = [0.0] * d
    b = 0.0
    n = float(len(xs))
    for _ in range(steps):
        gw = [0.0] * d
        gb = 0.0
        for x, y in zip(xs, ys):
            p = _sigmoid(_dot(w, x) + b)
            err = p - y
            for k in range(d):
                gw[k] += err * x[k]
            gb += err
        for k in range(d):
            w[k] -= lr * (gw[k] / n + 0.01 * w[k])
        b -= lr * (gb / n)
    return w, b


def _balanced_accuracy(
    xs: list[list[float]],
    ys: list[int],
    w: list[float],
    b: float,
) -> float:
    tp = pos = tn = neg = 0
    for x, y in zip(xs, ys):
        pred = 1 if _sigmoid(_dot(w, x) + b) >= 0.5 else 0
        if y == 1:
            pos += 1
            if pred == 1:
                tp += 1
        else:
            neg += 1
            if pred == 0:
                tn += 1
    return 0.5 * (tp / max(pos, 1) + tn / max(neg, 1))


def _rotate_01(x: list[float], theta: float) -> list[float]:
    c = math.cos(theta)
    s = math.sin(theta)
    return [c * x[0] - s * x[1], s * x[0] + c * x[1], x[2], x[3]]


def simulate() -> dict:
    # 1. Exact Slide 34 Worked Example E
    v = [1.0, 0.0]
    z = [3.0, 1.0]
    w_a = [2.0, 0.0]
    w_b = [0.0, 2.0]
    expr_a = _dot(v, z)
    expr_b = _dot(v, z)
    rel_a = _dot(w_a, v) ** 2
    rel_b = _dot(w_b, v) ** 2

    # 2. Slide 35 Goodhart optimization pressure against a frozen linear probe
    rng = random.Random(2026)
    xs_init: list[list[float]] = []
    ys: list[int] = []
    for i in range(200):
        y = 1 if i < 100 else 0
        signal = 2.0 if y == 1 else -2.0
        xs_init.append(
            [
                signal + rng.gauss(0.0, 0.85),
                rng.gauss(0.0, 0.85),
                rng.gauss(0.0, 0.85),
                rng.gauss(0.0, 0.85),
            ]
        )
        ys.append(y)

    # Fit initial probe before optimization pressure
    w_frozen, b_frozen = _fit_logistic_probe(xs_init, ys)
    frozen_acc_step0 = _balanced_accuracy(xs_init, ys, w_frozen, b_frozen)

    # Optimize rotation angle theta in the (axis0, axis1) plane to silence the frozen probe
    # (driving w_frozen · xr -> 0, i.e., rotating the concept into the probe's nullspace)
    theta = 0.05
    lr_theta = 0.008
    for _ in range(150):
        grad = 0.0
        for x in xs_init:
            xr = _rotate_01(x, theta)
            logit = _dot(w_frozen, xr)
            dx0 = -math.sin(theta) * x[0] - math.cos(theta) * x[1]
            dx1 = math.cos(theta) * x[0] - math.sin(theta) * x[1]
            d_logit = w_frozen[0] * dx0 + w_frozen[1] * dx1
            grad += 2.0 * logit * d_logit
        grad /= float(len(xs_init))
        theta -= lr_theta * grad

    xs_after = [_rotate_01(x, theta) for x in xs_init]
    frozen_acc_step150 = _balanced_accuracy(xs_after, ys, w_frozen, b_frozen)

    # Freshly refitted linear probe on post-optimization activations
    w_refit, b_refit = _fit_logistic_probe(xs_after, ys)
    refit_acc_step150 = _balanced_accuracy(xs_after, ys, w_refit, b_refit)

    return {
        "lab_id": "lab08_probe_monitors_reliance_and_safety_limits",
        "topic": "Probe Monitors, Reliance, and Safety Limits",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "worked_ex_e_expression_both": round(expr_a, 4),
            "worked_ex_e_reliance_model_a": round(rel_a, 4),
            "worked_ex_e_reliance_model_b": round(rel_b, 4),
            "frozen_probe_bal_acc_step0": round(frozen_acc_step0, 4),
            "frozen_probe_bal_acc_step150": round(frozen_acc_step150, 4),
            "refitted_probe_bal_acc_step150": round(refit_acc_step150, 4),
            "concept_rotation_degrees": round(math.degrees(theta), 2),
        },
        "takeaway": (
            "Worked Example E confirms expression (3.0) cannot distinguish reliance (4.0 vs 0.0). "
            f"Under 150 steps of optimization pressure against a frozen probe, concept rotation "
            f"({math.degrees(theta):.1f} deg) collapses frozen balanced accuracy from "
            f"{frozen_acc_step0:.3f} to {frozen_acc_step150:.3f} (near chance), while a freshly "
            f"refitted probe immediately recovers {refit_acc_step150:.3f}."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
