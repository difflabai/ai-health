#!/usr/bin/env python3
"""
Meal macro solver using PuLP linear programming.

Takes target macros (remaining after what's been eaten) and available
ingredients with per-gram macro profiles, and solves for gram amounts
that hit the targets as closely as possible.

Design notes:
- Calories are DERIVED from macros (4P + 4C + 9F), never solved
  independently. Label calories disagree with Atwater-derived calories;
  the macro-derived figure is authoritative in this system, so an
  independent calorie constraint would only pull solutions off the
  macro targets.
- Slack variables make the LP always feasible: the solver returns
  "Optimal" even when targets are unreachable — the failure signal is
  LARGE DEVIATION, not an Infeasible status. Infeasible only occurs on
  misconfigured bounds (min_grams > max_grams).
- Achieved/deviation are computed from ROUNDED gram amounts, because
  that's what actually goes on the scale.

Usage:
    python solver.py '<json_string>'
    python solver.py input.json
    echo '<json>' | python solver.py

Input JSON:
{
    "targets": {"protein": 55, "carbs": 80, "fat": 20},
    "ingredients": [
        {
            "name": "cooked chicken breast",
            "protein": 0.31,   // grams per gram of ingredient
            "carbs": 0.00,
            "fat": 0.036,
            "min_grams": 0,     // optional, default 0
            "max_grams": 500    // optional, default 500
        },
        ...
    ],
    "weights": {"protein": 5, "carbs": 1, "fat": 1}  // optional; protein
        // deviation is penalized hardest because protein is the daily
        // non-negotiable — carbs/fat flex against a weekly budget
}

("calories" keys in targets/ingredients are accepted and ignored for
backward compatibility.)

Output JSON:
{
    "status": "Optimal",
    "solution": [
        {"name": "cooked chicken breast", "grams_exact": 177.4, "grams": 177},
        ...
    ],
    "achieved":  {"protein": 55, "carbs": 80.1, "fat": 20, "calories": 720.9},
    "deviation": {"protein": 0.0, "carbs": 0.1, "fat": 0.0, "calories": 0.9}
}
achieved/deviation use rounded grams; calories = 4P + 4C + 9F.
"""

import json
import sys

try:
    from pulp import (
        LpProblem, LpMinimize, LpVariable, lpSum, LpStatus, value,
        PULP_CBC_CMD,
    )
except ImportError:
    print(json.dumps({
        "status": "Error",
        "error": "PuLP not installed. Run: pip install pulp --break-system-packages"
    }))
    sys.exit(1)

MACROS = ["protein", "carbs", "fat"]
DEFAULT_WEIGHTS = {"protein": 5, "carbs": 1, "fat": 1}
CAL_PER_GRAM = {"protein": 4, "carbs": 4, "fat": 9}


def derived_calories(macros: dict) -> float:
    return sum(CAL_PER_GRAM[m] * macros[m] for m in MACROS)


def solve_meal(input_data: dict) -> dict:
    targets = input_data["targets"]
    ingredients = input_data["ingredients"]
    weights = {**DEFAULT_WEIGHTS, **input_data.get("weights", {})}

    prob = LpProblem("meal_solver", LpMinimize)

    # Decision variables: grams of each ingredient
    grams = {}
    for ing in ingredients:
        min_g = ing.get("min_grams", 0)
        max_g = ing.get("max_grams", 500)
        if min_g > max_g:
            return {
                "status": "Error",
                "error": f"{ing['name']}: min_grams ({min_g}) > max_grams ({max_g})",
            }
        grams[ing["name"]] = LpVariable(
            f"g_{ing['name'].replace(' ', '_')}",
            lowBound=min_g,
            upBound=max_g,
        )

    # Slack variables (positive and negative deviation per macro)
    slack_pos = {m: LpVariable(f"sp_{m}", lowBound=0) for m in MACROS}
    slack_neg = {m: LpVariable(f"sn_{m}", lowBound=0) for m in MACROS}

    # Objective: weighted total deviation from macro targets
    prob += lpSum(
        weights[m] * (slack_pos[m] + slack_neg[m]) for m in MACROS
    ), "minimize_weighted_deviation"

    # Macro constraints with slack
    for m in MACROS:
        achieved = lpSum(ing[m] * grams[ing["name"]] for ing in ingredients)
        prob += achieved + slack_neg[m] - slack_pos[m] == targets[m], f"target_{m}"

    prob.solve(PULP_CBC_CMD(msg=0))
    status = LpStatus[prob.status]

    if status != "Optimal":
        return {"status": status, "solution": [], "achieved": {}, "deviation": {}}

    # Extract solution; compute achieved from ROUNDED grams (what gets weighed)
    solution = []
    achieved = {m: 0.0 for m in MACROS}
    for ing in ingredients:
        g = value(grams[ing["name"]]) or 0
        g_rounded = round(g)
        solution.append({
            "name": ing["name"],
            "grams_exact": round(g, 1),
            "grams": g_rounded,
        })
        for m in MACROS:
            achieved[m] += ing[m] * g_rounded

    achieved = {m: round(v, 1) for m, v in achieved.items()}
    achieved["calories"] = round(derived_calories(achieved), 1)

    target_cal = derived_calories({m: targets[m] for m in MACROS})
    deviation = {m: round(achieved[m] - targets[m], 1) for m in MACROS}
    deviation["calories"] = round(achieved["calories"] - target_cal, 1)

    return {
        "status": status,
        "solution": solution,
        "achieved": achieved,
        "deviation": deviation,
    }


def read_input() -> dict:
    if len(sys.argv) >= 2:
        arg = sys.argv[1]
        try:
            return json.loads(arg)
        except json.JSONDecodeError:
            with open(arg) as f:
                return json.load(f)
    return json.load(sys.stdin)


if __name__ == "__main__":
    try:
        input_data = read_input()
    except (json.JSONDecodeError, OSError) as e:
        print(json.dumps({"status": "Error", "error": f"Bad input: {e}"}))
        sys.exit(1)

    print(json.dumps(solve_meal(input_data), indent=2))
