#!/usr/bin/env python3
"""Lab 06: Transcoders, Crosscoders, and Attribution Graphs.

Pure-Python stdlib deterministic verification of:
  1. Two-layer multi-hop factual computation ("capital of state containing Dallas"
     -> intermediate "Texas" feature -> "Austin" logit).
  2. Sparse transcoder replacement of MLP blocks enabling direct feature-to-feature
     attribution edge calculation and pruned attribution graphs.
  3. Causal ablation verification vs "dark matter" residual bypass: comparing
     low dark-matter regime (faithful graph) vs high dark-matter regime (unfaithful graph).
"""
from __future__ import annotations

import json


def _dot(u: list[float], v: list[float]) -> float:
    return sum(a * b for a, b in zip(u, v))


def _matvec(mat: list[list[float]], v: list[float]) -> list[float]:
    return [_dot(row, v) for row in mat]


def _relu(xs: list[float]) -> list[float]:
    return [x if x > 0.0 else 0.0 for x in xs]


def _run_two_hop_circuit(
    dark_matter_weight: float,
    ablate_texas: bool = False,
) -> dict[str, float]:
    """Simulate a 2-layer sparse transcoder + optional unmodeled dark-matter bypass.

    Input features (3): [f_dallas, f_capital_query, f_distractor_noise]
    Layer 1 transcoder sparse features (3): [f_texas, f_city_type, f_noise_1]
    Layer 2 transcoder sparse features (2): [f_austin_dir, f_other_city]
    """
    x_in = [1.0, 1.0, 0.25]  # "capital of the state containing Dallas" + mild distractor

    # Layer 1 transcoder encoder (maps input -> Layer 1 sparse features)
    w_enc1 = [
        [1.10, 0.20, 0.00],  # f_texas strongly driven by f_dallas
        [0.10, 0.90, 0.00],  # f_city_type driven by f_capital_query
        [0.05, 0.05, 0.80],  # f_noise_1 driven by distractor
    ]
    b_enc1 = [-0.10, -0.10, -0.10]
    f1 = _relu([_dot(w_enc1[i], x_in) + b_enc1[i] for i in range(3)])

    # Direct causal intervention: ablate intermediate "Texas" feature
    f1_intervened = list(f1)
    if ablate_texas:
        f1_intervened[0] = 0.0

    # Layer 1 transcoder decoder -> Layer 2 transcoder encoder virtual weights (M = W_enc2 @ W_dec1)
    # Transcoder property: linear composition between Layer 1 features and Layer 2 features!
    virtual_edge_1_to_2 = [
        [1.40, 0.35, 0.02],  # f_austin_dir receives strong edge from f_texas + query
        [0.05, 0.15, 0.60],  # f_other_city receives weak noise
    ]
    b_enc2 = [-0.15, -0.10]
    f2_pre = [
        _dot(virtual_edge_1_to_2[j], f1_intervened) + b_enc2[j]
        for j in range(2)
    ]
    f2 = _relu(f2_pre)

    # Readout to "Austin" logit from transcoder path
    w_unembed_austin = [1.50, -0.20]
    transcoder_logit = _dot(w_unembed_austin, f2)

    # Unmodeled "dark matter" residual path directly from input (bypasses transcoder nodes)
    dark_matter_logit = dark_matter_weight * (2.20 * x_in[0] + 0.80 * x_in[1])

    total_logit = transcoder_logit + dark_matter_logit

    # Attribution edge weight along the pruned path: Dallas -> Texas -> Austin
    gate_austin = 1.0 if f2_pre[0] > 0.0 else 0.0
    edge_dallas_to_texas = x_in[0] * w_enc1[0][0]
    edge_texas_to_austin_logit = (
        f1[0] * virtual_edge_1_to_2[0][0] * gate_austin * w_unembed_austin[0]
    )

    return {
        "f_texas": f1[0],
        "f_austin": f2[0],
        "transcoder_logit": transcoder_logit,
        "dark_matter_logit": dark_matter_logit,
        "total_logit": total_logit,
        "edge_dallas_to_texas": edge_dallas_to_texas,
        "edge_texas_to_austin_logit": edge_texas_to_austin_logit,
    }


def simulate() -> dict:
    # Low dark-matter regime (transcoder faithfully captures ~95% of MLP computation)
    low_dm_clean = _run_two_hop_circuit(dark_matter_weight=0.05, ablate_texas=False)
    low_dm_ablated = _run_two_hop_circuit(dark_matter_weight=0.05, ablate_texas=True)
    low_dm_causal_drop = low_dm_clean["total_logit"] - low_dm_ablated["total_logit"]
    low_dm_graph_pred_drop = low_dm_clean["edge_texas_to_austin_logit"]
    low_dm_faithfulness = low_dm_clean["transcoder_logit"] / low_dm_clean["total_logit"]

    # High dark-matter regime (large unmodeled residual bypasses sparse transcoder)
    high_dm_clean = _run_two_hop_circuit(dark_matter_weight=0.80, ablate_texas=False)
    high_dm_ablated = _run_two_hop_circuit(dark_matter_weight=0.80, ablate_texas=True)
    high_dm_causal_drop_frac = (
        (high_dm_clean["total_logit"] - high_dm_ablated["total_logit"])
        / high_dm_clean["total_logit"]
    )
    high_dm_faithfulness = high_dm_clean["transcoder_logit"] / high_dm_clean["total_logit"]

    return {
        "lab_id": "lab06_transcoders_crosscoders_and_attribution_graphs",
        "topic": "Transcoders, Crosscoders, and Attribution Graphs",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "dallas_to_texas_edge": round(low_dm_clean["edge_dallas_to_texas"], 4),
            "texas_to_austin_predicted_drop": round(low_dm_graph_pred_drop, 4),
            "low_dm_actual_causal_drop": round(low_dm_causal_drop, 4),
            "low_dm_graph_faithfulness": round(low_dm_faithfulness, 4),
            "high_dm_graph_faithfulness": round(high_dm_faithfulness, 4),
            "high_dm_causal_drop_fraction": round(high_dm_causal_drop_frac, 4),
        },
        "takeaway": (
            "Replacing MLP blocks with sparse transcoders exposes direct linear feature-to-feature "
            "attribution edges (Dallas -> Texas -> Austin) that match causal ablation when dark-matter "
            f"error is small (faithfulness {low_dm_faithfulness:.4f}), but lose causal coverage as unmodeled "
            f"residual bypass grows (faithfulness drops to {high_dm_faithfulness:.4f})."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
