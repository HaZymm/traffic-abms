# Task Sheet — Member 4

**Name:** ____________________
**Role:** Report writer: Data & Emergence · Charts · Report formatting
**Project:** Agent-Based Simulation of Emergent Traffic Congestion and Adaptive Traffic Light Governance Using NetLogo
**Deadline:** Wednesday, 16 Dec 2026 (submission + live demo)
**Full plan:** `PROJECT_PLAN.md` · Spec: `ISP623 Group Project Specification & Rubrics (30%).pdf`

---

## 1. Your responsibilities

1. Produce **all charts** from the experiment CSVs (with 95% confidence intervals).
2. Write: **Section (c) Emergent Phenomena Analysis, Results summary, Conclusion**.
3. Report **formatting**: figure/table numbering, captions, axis labels, consistent style.
4. Adopt the **metrics + BehaviorSpace code** (`update-metrics`, reporters, plots, experiment setup): be able to explain it and change it live.
5. Present **Demo Slot 4** (about 3 min): results.
6. Run your share of the experiments and commit the CSVs.

> The Leader writes all the code (including a Python chart script). You run it, choose the best figures, and explain what they mean. The examiner **will** ask each of us to change code.

---

## 2. Daily checklist

### Thu 10 Dec
- [ ] Accept the GitHub invite. Install **NetLogo 7.0.4** and GitHub Desktop (or Git).
- [ ] Read the spec (rubric rows C3, C4, **C5 Data Visualization**) and `PROJECT_PLAN.md`.
- [ ] Check whether Python works on your laptop (`python --version`; `pip install pandas matplotlib`). If not, plan to use Excel.

### Fri 11 Dec
- [ ] Learn **BehaviorSpace**: open any NetLogo Models Library model → Tools → BehaviorSpace. Run a tiny experiment and export a table CSV.
- [ ] Learn what a **fundamental diagram** (flow vs. density) and a **phase transition** are.
- [ ] Prepare a figure style guide: font, colours per policy (same colour for "fixed" in every chart), caption format "Fig. X. …".

### Sat 12 Dec
- [ ] Download **Model v1** (evening). Watch the plots and monitors; understand what each metric means.

### Sun 13 Dec
- [ ] Attend the **code walkthrough**. Focus on `update-metrics`, the reporters and the BehaviorSpace setup.
- [ ] Run your share of the experiments (**E4_timeseries_by_policy**, see `experiments/README.md`). Commit the CSVs to `data/`.
- [ ] Run the Leader's `analysis/plot_results.py` on the first CSVs. Check the charts look right.

### Mon 14 Dec
- [ ] Generate **final charts** from all CSVs → `figures/`. Send them to M3 (for Section d) and M2 (for the Abstract).
- [ ] Write **Section (c)** + **Results summary table**.
- [ ] Make your slides for Slot 4.
- [ ] **All drafts committed by 11:59 pm.**

### Tue 15 Dec
- [ ] Write the **Conclusion**. Help the Leader format the final report (figure numbers, captions, table of contents).
- [ ] **Live-tweak drill** (§4) until each change takes under 1 minute.
- [ ] 2 full demo rehearsals.

### Wed 16 Dec
- [ ] Present + defend.

---

## 3. Charts needed (rubric C5: "time series with error bands, phase plots")

| Fig. | Chart | From | Notes |
|---|---|---|---|
| 1 | **Fundamental diagram**: flow (throughput) vs. density (`number-of-cars`), one line per policy, **95% CI band** | E1 | Shows the rise → peak → collapse = **phase transition** |
| 2 | Average speed vs. density, per policy, with CI | E1 | Mark the **tipping point** density on the chart |
| 3 | Average wait time vs. density, per policy, with CI | E1 | Governance comparison |
| 4 | % of runs that ended in gridlock vs. density, per policy | E1 | Clearest tipping-point chart |
| 5 | Average speed vs. `random-braking`, per policy, with CI | E2 | Phantom jams effect |
| 6 | Time series of avg speed over ticks (mean of 50 runs ± CI band), one density, 3 policies | E1 time-series run | Shows the dynamics |
| 7 | Bar chart: throughput / wait per policy at one chosen density, with error bars | E1 | Simple summary for slides |
| 8 | Screenshot sequence: free flow → jam → gridlock (world view) | Model | Visual proof of emergence |

**Every chart must have:** title, labelled axes with units, legend, caption, and a CI band or error bars. (No blurry screenshots of NetLogo plots for results charts.)

**95% CI formula:** mean ± 1.96 × (standard deviation / √50).

---

## 4. Your report sections

### (c) Emergent Phenomena Analysis (3–4 pages) — **part of 10 marks (C4) + 8 marks (C5)**
For each phenomenon: **show** (chart) → **describe** (numbers with CI) → **explain micro → macro** (which agent rule caused it).
1. **Phantom jams / stop-and-go waves:** caused by random braking (`random-braking`). One car brakes → the car behind brakes harder → the wave travels backwards. No light or accident needed.
2. **Phase transition to gridlock:** free flow up to a critical density, then speed collapses sharply. Give the critical density value (e.g., "between 250 and 300 cars").
3. **Spillback:** queues at one intersection grow back into the previous intersection, and congestion spreads through the network.
4. **Non-linearity:** a small increase in cars near the tipping point causes a big drop in flow. This is not a linear relationship.
5. **Counter-intuitive results** (if any appear): e.g., aggressive drivers making overall flow worse, or smart lights helping a lot in normal traffic but almost nothing near gridlock. Explain them, because examiners like asking about these.

> Rubric warning: "Identifies macro-outcomes but fails to explain how micro-rules generated them" = only Developing. **Always link each pattern back to a specific agent rule.**

### Results summary table
Rows = policies, columns = avg speed, throughput, wait time, gridlock density, each as mean ± CI.

### Conclusion (0.5 page)
Answer the research questions (RQ1–RQ3 from M2's Introduction) in 1–2 sentences each, using numbers.

---

## 5. Your adopted code: metrics & BehaviorSpace

Learn: `update-metrics`, the reporters (`avg-speed`, `throughput`, `avg-wait`, `pct-stopped`, `max-queue`, `gridlocked?`), the plots, and the BehaviorSpace experiment settings.

**Practise these live tweaks:**
1. Add a new monitor (e.g., number of aggressive drivers stopped).
2. Change the gridlock rule (`gridlock-threshold` in `set-constants`, e.g., 95% → 90%).
3. Add a new pen to a plot.
4. Edit a BehaviorSpace experiment: change the repetitions or add a new value to a variable.
5. Add a new reporter to the BehaviorSpace metrics list.

**Likely examiner questions (prepare answers):**
- "How do you know this is emergence and not just programmed?" → no rule says "make a jam"; it appears from local braking rules (Epstein: we grew it).
- "Why 50 runs? What do the error bands mean?"
- "Where exactly is the phase transition, and why there?"
- "How is throughput measured in the code?"
- "Why ignore the first 200 ticks?" → warm-up: the random starting positions are not typical traffic yet.

---

## 6. Demo Slot 4 (about 3 min): Results

1. (30 s) Experiments: 4 experiments, 6,300 runs, 50 per condition (show the BehaviorSpace window).
2. (1.5 min) Fig. 1 fundamental diagram + Fig. 4 gridlock chart: where the tipping point is and how each policy shifts it.
3. (1 min) Key numbers: "adaptive control reduced average wait by X% at density Y" (with CI).

---

## 7. GitHub: what you commit

- `figures/` all final charts (PNG, 300 dpi)
- `report/sections/05c_emergence.md`
- `report/sections/08_conclusion.md`
- `report/sections/results_table.md`
- `data/` your experiment CSVs

Commit **small and often** (at least once a day) with clear messages.
