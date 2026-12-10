# Task Sheet — Member 2

**Name:** ____________________
**Role:** Report writer: Concept & Agents · Owner of the reference list
**Project:** Agent-Based Simulation of Emergent Traffic Congestion and Adaptive Traffic Light Governance Using NetLogo
**Deadline:** Wednesday, 16 Dec 2026 (submission + live demo)
**Full plan:** `PROJECT_PLAN.md` · Spec: `ISP623 Group Project Specification & Rubrics (30%).pdf`

---

## 1. Your responsibilities

1. Write: **Abstract, Introduction, Related Work, Section (a) Conceptual Model & Agent Specifications**.
2. Keep the **master reference list** in IEEE format for the whole report.
3. Adopt the **car agent code** (`setup-cars`, `move-cars`): be able to explain it and change it live.
4. Present **Demo Slot 1** (about 3 min).
5. Run your share of the BehaviorSpace experiments and commit the CSVs.

> The Leader writes all the code. Your job is to understand the car code well enough to explain it and make small edits during the defense. The examiner **will** ask each of us to change code.

---

## 2. Daily checklist

### Thu 10 Dec
- [ ] Accept the GitHub invite. Install **NetLogo 7.0.4** and GitHub Desktop (or Git).
- [ ] Read the project spec (all 4 pages, especially the rubric) and `PROJECT_PLAN.md`.
- [ ] Find and skim the sources in §5. Start the reference list in `report/sections/references.md`.

### Fri 11 Dec
- [ ] Draft **Introduction** + **Related Work**. Commit to `report/sections/01_intro_related_work.md`.

### Sat 12 Dec
- [ ] Download **Model v1** (evening). Play with it: change `number-of-cars`, `random-braking`, driver mix. Take screenshots of phantom jams.
- [ ] Start **Section (a)** using the real variable names from the code.

### Sun 13 Dec
- [ ] Attend the **code walkthrough**. Ask questions until you understand `move-cars` line by line.
- [ ] Run your share of the experiments (**E2_slowdown_x_policy**, see `experiments/README.md`). Commit the CSVs to `data/`.

### Mon 14 Dec
- [ ] Finish **Section (a)** + **Abstract** (write the abstract after seeing M4's results).
- [ ] Finalise the reference list. Make sure every citation in every section appears in the list.
- [ ] Make your slides for Slot 1.
- [ ] **All drafts committed by 11:59 pm.**

### Tue 15 Dec
- [ ] Proofread the full report.
- [ ] **Live-tweak drill** (§4) until each change takes under 1 minute.
- [ ] 2 full demo rehearsals.

### Wed 16 Dec
- [ ] Present + defend.

---

## 3. Your report sections

### Abstract (150–250 words)
Problem → method (NetLogo ABMS, driver agents + light agents, BehaviorSpace ≥50 runs) → key findings (numbers from M4) → conclusion about which light policy works best.

### 1. Introduction (1–1.5 pages)
- Traffic congestion as a real problem (cost, time lost; Malaysian context such as Klang Valley is good).
- Why congestion is an **emergent** phenomenon: no single driver causes it.
- **Why ABMS instead of equation-based models (EBM):** heterogeneous drivers, local interactions, spatial grid (use the EBM vs. ABMS table from the Chapter 7 study guide). The rubric explicitly asks to "justify ABMS over top-down EBM".
- Epstein's generative dictum: "If you didn't grow it, you didn't explain it".
- Objectives (3–4 bullet points) and research questions, e.g.:
  - RQ1: At what car density does traffic switch from free flow to gridlock?
  - RQ2: How does driver randomness (`random-braking`) create phantom jams?
  - RQ3: Does adaptive / coordinated light control delay or prevent gridlock compared with fixed-time control?

### 2. Related Work (1–1.5 pages)
- Nagel–Schreckenberg cellular-automaton traffic model (random braking → jams)
- Sugiyama et al. experiment: real jams with no bottleneck
- Fundamental diagram of traffic flow (Greenshields)
- Self-organizing / adaptive traffic lights (Gershenson; max-pressure control by Varaiya)
- Agent-based modelling in general (Bonabeau; Epstein); NetLogo (Wilensky)
- End with a short "gap": what our model adds (combining heterogeneous drivers + comparing 3 light policies with Monte Carlo sweeps).

### (a) Conceptual Model & Agent Specifications (2–3 pages) — **worth 10 marks**
Use the **ODD protocol** structure (Overview, Design concepts, Details; Grimm et al.). Include:
1. **Purpose** of the model.
2. **Entities & state variables:** tables for `cars` and `lights` (variable, type, range, meaning). Get the exact names from the code.
3. **Driver heterogeneity table:** cautious / normal / aggressive with max-speed, acceleration, safe gap, random-brake probability.
4. **Decision rules (micro-rules)** written as rules or pseudo-equations, for example:
   - if gap ahead < safe-gap **or** light ahead is red → `speed ← max(0, speed − decel)`
   - else → `speed ← min(max-speed, speed + accel)`
   - with probability `random-braking` → `speed ← max(0, speed − decel)` (stochastic)
5. **Sense → Think → Act** cycle diagram for a car (draw.io or PowerPoint).
6. **Light agent decision logic** (short; M3 covers details in (d)).
7. **Design concepts:** emergence, sensing, interaction, stochasticity, observation.
8. Link to course theory: reactive agents (Ch. 2), cars are reactive agents with no planning.

> Rubric for Exemplary: "Flawlessly articulates agent states, heterogeneous breeds, and decision calculus. Explicitly defines local micro-rules and justifies ABMS over top-down EBM."

---

## 4. Your adopted code: car agents

Learn these procedures: `setup-cars`, `move-cars` (and any helper it calls, e.g., checking the car or light ahead).

**Practise these live tweaks** (open the Code tab, change, press Check, run):
1. Make aggressive drivers' max speed higher or lower.
2. Change the safe gap of cautious drivers.
3. Set `random-braking` to 0 and show that phantom jams disappear.
4. Change the colour of each driver type.
5. Make cars count how many times they stopped (add a variable, increase it in `move-cars`).

**Likely examiner questions (prepare answers):**
- "Where in the code does a car decide to brake?" → point to the line in `move-cars`.
- "Why do jams appear even when there are no traffic lights?" → random braking + reaction delay; a small slowdown spreads backwards (Nagel–Schreckenberg).
- "What makes the drivers heterogeneous?" → different max-speed, accel, safe gap and brake probability per `driver-type`.
- "Why is this ABMS and not an equation model?"

---

## 5. Demo Slot 1 (about 3 min): Problem + car agents

1. (30 s) Problem: congestion emerges from individual drivers, and our governance tool is the traffic light.
2. (1 min) Car agent design: 3 driver types, sense-think-act. Show the `move-cars` code briefly.
3. (1.5 min) **Live:** run with lights on fixed and low density → smooth flow. Increase `random-braking` → stop-and-go waves appear. Point at the speed plot.

---

## 6. Suggested sources (IEEE format) — check each one yourself before citing

[1] J. M. Epstein, "Agent-based computational models and generative social science," *Complexity*, vol. 4, no. 5, pp. 41–60, 1999.
[2] K. Nagel and M. Schreckenberg, "A cellular automaton model for freeway traffic," *J. Phys. I France*, vol. 2, no. 12, pp. 2221–2229, 1992.
[3] Y. Sugiyama *et al.*, "Traffic jams without bottlenecks—experimental evidence for the physical mechanism of the formation of a jam," *New J. Phys.*, vol. 10, 033001, 2008.
[4] B. D. Greenshields, "A study of traffic capacity," *Proc. Highway Research Board*, vol. 14, pp. 448–477, 1935.
[5] C. Gershenson, "Self-organizing traffic lights," *Complex Systems*, vol. 16, no. 1, pp. 29–53, 2005.
[6] P. Varaiya, "Max pressure control of a network of signalized intersections," *Transp. Res. Part C*, vol. 36, pp. 177–195, 2013.
[7] E. Bonabeau, "Agent-based modeling: Methods and techniques for simulating human systems," *Proc. Natl. Acad. Sci.*, vol. 99, suppl. 3, pp. 7280–7287, 2002.
[8] V. Grimm *et al.*, "The ODD protocol: A review and first update," *Ecol. Model.*, vol. 221, no. 23, pp. 2760–2768, 2010.
[9] U. Wilensky, *NetLogo*. Evanston, IL: Center for Connected Learning and Computer-Based Modeling, Northwestern Univ., 1999.
[10] M. Wooldridge, *An Introduction to MultiAgent Systems*, 2nd ed. Chichester, U.K.: Wiley, 2009.
[11] D. Helbing, "Traffic and related self-driven many-particle systems," *Rev. Mod. Phys.*, vol. 73, no. 4, pp. 1067–1141, 2001.

---

## 7. GitHub: what you commit

- `report/sections/01_intro_related_work.md`
- `report/sections/03a_conceptual_model.md`
- `report/sections/00_abstract.md`
- `report/sections/references.md`
- `data/` your experiment CSVs

Commit **small and often** (at least once a day) with clear messages, e.g., `Add related work on Nagel-Schreckenberg model`.
