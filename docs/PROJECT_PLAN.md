# ISP623 Group Project — Draft Plan

**Title:** Agent-Based Simulation of Emergent Traffic Congestion and Adaptive Traffic Light Governance Using NetLogo
**Weight:** 30% (Report + Codebase 15% · Live Demo & Defense 15%)
**Team:** 4 members (Member 1 = Leader)
**Deadline:** Wednesday, 16 December 2026 (submission + live demo)
**Working model:** Leader writes **all code**. Members 2–4 write the report. Report sections and demo slots are split across all 4.
**Task files:** see `tasks/` folder (one file per member).

---

## 0. Important first action (Leader, Day 1)

Our topic is **not one of the 3 listed challenges** (Microgrid, Epidemic, Flash Crash). The spec allows "an equivalent domain of equivalent complexity **approved by the course instructor**", so we need to:

- [ ] Send the lecturer a short proposal (title, 1-paragraph summary, agent breeds, governance mechanism) and **get written approval** before coding.
- How we match the spec's core problem statement: congestion and gridlock **emerge** from decentralized driver decisions (no central rule says "make a jam"). The **governance mechanism** we evaluate is the traffic-light control policy (fixed-time vs. adaptive vs. coordinated). This is the same idea as "circuit breakers" in Challenge 3.

---

## 1. What we must submit (from the spec)

| # | Deliverable | What it needs | Marks |
|---|-------------|---------------|-------|
| 1 | **NetLogo model (.nlogox)** | Heterogeneous agent breeds, local sensing loops, spatial topology (road grid), stochastic updates. Clean modular procedures. **Version-controlled on Git with regular commits from every member.** | Report rubric C2 (12) |
| 2 | **Parameter sweeps** | BehaviorSpace, **≥ 50 runs per condition**, **≥ 2 independent control variables**, CSV export. Must find tipping points / phase transitions. | C3 (10) |
| 3 | **Technical report** | (a) Conceptual model & agent specs · (b) Environment & spatial topology · (c) Emergence analysis with charts + **confidence intervals** · (d) Governance evaluation. IEEE citations. | C1 (10), C4 (10), C5 (8) |
| 4 | **15-min live demo & defense** | Run model live, change sliders at runtime, explain code (tick scheduling, state variables), **every member must edit code live** when asked. | 50 raw marks |

> **Academic integrity:** code is checked for similarity. NetLogo's Models Library has a "Traffic Grid" model — we must **write our own code** and cite it as inspiration only. Uncredited template code = Unsatisfactory.

---

## 2. Model design (draft)

### 2.1 Environment / spatial topology
- Grid road network: `city-size` × `city-size` blocks (default 3×3), each block `road-length` patches (default 15).
- Road patches vs. non-road patches; intersection patches hold a traffic light.
- Lanes: horizontal roads (eastbound) and vertical roads (southbound); world wraps (torus) so cars circulate. *(Optional stretch: two-way roads.)*

### 2.2 Agent breeds (heterogeneous)

**A. Vehicles** (one breed `cars` with a `driver-type`, or separate breeds)

| Driver type | Max speed | Accel / decel | Safe gap | Random-brake prob |
|---|---|---|---|---|
| Cautious | low | low / high | large | higher |
| Normal | medium | medium | medium | medium |
| Aggressive | high | high / low | small | low |

- **State variables:** `speed`, `max-speed`, `accel`, `decel`, `safe-gap`, `wait-time`, `stopped?`, `trips-done`, `driver-type`
- **Sense → Think → Act (each tick):**
  1. *Sense:* look ahead up to `vision` patches for the nearest car or a red/yellow light.
  2. *Think:* if gap < `safe-gap` or light is red → brake; else → accelerate toward `max-speed`. With probability `random-braking`, randomly brake (Nagel–Schreckenberg rule → this is the stochastic update that creates **phantom jams**).
  3. *Act:* move forward by `speed`; update `wait-time` if stopped.

**B. Traffic-light controllers** (breed `lights`, one per intersection)
- **State:** `phase` (NS-green / EW-green), `timer`, `smart-min-green`, `smart-max-green`, `queue-ns`, `queue-ew`
- **Local sensing:** count stopped cars on each approach within N patches.
- **Policies (the governance mechanism — selected by a chooser):**
  1. **Fixed-time (baseline):** switch every `fixed-green-time` ticks, regardless of traffic.
  2. **Adaptive / actuated (local):** stay green while cars keep arriving (sensor on the last 3 cells), switch when none are coming and someone waits, respecting `smart-min-green` and `smart-max-green`.
  3. **Coordinated (communicating):** lights also read neighbour lights' queues (message passing between agents, links to Ch.5 Agent Communication / Ch.6 cooperation) to create a "green wave" and prevent spillback.

### 2.3 Emergent phenomena we expect to show
- **Phantom jams / stop-and-go waves** from random braking alone (no lights needed).
- **Phase transition:** free flow → congested → **gridlock** as car density passes a critical value.
- **Spillback:** a queue at one intersection blocks the upstream intersection (congestion spreads).
- **Fundamental diagram:** flow rises with density, peaks, then collapses → classic phase plot for the report.

### 2.4 Metrics (monitors + plots + BehaviorSpace reporters)
- Average speed · Throughput (cars passing intersections per tick) · Average wait time
- % cars stopped · Max / average queue length · Gridlock flag (e.g., > 90% stopped for 50 ticks)

### 2.5 Interface (needed for live demo)
- Sliders: `number-of-cars`, `random-braking`, `percent-aggressive`, `percent-cautious`, `fixed-green-time`, `smart-min-green`, `smart-max-green`, grid size
- Chooser: `traffic-light-method` (fixed / adaptive / coordinated)
- Buttons: `setup`, `go`, `step`, **runtime intervention buttons** ("rush hour +", "rush hour -", "cause incident (breakdown)", switch policy mid-run)
- Plots: avg speed vs time, queue length vs time, flow vs density

---

## 3. Experiments (BehaviorSpace)

| Experiment | Independent variables | Runs |
|---|---|---|
| **E1 — Density × Policy** (main) | `number-of-cars` = 5, 10, … 200 (40 levels) × `traffic-light-method` (3) | 40 × 3 × **50** = 6,000 |
| **E2 — Driver behaviour × Policy** | `random-braking` = 0, 0.1, … 0.5 (6) × `traffic-light-method` (3), 80 cars | 6 × 3 × **50** = 900 |
| **E3 — Driver mix × Policy** | `percent-aggressive` = 0, 20, … 80% × policy, 80 cars | 5 × 3 × **50** = 750 |
| **E4 — Time series** | 3 policies at 110 cars, metrics every 10 ticks | 3 × **50** = 150 |

- Each run: e.g., 1,000 ticks, record metrics every tick (or final + averages after warm-up of 200 ticks).
- Export CSV ("table" output) → analyse in Python (pandas + matplotlib) or Excel.
- **Charts required:** time series with **95% CI error bands**, density-vs-flow phase plot, bar charts baseline vs. adaptive vs. coordinated with CIs, tipping-point identification.

---

## 4. Report outline (formal technical report)

1. Abstract
2. Introduction & problem statement (why traffic congestion, why ABMS not equation-based models)
3. Related work (Nagel–Schreckenberg, Epstein generative science, adaptive signal control, NetLogo) — IEEE citations
4. **(a)** Conceptual model & agent specifications (breeds, states, micro-rules, decision equations; ODD protocol recommended)
5. **(b)** Environment & spatial topology setup
6. Implementation (code architecture, tick schedule, Git workflow)
7. Experimental design (BehaviorSpace setup, variables, replication count)
8. **(c)** Emergent phenomena analysis (charts + CIs, phase transitions, micro → macro explanation)
9. **(d)** Governance / intervention evaluation (fixed vs. adaptive vs. coordinated, statistical comparison)
10. Limitations & future work
11. Conclusion · References (IEEE) · Appendix (code listing, BehaviorSpace XML, contribution table)

---

## 5. Role split (convenience first, not equal)

The work is split so each person does what fits them, not the same amount.

| Member | Role | Report sections | Uses NetLogo? | Demo slot |
|---|---|---|---|---|
| **M1 (Leader)** | Developer · experiments · charts · final editor | Experimental Design, Implementation & Code Architecture, Appendix, compile + format | Yes (everything) | Slot 3: how the code works (~4 min) |
| **M2** | Writer and researcher · references · slide deck | Abstract, Introduction, Related Work, Conclusion, IEEE references | Only to practise the demo | Slot 1: the problem (~2 min) |
| **M3** | Model describer · screenshots | (a) Conceptual Model & Agents, (b) Environment, Limitations | Watch + screenshots | Slot 2: the city and its agents, live (~3 min) |
| **M4** | Results analyst | (c) Emergence Analysis, (d) Governance Evaluation, results table, chart captions | Demo only | Slot 4: make gridlock live + results (~4 min) |

Q&A (~2 min): everyone. Let the person whose topic it is answer first.

**What makes it convenient:**
- The Leader runs **all** experiments and makes **all** charts. It takes about 12 minutes on his laptop, so nobody else needs to learn BehaviorSpace or Python.
- Everyone writes in **one shared Google Doc** (one heading per section).
- GitHub needs no software: members upload a copy of their finished section on github.com (**Add file → Upload files**), which gives each person their own commits.

### Still required by the rubric
- **Demo C4 (10 marks):** every member must make a small live change when asked. Each task sheet has **3 easy tweaks** to practise.
- **Report C2:** a Git commit history. The members' uploads cover their part.
- The Leader's **1-hour code walkthrough** (Sat 12 Dec, recorded) is how everyone learns enough to answer questions.

### GitHub repo layout
```
traffic-abms/
├── model/traffic.nlogox          ← the model (Leader)
├── experiments/                 ← how the experiments are set up
├── data/                        ← CSV results (Leader)
├── analysis/                    ← chart script (Leader)
├── figures/                     ← charts for the report (Leader)
├── report/sections/             ← each member uploads their finished section
├── slides/                      ← slide deck (M2)
└── docs/                        ← plan + task sheets
```

---

## 6. Timeline (Thu 10 Dec → Wed 16 Dec)

| Date | Leader | M2 (writer) | M3 (model describer) | M4 (results) |
|---|---|---|---|---|
| **Thu 10** | Approval email · invite members · share task sheets · create the Google Doc | Read plan · start sources | Install NetLogo · read Info tab · try the model | Install NetLogo · read Info tab + experiments guide |
| **Fri 11** | Run all experiments · make charts → send to M4 | Introduction + Related Work | Screenshots · (b) Environment | Play with gridlock + light methods |
| **Sat 12** | **Code walkthrough (1 hr, recorded)** · Experimental Design | References | (a) Conceptual Model | (c) Emergence |
| **Sun 13** | Implementation + Appendix | Abstract + Conclusion | Limitations | (d) Governance + results table |
|  | **All sections in the Google Doc + uploaded to GitHub by 11:59 pm** | | | |
| **Mon 14** | Compile + format report · Rehearsal 1 | Build slide deck · Rehearsal 1 | Slides to M2 · Rehearsal 1 | Slides to M2 · Rehearsal 1 |
| **Tue 15** | Final PDF · Rehearsal 2 + live-tweak drill | Proofread · Rehearsal 2 | Rehearsal 2 | Rehearsal 2 |
| **Wed 16** | **Submit + demo** | Demo | Demo | Demo |

**Daily:** a 10-minute check-in in the group chat each night: what's done, what's blocked.

---

## 7. Remaining open items

1. Lecturer approval of the topic (Leader).
2. Member names in the task sheets.
3. Chart script (`analysis/`) — Leader, Fri 11 Dec.
