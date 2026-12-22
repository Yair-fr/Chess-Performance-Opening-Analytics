<!-- Yair Friedensohn, 2026-12-22 -->
<!-- the main prompts behind the chess dashboard, in order -->

# Main prompts

I built the dashboard with Claude. These are the prompts that shaped the final version, in the order I sent them. The wording is mine, typos included. Where a prompt is marked as shortened, [...] shows what I cut. I left out small fixes and requests that a later prompt replaced.

## 1. Build the dashboard

`````text
# ROLE & GOAL
Act as a senior BI engineer and data visualization designer. Using ONLY the uploaded CSV file (`games.csv` – Lichess Chess Games), build a **single-page, interactive React/HTML dashboard Artifact** for a Bar-Ilan University BI course final assignment (30 points, due January 17, 2027).

# STRICT DATA INTEGRITY RULE (ZERO HALLUCINATIONS)
- Compute **every single metric, percentage, chart value, and table row dynamically** from the uploaded CSV data.
- Do NOT invent, estimate, hardcode, or fill in missing numbers.
- Ignore any column/row with corrupt formatting and tell me exactly how many rows were parsed vs. skipped.

# HARD LAYOUT & UX CONSTRAINTS
1. **Single-Screen Rule (16:9):** Entire dashboard MUST fit inside `1280×720` (`h-screen w-screen overflow-hidden`). **Zero scrolling** anywhere on the page or inside tables.
2. **Minimum Elements:** Include **10 distinct data elements** (3 dynamic filters, 3 KPI cards with context, 4 core visuals including 1 drill-down chart and 1 summary table).
3. **Interactive Cross-Filtering:** Changing any filter or clicking a drill-down bar must instantly recalculate all KPIs, charts, and the summary table. Include a **Reset Filters** button.

# VISUAL DESIGN & COURSE RULES (DO NOT BREAK)
- **Color Palette (Gray-First + Accessible, NO Red–Green):**
  - Canvas background: `#F4F5F7` | Card background: `#FFFFFF`
  - Primary text: `#1F2937` | Baseline/neutral data: `#9CA3AF`
  - Primary accent (leaders/highlights): `#2563EB` (Steel Blue)
  - Secondary accent (outliers/upsets/alerts): `#EA580C` (Warm Orange)
- **Typography & Titles:**
  - Single sans-serif font (`Inter` or system sans-serif), max 3 font sizes.
  - All titles **left-aligned (never centered)** and written as **active, conclusion-based newspaper headlines** (e.g., *"White Wins 52% of Rated Games, Driven by Resignations"* instead of *"Winner Breakdown"*).
- **Low Clutter / High Data-Ink Ratio:**
  - Remove heavy gridlines, 3D effects, gradients, shadows, and duplicate legends.
  - Direct data labels on bars/points wherever readable.
  - **Bar/column Y-axis MUST start at 0.** **Never use dual Y-axes.**
  - Max 2 decimal places on percentages and averages.
  - Reading order: top-to-bottom, left-to-right.

# LOCKED DASHBOARD ARCHITECTURE (10 ELEMENTS)

### Row 1 — Header & 3 Dynamic Filters (`height: ~11%`)
- **Left:** Left-aligned title: *"Lichess Chess Performance & Opening Analytics"* + 1-line subtitle: *"For competitive players & coaches optimizing opening preparation and win conditions."*
- **Right (Elements 1–3 — Slicers + Reset):**
  1. `rated` dropdown (All / Rated / Casual)
  2. `victory_status` dropdown (All / Mate / Resign / Out of Time / Draw)
  3. Rating Band dropdown (All / Beginner <1400 / Intermediate 1400–1799 / Advanced 1800+)
  - Small `Reset` button beside filters.

### Row 2 — 3 KPI Cards with Context (`height: ~15%`, Prime Real Estate)
- **Element 4 — Total Games:** Exact count + subtitle showing `% Rated` share.
- **Element 5 — White Win Rate (%):** Exact % + comparison delta vs. `50%` baseline (e.g., `"+2.3 pp vs. 50% even"`).
- **Element 6 — Avg Game Length (`turns`):** Exact average + comparison vs. overall dataset median & avg rating gap.

### Row 3 — Core 2×2 Visual Grid (`height: ~74%`, Zero Scroll)
- **Element 7 (Top-Left) — Clustered Horizontal Bar Chart (DRILL-DOWN):**
  - Default view: Game count (or White Win %) by **Opening Family** (`opening_eco` first letter: A–E), sorted descending. Top bar `#2563EB`, others `#9CA3AF`.
  - **Click any bar** to drill down into the top 6 specific `opening_name` variations in that family (show a breadcrumb + back button).
- **Element 8 (Top-Right) — Clustered Column Chart:**
  - Games by `victory_status` (`resign`, `mate`, `outoftime`, `draw`). Direct data labels above bars, no gridlines, Y-axis starts at 0.
- **Element 9 (Bottom-Left) — Scatter Plot:**
  - X-axis: Rating Difference (`white_rating - black_rating`) | Y-axis: Game Length (`turns`).
  - Highlight major rating upsets (`#EA580C`, e.g., lower-rated player by 200+ points winning) vs. normal games (`#9CA3AF` with low opacity). Include a concise inline annotation explaining the orange dots.
- **Element 10 (Bottom-Right) — Compact Summary Table (Max 6 Rows, No Scroll):**
  - Columns: `Opening Name` (truncated cleanly), `Games`, `White Win %`, `Avg Turns`.
  - Subtle horizontal bar behind `Games` + Steel Blue (`#2563EB`) for above-50% win rate / Warm Orange (`#EA580C`) for below-45% win rate.

# OUTPUT REQUIRED AFTER BUILDING THE ARTIFACT
1. Render the working interactive **single-screen Artifact** immediately.
2. Below the Artifact, print a **Verification Summary** with the exact computed baseline numbers (Total Rows Parsed, Rated %, White/Black/Draw %, Avg & Median Turns, Victory Status counts, and Top 3 Opening Names) so I can cross-check every figure against Excel/Python before submission.
`````

Result: the first working version, with ten elements, three filters, drill-down and a table of checked numbers.

## 2. Use the course material

> learn from old_lessons_and_example_work use those principles

Result: larger chart titles, named axes, a visible data source, and a check of every later request against the course rules.

## 3. Four different chart types (shortened)

> Change the bottom 2×2 grid so it uses **4 genuinely different chart types** (no repetitive bar charts), while keeping the exact 1280×720 zero-scroll layout, gray-first accessible palette, and verified CSV data:
>
> 2. **Top-Right — Donut Chart (replaces Column Chart):** `victory_status` (4 slices: `Resign`, `Mate`, `Out of Time`, `Draw`).
>    - Label slices directly (`Resign 55.57%`)—no separate legend box.
>    - Clicking a slice still cross-filters the dashboard.
> [...]
> Keep all KPIs, slicers, active left-aligned titles, and the `1280×720` zero-scroll frame intact.

Result: the donut stayed. The line chart asked for in the same message was not built, because the course guide allows joined points only for time.

## 4. Verify the numbers

> verify every number against the source.

Result: a script that compares the page with the original CSV in 2,098 filter and click combinations. It found a rounding error of 0.01 in a few filtered views, which was then fixed.

## 5. Remove repetition (shortened)

> 1. **Remove Duplicate "20,058" in Donut Center:**
>    - Replace `20,058 games` inside the donut hole with a new metric: `Decisive` + exact `%` [...]
> 2. **Trim Redundant Copy in KPI Cards:**
>    - **KPI 1 (`Total Games`):** Change subtitle [...] to `All rows parsed · 0 skipped`.
>    - **KPI 3 (`Avg Game Length`):** [...] reads only `Avg rating gap: 173.09 pts`

Result: shorter cards. The donut shows 95.26% decisive, because 44 timeouts were scored as draws.

## 6. White vs. Black by rating tier (shortened)

> Replace the bottom-left visual with an ultra-clear **ELO Tier Win Rate Comparison (White vs. Black)** to eliminate duplicate categories:
>
> 1. **Visual Type — Paired Column Chart by ELO Rating Band (White vs. Black Win %):**
>    - **X-axis (5 distinct player skill tiers, avg of both players)** [...]
>    - **Y-axis:** Win Rate % (starts at 0%, up to 60%).
>    - **Benchmark Reference Line (CRITICAL):**
>      - Thin horizontal dashed line at exactly **50%** (Even Match baseline).
> 2. **Active, 1-Second Headline:**
>    - **Title (Left-aligned):** *"White's First-Move Advantage Grows With Skill: Peak 52.8% at 1800+ vs. 48.2% Below 1200"*

Result: the chart was built, but the headline I asked for was wrong. The CSV shows 48.14% at 1800+ and 49.96% below 1200, so the title is now computed from the data.

## 7. Readable opening names (shortened)

> Improve the clarity of the ECO opening family labels in the top-left horizontal bar chart without adding visual clutter or breaking the 1280×720 zero-scroll layout:
>
> 1. **Replace cryptic letters with clear, human-readable names on the Y-axis** [...]
> 2. **Add an interactive Hover Tooltip (Mini-Glossary)** [...]
> 3. **Keep the subtitle crisp:**
>    - `"Games by opening family (ECO classification). Hover for examples; click a bar to drill down."`
>
> Do not add a separate glossary box on the canvas (preserves whitespace and single-screen simplicity).

Result: full names on the chart, with a short definition and two examples on hover.

## 8. Consistent names

> fix it "Beginner" and "Advanced" still mean different ratings in the filter and the tier chart to be Consistency.

Result: the filter uses plain rating ranges, and the tier names appear only in the chart.
