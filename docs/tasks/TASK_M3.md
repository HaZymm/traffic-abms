# Task Sheet — Member 3

**Name:** ____________________
**Role:** Report writer: Environment & Governance
**Project:** Agent-Based Simulation of Emergent Traffic Congestion and Adaptive Traffic Light Governance Using NetLogo
**Deadline:** Wednesday, 16 Dec 2026 (submission + live demo)
**Full plan:** `PROJECT_PLAN.md` · Spec: `ISP623 Group Project Specification & Rubrics (30%).pdf`

---

## 1. Your responsibilities

1. Write: **Section (b) Environment & Spatial Topology, Experimental Design, Section (d) Governance / Intervention Evaluation, Limitations & Future Work**.
2. Adopt the **traffic-light code** (`setup-lights`, `update-lights`): be able to explain it and change it live.
3. Present **Demo Slot 3** (about 4 min): the live policy switching, which is the most interactive part.
4. Run your share of the BehaviorSpace experiments and commit the CSVs.

> The Leader writes all the code. Your job is to understand the light code well enough to explain it and make small edits during the defense. The examiner **will** ask each of us to change code.

---

## 2. Daily checklist

### Thu 10 Dec
- [ ] Accept the GitHub invite. Install **NetLogo 7.0.4** and GitHub Desktop (or Git).
- [ ] Read the spec (especially rubric rows C3 "Parameter Sweeps" and C4 "Emergence Analysis & Policy Evaluation") and `PROJECT_PLAN.md`.
- [ ] Read about adaptive traffic lights: Gershenson (self-organizing lights) and Varaiya (max-pressure). See M2's reference list.

### Fri 11 Dec
- [ ] Outline **Section (b)** and **(d)** with headings. Commit to `report/sections/`.
- [ ] Open NetLogo → Models Library → look at how a road grid is drawn (for understanding only, not copying).

### Sat 12 Dec
- [ ] Download **Model v1** (evening). Test all 3 policies at low, medium and high density. Note what you see and take screenshots of the world view (grid, gridlock).
- [ ] Draft **Section (b)** using the real variable names.

### Sun 13 Dec
- [ ] Attend the **code walkthrough**. Make sure you understand `update-lights` line by line.
- [ ] Run your share of the experiments (**E3_driver_mix_x_policy**, see `experiments/README.md`). Commit the CSVs to `data/`.
- [ ] Write **Experimental Design** (BehaviorSpace settings come from the Leader).

### Mon 14 Dec
- [ ] Get the charts/numbers from M4. Write **Section (d)** + **Limitations**.
- [ ] Make your slides for Slot 3.
- [ ] **All drafts committed by 11:59 pm.**

### Tue 15 Dec
- [ ] Proofread.
- [ ] **Live-tweak drill** (§4) until each change takes under 1 minute.
- [ ] 2 full demo rehearsals.

### Wed 16 Dec
- [ ] Present + defend.

---

## 3. Your report sections

### (b) Environment & Spatial Topology Setup (1.5–2 pages)
- World size, patch = road cell, how the road grid is built (`city-size`, `road-length`).
- Road direction (eastbound / southbound), wrapping world (torus): why we use it (constant number of cars, no entry/exit effects).
- Intersections and where lights sit; what a car "sees" (vision distance).
- Time: 1 tick = one simulation step; what happens in each tick (get the order from the Leader).
- Initial conditions: random placement, driver-type mix.
- Figure: annotated screenshot of the world view (label roads, intersections, light colours, car colours).
- Parameter table: every slider with its range and default value.

### Experimental Design (1–1.5 pages)
- Tool: NetLogo BehaviorSpace, table output, CSV.
- **E1 — Density × Policy:** `number-of-cars` 10→300 step 10 × 3 policies × 50 runs = 4,500 runs.
- **E2 — Driver randomness × Policy:** `random-braking` 0→0.5 step 0.1 × 3 policies × 50 runs at 150 cars = 900 runs.
- **E3 — Driver mix × Policy:** `percent-aggressive` 0→80% × 3 policies × 50 runs at 150 cars = 750 runs.
- **E4 — Time series:** 3 policies × 50 runs at 175 cars, metrics every 10 ticks = 150 runs.
- Fixed parameters for each experiment (table).
- Run length (1,000 ticks), warm-up (first 200 ticks ignored), metrics recorded.
- Why **50 repetitions**: the model is stochastic, so we report mean ± 95% confidence interval.
- Statistical method: 95% CI = mean ± 1.96 × (SD / √n). Optionally a t-test / ANOVA between policies.

### (d) Algorithmic Governance / Intervention Evaluation (2–3 pages) — **part of 10 marks (C4)**
1. **Describe each policy** clearly:
   - **Fixed-time** (baseline): switches every `fixed-green-time` ticks, blind to traffic.
   - **Adaptive (actuated):** like a real sensor-controlled light. It stays green while cars keep arriving on the last 3 cells before the junction, and switches when none are coming and someone waits on red ("gap-out"). Minimum green `smart-min-green`, maximum green `smart-max-green`.
   - **Coordinated:** adaptive + each light receives an *inform* message from the next light saying how full the road ahead is (agent communication, Ch. 5; cooperation, Ch. 6). It won't give green to cars whose road ahead is full, and lets the other side go if its own exit is full.
2. **Compare results** using M4's charts: average wait, throughput, average speed, gridlock threshold for each policy (with CIs).
3. **Key question:** does adaptive control **delay the tipping point** (the car density at which gridlock starts)? By how much?
4. **When does governance fail?** At very high density, every policy probably gridlocks. Explain why (no space to clear queues = spillback).
5. **Trade-offs:** adaptive may starve the low-traffic direction; fixed is predictable; coordinated needs communication.
6. Link to the spec's "circuit breaker" idea: lights are a **social law** that restricts agents to prevent system breakdown.
7. Runtime interventions (cause incident, rush hour +/−): how each policy recovers. Note: removing cars after gridlock does **not** always clear it (hysteresis).

> Rubric for Exemplary: "Profound critical evaluation of micro-macro feedback loops; evaluates policy/governance interventions rigorously."

### Limitations & Future Work (0.5 page)
- Simplified roads (one direction, no turning), no pedestrians, abstract units, not calibrated to real data.
- Future: real Malaysian junction data, turning cars, learning lights (reinforcement learning), larger networks.

---

## 4. Your adopted code: traffic lights

Learn these procedures: `setup-lights`, `update-lights` (and the helper procedures for each policy and queue counting).

**Practise these live tweaks:**
1. Change `fixed-green-time` / `smart-min-green` / `smart-max-green` defaults.
2. Switch `traffic-light-method` while the model is running and explain what changes.
3. Change how many cells the smart lights watch (`detector-length` in `set-constants`).
4. Change the yellow phase length (`yellow-time` in `set-constants`).
5. Change when coordinated lights treat a road as full (`exit-capacity` in `set-constants`).

**Likely examiner questions (prepare answers):**
- "Show me where the light decides to switch." → point to the line in `update-lights`.
- "How does the light know the queue length? Is that realistic?" → local sensing, like an inductive loop sensor at real junctions.
- "Why do smart lights help less near gridlock?" → when every road is full, there is no free space to send cars into; switching cannot create space.
- "What happens at extreme density?" → gridlock for all policies; governance can delay but not prevent it.
- "Why update lights before cars in each tick?"

---

## 5. Demo Slot 3 (about 4 min): Governance live

1. (30 s) The 3 policies in one sentence each.
2. (1.5 min) **Live:** medium-high density with `fixed` → queues build up. Switch to `adaptive` during the run → queues shrink. Point at the queue plot and wait-time monitor.
3. (1 min) **Live intervention:** press "cause incident" or "rush hour +" and show how the system recovers.
4. (1 min) Show `update-lights` in the Code tab and explain the switching rule.

---

## 6. GitHub: what you commit

- `report/sections/03b_environment.md`
- `report/sections/04_experimental_design.md`
- `report/sections/06d_governance.md`
- `report/sections/07_limitations.md`
- `figures/` annotated world-view screenshots
- `data/` your experiment CSVs

Commit **small and often** (at least once a day) with clear messages.
