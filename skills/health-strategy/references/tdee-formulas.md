# TDEE Calculation Reference

## Step 1: Basal Metabolic Rate (Mifflin-St Jeor)

This is the most validated equation for estimating BMR in adults.

**Males:**
BMR = (10 × weight in kg) + (6.25 × height in cm) - (5 × age) + 5

**Females:**
BMR = (10 × weight in kg) + (6.25 × height in cm) - (5 × age) - 161

### Unit Conversions
- Pounds to kg: divide by 2.205
- Inches to cm: multiply by 2.54
- Feet to inches: multiply by 12, add remaining inches

## Step 2: Activity Multiplier

Multiply BMR by the appropriate factor:

| Level | Multiplier | Description |
|-------|-----------|-------------|
| Sedentary | 1.2 | Desk job, no intentional exercise |
| Lightly active | 1.375 | Active job OR light daily movement, no structured training |
| Moderately active | 1.55 | Desk job + trains 3-5x/week, or active job + light training |
| Very active | 1.725 | Active job + regular training, or trains 6-7x/week |
| Extremely active | 1.9 | Athlete-level training or very physical job + exercise |

### How to Choose

**The formula systematically underestimates by 10-15% for most trainees.** Use these guidelines:

- **Desk job who trains 3x/week:** Moderately active (1.55). This is the correct default.
  The old "lightly active" guidance for this group produces maintenance numbers 200-400 calories
  too low, which means a prescribed surplus ends up being actual maintenance.
- **Desk job who trains 3x/week AND walks 8,000+ steps daily:** 1.55-1.65 range.
- **Active job (retail, construction, nursing) + training:** Very active (1.725).
- **When genuinely uncertain, use 1.55** and let the calibration period correct it.
  Starting too low is worse than starting slightly high — someone eating at accidental
  maintenance will see no results and lose motivation before calibration kicks in.

## Step 3: Adjustments

The Mifflin-St Jeor + multiplier gives a starting estimate. Adjust for:

**Age 40+:** Metabolism does slow with age, but Mifflin-St Jeor already accounts for this via the
age variable. No additional adjustment needed unless the user reports unusually low energy expenditure
despite accurate tracking.

**Chronic conditions (long COVID, hypothyroid, etc.):** These can lower TDEE by 100-300 calories
below calculated. Use the formula as-is but note that the user may need to adjust downward more
than typical during the calibration period.

**High body fat percentage:** Mifflin-St Jeor uses total bodyweight, which includes fat mass.
Fat is less metabolically active than muscle, so very overweight individuals may find their true
TDEE slightly lower than calculated. Again, start with the formula and let real-world data calibrate.

**Previous dieting history:** Extended periods of caloric restriction can cause metabolic adaptation
(reduced TDEE beyond what weight loss alone explains). If someone has been cutting for 3+ months,
their TDEE may be 5-15% below calculated. A maintenance phase of 2-4 weeks helps restore metabolic
rate before starting a new phase.

## Step 4: Phase Adjustment

Once maintenance TDEE is established:

| Phase | Adjustment | Target Rate |
|-------|-----------|-------------|
| Maintenance | 0 | Weight stable (±1 lb/week normal fluctuation) |
| Lean Bulk | +200 to +300 cal | Gain 0.5-1 lb/week |
| Moderate Cut | -300 to -500 cal | Lose 0.5-1 lb/week |
| Aggressive Cut | -500 to -750 cal | Lose 1-1.5 lb/week (more muscle loss risk) |

**Recommended for most people:** Moderate surplus for bulk, moderate deficit for cut. Aggressive
approaches work faster but are harder to sustain and carry more risk of muscle loss (cutting) or
excessive fat gain (bulking).

## Step 5: Calibration Protocol

Present this to the user as part of their strategy:

1. Eat at calculated target for 2-3 weeks
2. Weigh weekly at the same time (same day, morning, after bathroom, before food)
3. Take progress photos every 2 weeks (front + side, same lighting) — photos catch changes
   the scale misses and are powerful motivation when reviewed over time
4. Compare weekly weights:
   - **Maintenance target:** Weight should be stable (±1 lb week to week)
   - **Bulk target:** Weight should increase by 0.5-1 lb/week
   - **Cut target:** Weight should decrease by 0.5-1 lb/week
5. If rate doesn't match target after 2-3 weeks, adjust by 100-150 calories and repeat
6. Two adjustments in the same direction = recalculate TDEE from scratch

## Worked Example

Male, 42, 6'0" (183 cm), 170 lbs (77.1 kg), trains 3x/week (desk job)

- BMR = (10 × 77.1) + (6.25 × 183) - (5 × 42) + 5
- BMR = 771 + 1143.75 - 210 + 5 = 1,709.75 ≈ 1,710
- TDEE = 1,710 × 1.55 = 2,651
- Round to 2,650

For a lean bulk: 2,650 + 300 = 2,950 calories (round to 2,950)

Macros at 2,950:
- Protein: 170g (1g/lb) = 680 cal
- Fat: 70g (0.4g/lb) = 630 cal
- Carbs: (2,950 - 680 - 630) / 4 = 410g = 1,640 cal
- Check: 680 + 630 + 1,640 = 2,950 ✓
