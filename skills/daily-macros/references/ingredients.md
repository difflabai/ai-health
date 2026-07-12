# Solver Ingredient Database

Nutritional data per unit for common LP solver ingredients. All values are macros per gram of ingredient in the specified form.

## How to Use This File

When the user specifies solver ingredients (or uses defaults from their project instructions), look up the per-gram macros here. If an ingredient isn't listed, use Claude's nutritional knowledge and note the source uncertainty to the user.

**Units matter.** "Dry rice" means uncooked weight. "Cooked chicken" means post-cooking weight. The user's project instructions specify which form — match it exactly.

---

## Proteins

| Ingredient | Form | Protein (g) | Carbs (g) | Fat (g) | Calories | Notes |
|------------|------|-------------|-----------|---------|----------|-------|
| Chicken breast | cooked, no skin | 0.31 | 0.00 | 0.036 | 1.65 | Most common default protein |
| Chicken thigh | cooked, no skin | 0.26 | 0.00 | 0.108 | 2.09 | Higher fat than breast |
| Ground turkey 93/7 | cooked | 0.27 | 0.00 | 0.07 | 1.70 | Good chicken substitute |
| Ground beef 90/10 | cooked | 0.26 | 0.00 | 0.10 | 1.93 | |
| Salmon | cooked | 0.25 | 0.00 | 0.08 | 1.82 | Omega-3 bonus |
| Shrimp | cooked | 0.24 | 0.00 | 0.01 | 1.19 | Very lean |
| Tofu, firm | raw | 0.08 | 0.02 | 0.05 | 0.76 | Plant-based option |
| Cottage cheese (2%) | as-is | 0.12 | 0.04 | 0.02 | 0.81 | Good sub for chicken |
| Greek yogurt (0%) | as-is | 0.10 | 0.04 | 0.00 | 0.59 | |
| Egg whites | liquid | 0.11 | 0.01 | 0.00 | 0.52 | |
| Whole eggs | raw, no shell | 0.13 | 0.01 | 0.10 | 1.43 | Per large egg: ~50g → 6.5P/0.4C/5F |
| Tuna, canned in water | drained | 0.26 | 0.00 | 0.01 | 1.16 | |

## Carbs

| Ingredient | Form | Protein (g) | Carbs (g) | Fat (g) | Calories | Notes |
|------------|------|-------------|-----------|---------|----------|-------|
| White rice | dry | 0.07 | 0.80 | 0.006 | 3.60 | Most common default carb |
| White rice | cooked | 0.027 | 0.28 | 0.003 | 1.30 | ~2.5x expansion from dry |
| Brown rice | dry | 0.08 | 0.77 | 0.03 | 3.70 | |
| Oats | dry | 0.13 | 0.66 | 0.07 | 3.89 | Higher protein than rice |
| Sweet potato | cooked | 0.02 | 0.20 | 0.001 | 0.90 | |
| White potato | cooked | 0.02 | 0.20 | 0.001 | 0.87 | |
| Pasta | dry | 0.13 | 0.75 | 0.015 | 3.71 | |
| Bread, white | as-is | 0.09 | 0.49 | 0.03 | 2.65 | Per slice: ~30g |
| Tortilla, flour | as-is | 0.08 | 0.46 | 0.07 | 2.91 | |
| Quinoa | dry | 0.14 | 0.64 | 0.06 | 3.68 | |
| Banana | peeled | 0.011 | 0.23 | 0.003 | 0.89 | Per medium: ~120g |
| Strawberries | whole, raw | 0.007 | 0.077 | 0.003 | 0.32 | Preferred no-cook carb; low density |
| Honey | as-is | 0.00 | 0.82 | 0.00 | 3.04 | ~38% fructose — counts hard against fructose ceiling |
| Maple syrup | as-is | 0.00 | 0.67 | 0.00 | 2.60 | ~30-40% fructose |

## Fats

| Ingredient | Form | Protein (g) | Carbs (g) | Fat (g) | Calories | Notes |
|------------|------|-------------|-----------|---------|----------|-------|
| Almonds | whole, raw | 0.21 | 0.22 | 0.49 | 5.79 | Most common default fat. High protein for a nut |
| Peanut butter | as-is | 0.25 | 0.20 | 0.50 | 5.88 | Similar profile to almonds |
| Walnuts | raw | 0.15 | 0.14 | 0.65 | 6.54 | Higher fat, lower protein |
| Avocado | flesh only | 0.02 | 0.09 | 0.15 | 1.60 | Per medium: ~150g flesh |
| Olive oil | liquid | 0.00 | 0.00 | 1.00 | 8.84 | Per tbsp: ~14g |
| Coconut oil | liquid | 0.00 | 0.00 | 1.00 | 8.62 | |
| Cheese, cheddar | as-is | 0.25 | 0.01 | 0.33 | 4.03 | |
| Dark chocolate 85% | as-is | 0.10 | 0.34 | 0.46 | 5.98 | |

## Combination / Convenience

| Ingredient | Form | Protein (g) | Carbs (g) | Fat (g) | Calories | Notes |
|------------|------|-------------|-----------|---------|----------|-------|
| Protein powder (whey) | dry | 0.80 | 0.07 | 0.03 | 3.87 | Per scoop: ~30g → 24P/2C/1F |
| Protein bar (avg) | as-is | 0.30 | 0.35 | 0.15 | 3.83 | Varies wildly by brand |
| Milk, whole | liquid | 0.03 | 0.05 | 0.03 | 0.61 | Per cup: ~244g |
| Milk, skim | liquid | 0.03 | 0.05 | 0.001 | 0.34 | |

---

## Notes on Accuracy

These values are approximations from USDA FoodData Central averages. Real-world variance of ±5-10% is normal due to brand, preparation method, and natural variation. The solver uses these as the best available estimates — the user's weekly weight trend is the real feedback loop that corrects for any systematic error.

**The Calories column is reference-only.** The solver and all counting workflows derive calories from macros (4/4/9). Where the column disagrees with the derived figure (it will, by a few percent — Atwater vs label rounding), the derived figure wins.

When a user provides a brand-specific product, prefer the label's *macros* over this table (calories still derived).

**Exclusions:** never propose an ingredient the project instructions exclude, even if it appears in this table or would improve the solve.
