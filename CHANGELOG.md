# Changelog

Notable changes to the ai-health skills and repo. Users re-running phases after months
away: read the newest entry first — solver behavior may differ from what you remember.

## 2026-07-12

### Repo

- Skills now ship as reviewable source under `skills/`; the `.skill` archives in `dist/`
  are build artifacts (`make dist` rebuilds them, CI fails if they're stale).
- Added `LICENSE` (AGPL-3.0), `CONTRACT.md` (the project-instructions format contract,
  now versioned — generated files carry `<!-- ai-health contract: v2 -->`), and a health
  disclaimer in the README.

### daily-macros (solver behavior — breaking-ish if you're mid-phase)

- Independent calorie constraint removed from the LP — calories are now derived 4/4/9
  from achieved macros. Solutions land slightly closer to macro targets.
- Protein deviation is weighted 5× over carbs/fat by default (protein is daily;
  carbs/fat are weekly budgets).
- Achieved macros and deviations are reported from *rounded* grams — the numbers match
  what actually goes on the scale.
- Solver accepts JSON via argument, file path, or stdin.
- Olive oil replaces almonds as the default fat lever (pure fat, zero protein/carb
  interference); almonds remain available as a whole-food swap.
- Doc correction: the solver never returns "Infeasible" (slack formulation) — the
  failure signal is large deviation. Old docs described a state that couldn't occur.

### health-strategy

- Skinny-fat override in BF% routing: FFMI < 18 (men) / < 15 (women) routes to
  recomp/lean bulk, never cut, regardless of BF%.
- Lean-bulk exit criteria are now objective only (end date or measured BF% vs baseline);
  subjective "feeling soft" is explicitly disqualified as a trigger.
- Trend-based calorie adjustment (3-week rolling average, floor/ceiling rates, ±100 cal)
  and the calibrate-on-logged-behavior-only rule are baked into generated project
  instructions.
- Generated instructions now emit the Macro principles block (part of the contract
  surface — see CONTRACT.md) with olive oil as the default fat lever.
