"""Educational multi-criteria material comparison and sensitivity analysis for AZWORXSCIENCE.

Concept ID: materials-science.fundamentals.material-selection
Version: 0.1.0
Domain: materials-science
Validation Level: L0 (educational draft; NOT for engineering procurement or safety-critical design)

Unit conventions:
- Synthetic candidate properties use explicit SI units (density in kg/m^3,
  thermal conductivity in W/(m*K), Young's modulus in GPa, dimensionless recyclability index).
- Normalized scores, weights, and composite scores are dimensionless.
"""

from __future__ import annotations

import math
from typing import Dict, List, Optional, Sequence, Tuple

# Explicitly hypothetical benign non-load-bearing educational candidates
SYNTHETIC_CANDIDATES: List[Dict[str, object]] = [
    {
        "id": "CAND_POLY_A",
        "label": "Hypothetical Lightweight Polymer Panel",
        "density_kg_m3": 1000.0,
        "thermal_conductivity_w_m_k": 0.20,
        "stiffness_gpa": 2.5,
        "recyclability_index": 0.65,
        "data_origin": "synthetic_classroom_model",
    },
    {
        "id": "CAND_METAL_B",
        "label": "Hypothetical Light Metal Sheet",
        "density_kg_m3": 2700.0,
        "thermal_conductivity_w_m_k": 180.0,
        "stiffness_gpa": 70.0,
        "recyclability_index": 0.90,
        "data_origin": "synthetic_classroom_model",
    },
    {
        "id": "CAND_GLASS_C",
        "label": "Hypothetical Amorphous Glass Plate",
        "density_kg_m3": 2500.0,
        "thermal_conductivity_w_m_k": 1.10,
        "stiffness_gpa": 72.0,
        "recyclability_index": 0.80,
        "data_origin": "synthetic_classroom_model",
    },
    {
        "id": "CAND_WOOD_D",
        "label": "Hypothetical Natural Cellulose Board",
        "density_kg_m3": 650.0,
        "thermal_conductivity_w_m_k": 0.14,
        "stiffness_gpa": 11.0,
        "recyclability_index": 0.75,
        "data_origin": "synthetic_classroom_model",
    },
]


def _validate_finite(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number.")
    val = float(value)
    if not math.isfinite(val):
        raise ValueError(f"{name} must be finite.")
    return val


def _validate_direction(direction: str) -> str:
    if not isinstance(direction, str) or direction not in {"maximize", "minimize"}:
        raise ValueError("direction must be 'maximize' or 'minimize'.")
    return direction


def screen_candidates(
    candidates: Sequence[Dict[str, object]],
    constraints: Dict[str, Tuple[Optional[float], Optional[float]]],
) -> List[Dict[str, object]]:
    """Filter candidate dictionaries using inclusive [min_val, max_val] conceptual constraints."""
    if not candidates:
        raise ValueError("candidates must be non-empty.")
    passed: List[Dict[str, object]] = []
    for cand in candidates:
        ok = True
        for prop, bounds in constraints.items():
            if len(bounds) != 2:
                raise ValueError(f"Constraint for '{prop}' must be a (min_val, max_val) tuple.")
            min_v, max_v = bounds
            if min_v is not None and max_v is not None and float(min_v) > float(max_v):
                raise ValueError(f"Invalid bounds for '{prop}': min_val > max_val.")
            if prop not in cand:
                raise KeyError(f"Candidate missing required property '{prop}'.")
            val = _validate_finite(cand[prop], f"{cand.get('id', 'candidate')}.{prop}")
            if min_v is not None and val < _validate_finite(min_v, f"{prop}.min"):
                ok = False
                break
            if max_v is not None and val > _validate_finite(max_v, f"{prop}.max"):
                ok = False
                break
        if ok:
            passed.append(dict(cand))
    return passed


def normalize_min_max(values: Sequence[float], direction: str) -> List[float]:
    """Perform dimensionless min-max normalization onto [0, 1] (all ties map to 1.0)."""
    _validate_direction(direction)
    if not values:
        raise ValueError("values must be non-empty.")
    nums = [_validate_finite(v, "value") for v in values]
    lo, hi = min(nums), max(nums)
    span = hi - lo
    if span == 0.0:
        return [1.0 for _ in nums]
    if direction == "maximize":
        return [(x - lo) / span for x in nums]
    return [(hi - x) / span for x in nums]


def normalize_ratio_to_ideal(values: Sequence[float], direction: str) -> List[float]:
    """Perform dimensionless ratio-to-ideal normalization onto (0, 1] for strictly positive values."""
    _validate_direction(direction)
    if not values:
        raise ValueError("values must be non-empty.")
    nums = [_validate_finite(v, "value") for v in values]
    if any(x <= 0.0 for x in nums):
        raise ValueError("All values must be strictly positive for ratio-to-ideal normalization.")
    if direction == "maximize":
        best = max(nums)
        return [x / best for x in nums]
    best = min(nums)
    return [best / x for x in nums]


def weighted_sum_scores(
    candidates: Sequence[Dict[str, object]],
    criteria_directions: Dict[str, str],
    weights: Dict[str, float],
    normalization: str = "min_max",
) -> List[Dict[str, object]]:
    """Compute dimensionless weighted scores and deterministic ranking for candidate materials."""
    if not candidates or not criteria_directions:
        raise ValueError("candidates and criteria_directions must be non-empty.")
    if set(criteria_directions.keys()) != set(weights.keys()):
        raise ValueError("criteria_directions and weights must have identical criterion keys.")
    if normalization not in {"min_max", "ratio_to_ideal"}:
        raise ValueError("normalization must be 'min_max' or 'ratio_to_ideal'.")

    norm_fn = normalize_min_max if normalization == "min_max" else normalize_ratio_to_ideal

    w_sum = 0.0
    clean_weights: Dict[str, float] = {}
    for crit, w in weights.items():
        _validate_direction(criteria_directions[crit])
        wf = _validate_finite(w, f"weights[{crit}]")
        if wf < 0.0:
            raise ValueError(f"Weight for '{crit}' must be non-negative.")
        clean_weights[crit] = wf
        w_sum += wf
    if not math.isclose(w_sum, 1.0, rel_tol=0.0, abs_tol=1.0e-9):
        raise ValueError("Criterion weights must sum to 1.0 within 1e-9.")

    ids = [str(cand.get("id", f"CAND_{idx}")) for idx, cand in enumerate(candidates)]
    if len(set(ids)) != len(ids):
        raise ValueError("Candidate IDs must be unique.")

    normalized_by_criterion: Dict[str, List[float]] = {}
    for crit, direction in criteria_directions.items():
        raw_vals = [_validate_finite(cand[crit], f"{cand['id']}.{crit}") for cand in candidates]
        normalized_by_criterion[crit] = norm_fn(raw_vals, direction)

    results: List[Dict[str, object]] = []
    for idx in range(len(candidates)):
        norm_scores = {crit: normalized_by_criterion[crit][idx] for crit in criteria_directions}
        total = sum(clean_weights[crit] * norm_scores[crit] for crit in criteria_directions)
        results.append({"id": ids[idx], "total_score": total, "normalized_criteria": norm_scores})

    results.sort(key=lambda r: (-float(r["total_score"]), str(r["id"])))
    for rank, item in enumerate(results, start=1):
        item["rank"] = rank
    return results


def pareto_nondominated_ids(
    candidates: Sequence[Dict[str, object]], criteria_directions: Dict[str, str]
) -> List[str]:
    """Return sorted IDs of Pareto-efficient (non-dominated) candidates across all criteria."""
    if not candidates or not criteria_directions:
        raise ValueError("candidates and criteria_directions must be non-empty.")
    for direction in criteria_directions.values():
        _validate_direction(direction)
    parsed = [
        (str(c["id"]), {k: _validate_finite(c[k], f"{c['id']}.{k}") for k in criteria_directions})
        for c in candidates
    ]

    def dominates(a_vals: Dict[str, float], b_vals: Dict[str, float]) -> bool:
        ge_all, gt_any = True, False
        for crit, direction in criteria_directions.items():
            va, vb = a_vals[crit], b_vals[crit]
            if direction == "maximize":
                if va < vb:
                    ge_all = False
                    break
                if va > vb:
                    gt_any = True
            else:
                if va > vb:
                    ge_all = False
                    break
                if va < vb:
                    gt_any = True
        return ge_all and gt_any

    return sorted(
        cid_i
        for i, (cid_i, vals_i) in enumerate(parsed)
        if not any(dominates(vals_j, vals_i) for j, (_, vals_j) in enumerate(parsed) if i != j)
    )


def weight_sensitivity_analysis(
    candidates: Sequence[Dict[str, object]],
    criteria_directions: Dict[str, str],
    weight_scenarios: Dict[str, Dict[str, float]],
    normalization: str = "min_max",
) -> Dict[str, object]:
    """Compare rankings across multiple subjective weighting scenarios to test rank stability."""
    if not weight_scenarios:
        raise ValueError("weight_scenarios must be non-empty.")
    scenario_results: Dict[str, Dict[str, object]] = {}
    top_ids: List[str] = []
    for name, weights in weight_scenarios.items():
        ranked = weighted_sum_scores(candidates, criteria_directions, weights, normalization=normalization)
        top_id = str(ranked[0]["id"])
        top_ids.append(top_id)
        scenario_results[name] = {
            "top_candidate_id": top_id,
            "ranking": [str(item["id"]) for item in ranked],
            "top_score": float(ranked[0]["total_score"]),
        }
    return {
        "scenarios": scenario_results,
        "top_candidate_changes_across_scenarios": len(set(top_ids)) > 1,
    }


def material_performance_index_ratio(
    numerator_value: float,
    denominator_value: float,
    numerator_exponent: float = 1.0,
    denominator_exponent: float = 1.0,
) -> float:
    """Compute a generic Ashby-style power-law ratio M = (P1^a) / (P2^b) for positive properties."""
    p1 = _validate_finite(numerator_value, "numerator_value")
    p2 = _validate_finite(denominator_value, "denominator_value")
    if p1 <= 0.0 or p2 <= 0.0:
        raise ValueError("numerator_value and denominator_value must be strictly positive.")
    return (p1 ** _validate_finite(numerator_exponent, "numerator_exponent")) / (
        p2 ** _validate_finite(denominator_exponent, "denominator_exponent")
    )
