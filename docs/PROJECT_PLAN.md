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
- Grid road network: `city-size` × `city-size` blocks (default 5×5), each block `road-length` patches (default 9).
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
| **E1 — Density × Policy** (main) | `number-of-cars` = 10, 20, … 300 (30 levels) × `traffic-light-method` (3) | 30 × 3 × **50** = 4,500 |
| **E2 — Driver behaviour × Policy** | `random-braking` = 0, 0.1, … 0.5 (6) × `traffic-light-method` (3), 150 cars | 6 × 3 × **50** = 900 |
| **E3 — Driver mix × Policy** | `percent-aggressive` = 0, 20, … 80% × policy, 150 cars | 5 × 3 × **50** = 750 |
| **E4 — Time series** | 3 policies at 175 cars, metrics every 10 ticks | 3 × **50** = 150 |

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

## 5. Role split (confirmed)

**Leader writes all the code.** Members 2–4 write the report. Report sections and demo slots are divided across all 4 people.

| Member | Role | Report sections | Demo slot | Code part they must be able to explain and tweak live |
|---|---|---|---|---|
| **M1 (Leader)** | Sole developer, project manager, final editor | Implementation & Code Architecture, Appendix, final edit | Slot 2: architecture & tick schedule | Everything (backup for all) |
| **M2** | Report writer: concept & agents | Abstract, Introduction, Related Work, **(a)** Conceptual Model & Agent Specs, References | Slot 1: problem + car agents + phantom jam | Car procedures (`setup-cars`, `move-cars`) |
| **M3** | Report writer: environment & governance | **(b)** Environment & Topology, Experimental Design, **(d)** Governance Evaluation, Limitations | Slot 3: live policy switching + interventions | Traffic-light procedures (`setup-lights`, `update-lights`) |
| **M4** | Report writer: data & emergence | Data analysis & all charts, **(c)** Emergent Phenomena Analysis, Conclusion, formatting | Slot 4: experiment results & charts | Metrics, plots, BehaviorSpace setup |

### Risk: the rubric marks team code ownership
The rubric checks two things that hurt a "one person codes" team:
- **Demo C4 (10 marks):** "One student dominates… team cannot execute requested live adjustments; lack of code ownership" is the Unsatisfactory band. **Every member must edit code live** when the examiner asks.
- **Report C2:** "comprehensive Git commit history".

**Mitigation (built into the task files):**
1. Each member **adopts one code module** to explain and practise live tweaks on (see table above). The Leader runs a 1-hour code walkthrough on 13 Dec.
2. Each member **commits their own work to GitHub**: report section drafts (`report/sections/*.md`), their share of BehaviorSpace CSV runs (`data/`), and chart files (`figures/`). This gives everyone a visible commit history.
3. Each member runs part of the BehaviorSpace experiments on their own laptop, so they know how the experiments work.

### Planned code names (Leader confirms in the repo README once code exists)
- Sliders/chooser: `number-of-cars`, `random-braking`, `percent-aggressive`, `percent-cautious`, `traffic-light-method`, `fixed-green-time`, `smart-min-green`, `smart-max-green`
- Breeds: `cars` (with `driver-type`), `lights`
- Procedures: `setup` → `setup-roads`, `setup-lights`, `setup-cars` · `go` → `update-lights` → `move-cars` → `update-metrics` → `tick`

### GitHub repo layout
```
traffic-abms/
├── model/traffic.nlogox          ← Leader only
├── experiments/                 ← BehaviorSpace setup notes
├── data/                        ← CSV results (everyone commits their runs)
├── analysis/                    ← chart script (Leader) 
├── figures/                     ← exported charts (M4)
├── report/sections/             ← each member's section drafts (.md)
├── slides/
└── README.md
```

---

## 6. Timeline (6 days: Thu 10 Dec → Wed 16 Dec)

| Date | Leader (code) | Members (report) | Checkpoint |
|---|---|---|---|
| **Thu 10 Dec** | Get lecturer approval · create GitHub repo · invite members · share plan | Accept repo invite · install NetLogo 7.0.4 · read spec + plan · start reading sources | Kick-off meeting (30 min) |
| **Fri 11 Dec** | Roads environment + car agents working (phantom jams visible) | M2: Intro + Related Work draft · M3: (b) draft outline · M4: learn BehaviorSpace + chart tool | — |
| **Sat 12 Dec** | Traffic lights + 3 policies + metrics + plots · **Model v1 to team (evening)** | Everyone: play with Model v1, note behaviour/screenshots · M2: (a) draft | Meeting: model v1 review |
| **Sun 13 Dec** | BehaviorSpace experiments set up · chart script · **code walkthrough for team (1 hr)** | Each member runs their share of experiments, commits CSVs · M3: Experimental Design | Code walkthrough |
| **Mon 14 Dec** | Bug fixes · demo intervention buttons · README · Implementation section | M4: charts + (c) · M3: (d) · M2: finish (a) + refs · everyone: slides for own slot | All section drafts in repo by 11:59 pm |
| **Tue 15 Dec** | Compile + edit report · freeze code (tag `v1.0`) | Proofread · **live-tweak drills** · 2 full demo rehearsals (timed, 15 min) | Final rehearsal |
| **Wed 16 Dec** | Submit report + code | Present & defend | **SUBMISSION + DEMO** |

**Daily:** 10-minute check-in in the group chat each night: what's done, what's blocked.

---

## 7. Remaining open items

1. Lecturer approval of the topic (Leader, today).
2. Member names to fill into the task files.
3. Charts: Leader provides a Python script (`analysis/`); Excel is the fallback if Python isn't set up on M4's laptop.
4. Coordinated (communicating) light policy: core feature if time allows by Sat 12 Dec, otherwise drop and compare fixed vs. adaptive only.
