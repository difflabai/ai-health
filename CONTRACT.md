# Project Instructions Contract

The health-strategy skill generates `health_project_instructions.md`, and the daily-macros
skill parses it. The two skills update independently, so the generated file is an API
contract between them. This document is the authoritative definition of that contract.

**Current version: v2**

## Version marker

Generated files carry a version marker near the top:

```markdown
<!-- ai-health contract: v2 -->
```

- Files **without** a marker are **v1**. Consumers must tolerate missing markers and parse
  v1 files identically to v2 — the marker exists so future format changes can be detected,
  not to gate current behavior.
- Bump the version here (and in the health-strategy generator template) whenever the
  contract surface below changes shape.

## Contract surface (v2)

Everything below must remain parseable by the daily-macros skill. Renaming headers,
dropping marker comments, or restructuring the table/bullets is a breaking change.

### 1. The `## Daily Macro Targets` header

Exact header text. The daily-macros skill locates the contract section by this header.

### 2. The machine-readable marker comment

An HTML comment directly beneath the header:

```markdown
<!-- MACHINE-READABLE: The daily macro solver parses this table. Calories derived 4/4/9. -->
```

### 3. The 4-row macro table

```markdown
| Macro | Grams | Calories |
|-------|-------|----------|
| Protein | Xg | X cal |
| Carbs | Xg | X cal |
| Fat | Xg | X cal |
| **Total** | — | X cal |
```

Calorie values are always **derived from grams** (protein 4 cal/g, carbs 4 cal/g,
fat 9 cal/g) — never taken from labels. Producers and consumers must agree to the calorie.

### 4. The `**Macro principles:**` bullet block

Directly beneath the table. Carries the solver's operating rules:

- Solver default ingredients (protein source, carb source, and a pure-fat lever —
  olive oil by default)
- Per-sitting ceilings (e.g., dry rice ceiling per meal)
- Excluded ingredients
- The protein-daily / carbs-and-fat-weekly budgeting rule
- Any other binding constraint from the interview (fructose ceiling, dietary
  restrictions, etc.)

These bullets bind the daily-macros skill; when they conflict with the skill's own
defaults, the project instructions win.

## Version history

| Version | Changes |
|---------|---------|
| v2 | Added version marker; added `**Macro principles:**` block to the surface; calories derived 4/4/9 stated in the marker comment; olive oil as default fat lever |
| v1 | Header + marker comment + 4-row table only; no version marker |
