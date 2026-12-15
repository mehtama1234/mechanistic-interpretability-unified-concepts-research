"""Lab 02: Residual Stream Additivity, QK/OV Attention Sharpness, Logit Lens, and Frozen-LN DLA.

Pure Python standard-library Zero-GPU simulation verifying:
1. Worked Example B (Slide 10): QK scores 4.0 vs 2.0 yield softmax weights 0.8808 vs 0.1192.
2. Residual stream additivity + frozen LayerNorm scale gives exact Direct Logit Attribution
   conservation: sum(component_DLA) + embed_DLA == final_LD (error < 1e-12).
3. Uncalibrated Logit Lens peak distortion: a smaller intermediate vector norm at Layer 9
   amplifies LN_f(x^(9)) well above the final Layer 11 logit difference even before negative
   name movers subtract logits.
"""
from __future__ import annotations

import math
from typing import Any


def dot(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def vec_add(a: list[float], b: list[float]) -> list[float]:
    return [x + y for x, y in zip(a, b)]


def layer_norm(x: list[float], eps: float = 1e-5) -> tuple[list[float], float, float]:
    mean = sum(x) / len(x)
    var = sum((v - mean) ** 2 for v in x) / len(x)
    std = math.sqrt(var + eps)
    return [(v - mean) / std for v in x], mean, std


def softmax2(s1: float, s2: float) -> tuple[float, float]:
    m = max(s1, s2)
    e1, e2 = math.exp(s1 - m), math.exp(s2 - m)
    z = e1 + e2
    return e1 / z, e2 / z


def simulate() -> dict[str, Any]:
    # 1. Worked Example B (Slide 10): QK score gap of 2.0 (4.0 vs 2.0)
    w_mary, w_john = softmax2(4.0, 2.0)

    # 2. 4-D residual stream at END with unembedding difference u = W_U[Mary] - W_U[John]
    #    Using zero-mean u = [1, -1, 0, 0] so mean subtraction drops out cleanly under frozen std.
    u = [1.0, -1.0, 0.0, 0.0]

    # Starting embedding x0 has small norm and neutral Mary-vs-John balance
    x0 = [0.05, 0.05, 0.20, -0.30]

    # OV writes by key heads (mirroring Slide 12 roles: 9.9, 9.6, 10.0 positive; 10.7, 11.10 negative;
    # plus late MLP/residual norm growth along orthogonal dimensions [2, 3])
    v_mary = [1.0, -1.0, 0.0, 0.0]
    v_john = [-1.0, 1.0, 0.0, 0.0]
    # Head 9.9 uses QK weights (w_mary, w_john) to copy OV values
    head_9_9_raw = [w_mary * vm + w_john * vj for vm, vj in zip(v_mary, v_john)]
    # Scale head writes to illustrate DLA decomposition
    components: dict[str, list[float]] = {
        "embed_x0": x0,
        "head_8_6_s_inhibition_direct": [0.0, 0.0, 0.40, -0.40],  # indirect role -> zero direct push along u
        "head_9_9_name_mover": [2.0 * v for v in head_9_9_raw],
        "head_9_6_name_mover": [0.78, -0.78, 0.10, -0.10],
        "head_10_0_name_mover": [0.45, -0.45, 0.10, -0.10],
        "head_10_7_neg_name_mover": [-1.42, 1.42, 0.90, -0.90],
        "head_11_10_neg_name_mover": [-0.57, 0.57, 1.10, -1.10],
        "late_mlps_norm_growth": [0.0, 0.0, 2.20, -2.20],
    }

    # Build intermediate residual stream after Layer 9 vs final Layer 11
    x_after_l8 = vec_add(components["embed_x0"], components["head_8_6_s_inhibition_direct"])
    x_after_l9 = vec_add(vec_add(x_after_l8, components["head_9_9_name_mover"]), components["head_9_6_name_mover"])

    x_final = [0.0, 0.0, 0.0, 0.0]
    for vec in components.values():
        x_final = vec_add(x_final, vec)

    # Logit lens after L8, L9, and Final (each independently normalized by LN_f!)
    ln_l8, _, std_l8 = layer_norm(x_after_l8)
    ln_l9, _, std_l9 = layer_norm(x_after_l9)
    ln_final, _, std_final = layer_norm(x_final)

    logit_lens_l8 = dot(u, ln_l8)
    logit_lens_l9 = dot(u, ln_l9)
    final_ld = dot(u, ln_final)

    # Frozen-LayerNorm DLA: hold final std_final fixed (mean cancels because sum(u) == 0)
    dla = {name: dot(u, vec) / std_final for name, vec in components.items()}
    dla_sum = sum(dla.values())
    conservation_error = abs(dla_sum - final_ld)

    return {
        "lab_id": "lab02_residual_stream_and_qk_ov_circuits",
        "topic": "Residual Stream, QK/OV Circuits, Logit Lens, and Frozen-LN DLA",
        "fundamental_limit": "information",
        "metrics": {
            "worked_example_b_weight_mary": round(w_mary, 4),
            "worked_example_b_weight_john": round(w_john, 4),
            "logit_lens_after_l8": round(logit_lens_l8, 4),
            "logit_lens_after_l9_peak": round(logit_lens_l9, 4),
            "final_ld_after_l11": round(final_ld, 4),
            "l9_std_vs_final_std_ratio": round(std_l9 / std_final, 4),
            "dla_head_8_6_direct": round(dla["head_8_6_s_inhibition_direct"], 4),
            "dla_head_9_9": round(dla["head_9_9_name_mover"], 4),
            "dla_head_10_7": round(dla["head_10_7_neg_name_mover"], 4),
            "dla_sum_vs_final_ld_error": round(conservation_error, 12),
        },
        "takeaway": (
            "A 2-point QK score gap sends 88.1% attention weight to Mary; freezing final LayerNorm scale "
            "recovers exact additive DLA conservation (error 0.0), while uncalibrated Logit Lens inflates "
            "the Layer 9 peak due to smaller intermediate vector norm and DLA gives zero credit to indirect S-inhibition."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
