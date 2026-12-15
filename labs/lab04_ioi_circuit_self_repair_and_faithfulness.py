"""Lab 04: Direct vs. Total Effect (Head 9.6), Self-Repair, Path Patching, and Circuit Faithfulness.

Pure Python standard-library Zero-GPU simulation verifying:
1. Head 9.6 Direct vs. Total Effect paradox (Slide 20): direct swing +2.40 logits (+1.20 to -1.20),
   yet downstream self-repair / Hydra compensation reduces total single-head patching effect near 0,
   while path patching (freezing the compensating head) recovers the true direct swing.
2. Redundancy (OR-gate backup head): single knockout loses ~0, joint knockout collapses behavior.
3. Wang et al.'s Faithfulness, Completeness, and Minimality criteria on a toy IOI circuit
   (showing how omitting a backup head passes Faithfulness while failing Completeness).
4. Distribution-shift margin drop (Slide 22): 3.72 -> 1.28 (~65.6% drop when both names repeat).
"""
from __future__ import annotations

from typing import Any


def simulate() -> dict[str, Any]:
    # 1. Self-repair (Hydra effect) model of Head 9.6 vs downstream compensating head
    #    Clean: head_9_6 = +1.20; Counterfactual: head_9_6 = -1.20 (direct swing = +2.40)
    #    Baseline other heads = +2.70 (clean), -2.77 (cf) -> full gap ~7.87
    #    Compensating downstream head adjusts by -0.95 * (h96 - baseline_h96) when unfrozen.
    h96_clean, h96_cf = 1.20, -1.20
    other_clean, other_cf = 2.70, -2.77
    ld_clean = other_clean + h96_clean
    ld_cf = other_cf + h96_cf
    gap = ld_clean - ld_cf

    # Direct effect of patching 9.6 (clean -> cf) with downstream frozen (path patching)
    direct_swing = h96_clean - h96_cf
    path_patched_ld = other_cf + h96_clean
    path_patched_r = (path_patched_ld - ld_cf) / gap

    # Total effect of patching 9.6 when downstream self-repair offsets 105% of the perturbation
    # (matching Slide 20's slight negative R = -0.03)
    self_repair_gain = -1.098
    total_patched_ld = other_cf + h96_clean + self_repair_gain * (h96_clean - h96_cf)
    total_patched_r = (total_patched_ld - ld_cf) / gap

    # 2. Redundancy (OR-gate backup head) vs Completeness check
    #    Full model M has primary name mover P (+3.90), backup B (activates up to +3.40 if P is knocked out),
    #    and dead-weight head D (always 0.0).
    def eval_model(active: set[str]) -> float:
        p_on = "P" in active
        b_on = "B" in active
        if p_on:
            return 3.90
        if b_on:
            return 3.40  # backup takes over!
        return 0.0

    full_model = {"P", "B", "D"}
    full_score = eval_model(full_model)

    # Proposed incomplete circuit C_incomplete = {"P"} (misses backup B)
    c_incomplete = {"P"}
    faithfulness_incomplete = eval_model(c_incomplete) / full_score
    # Knock out K = {"P"} from both C_incomplete and full_model:
    loss_circuit_knock_p = eval_model(c_incomplete) - eval_model(c_incomplete - {"P"})
    loss_full_knock_p = full_score - eval_model(full_model - {"P"})
    completeness_gap_incomplete = abs(loss_circuit_knock_p - loss_full_knock_p)

    # Complete minimal circuit C_complete = {"P", "B"}
    c_complete = {"P", "B"}
    faithfulness_complete = eval_model(c_complete) / full_score
    loss_complete_knock_p = eval_model(c_complete) - eval_model(c_complete - {"P"})
    completeness_gap_complete = abs(loss_complete_knock_p - loss_full_knock_p)

    # Minimality check: does D ever matter under any subset K?
    d_max_effect = max(
        abs(eval_model(sub | {"D"}) - eval_model(sub))
        for sub in [set(), {"P"}, {"B"}, {"P", "B"}]
    )
    b_max_effect = max(
        abs(eval_model(sub | {"B"}) - eval_model(sub))
        for sub in [set(), {"P"}]
    )

    # 3. Distribution-shift failure prediction (Slide 22: both names repeated)
    standard_ld = 3.72
    both_repeated_ld = 1.28
    margin_drop_fraction = (standard_ld - both_repeated_ld) / standard_ld

    return {
        "lab_id": "lab04_ioi_circuit_self_repair_and_faithfulness",
        "topic": "Direct vs. Total Effect, Self-Repair, Path Patching, and Circuit Criteria",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "head_9_6_direct_logit_swing": round(direct_swing, 2),
            "head_9_6_total_patch_r_with_self_repair": round(total_patched_r, 4),
            "head_9_6_path_patch_r_downstream_frozen": round(path_patched_r, 4),
            "incomplete_circuit_faithfulness": round(faithfulness_incomplete, 4),
            "incomplete_circuit_completeness_gap": round(completeness_gap_incomplete, 4),
            "complete_circuit_faithfulness": round(faithfulness_complete, 4),
            "complete_circuit_completeness_gap": round(completeness_gap_complete, 4),
            "backup_head_B_minimality_max_effect": round(b_max_effect, 4),
            "dead_head_D_minimality_max_effect": round(d_max_effect, 4),
            "distribution_shift_margin_drop_fraction": round(margin_drop_fraction, 4),
        },
        "takeaway": (
            "Downstream self-repair cancels Head 9.6's +2.40 direct logit swing down to R=-0.03 until path patching "
            "freezes the offset (R=+0.305); omitting backup head B still passes Faithfulness (1.0) while failing "
            "Completeness (gap 3.40 logits), and removing the repetition cue cuts margin by 65.6%."
        ),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
