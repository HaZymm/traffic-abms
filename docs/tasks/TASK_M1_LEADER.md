# Task Sheet — Member 1 (Leader)

**Name:** ____________________
**Role:** Sole developer · Project manager · Final report editor
**Project:** Agent-Based Simulation of Emergent Traffic Congestion and Adaptive Traffic Light Governance Using NetLogo
**Deadline:** Wednesday, 16 Dec 2026 (submission + live demo)
**Full plan:** `PROJECT_PLAN.md`

---

## 1. Your responsibilities

1. Get lecturer approval for the topic.
2. Write **all** the NetLogo code, NetLogo interface and BehaviorSpace experiments.
3. Run the GitHub repo and make sure **every member has commits**.
4. Teach the team the code so each person can explain and tweak their adopted module live.
5. Write the Implementation section + Appendix, then compile and edit the full report.

---

## 2. Daily checklist

### Thu 10 Dec — Kick-off
- [ ] Message the lecturer for topic approval (template below). Keep the reply as evidence.
- [ ] Create GitHub repo `traffic-abms` with the folder layout from `PROJECT_PLAN.md` §5.
- [ ] Invite M2, M3, M4 as collaborators. Add a `README.md` with the title, members, and how to run.
- [ ] Share `PROJECT_PLAN.md` + task files in the group chat.
- [ ] 30-min kick-off meeting: walk through the plan, deadlines, and the "everyone must tweak code live" rule.
- [ ] Commit the first empty `model/traffic.nlogox` with the interface sliders laid out.

### Fri 11 Dec — Environment + cars
- [ ] `setup-roads`: grid of roads and intersections (`road?`, `intersection?`, `direction` patch variables). Grid size from sliders.
- [ ] `setup-cars`: place `number-of-cars` on road patches, no two on the same patch. Assign `driver-type` using `percent-aggressive` / `percent-cautious`.
- [ ] `move-cars`: sense (car ahead, light ahead) → think (accelerate / brake / random slowdown with `random-braking`) → act (move, update `wait-time`).
- [ ] Check: with lights off and `random-braking` > 0, **phantom jams** (stop-and-go waves) appear.
- [ ] Commit at least 3 times today with clear messages.

### Sat 12 Dec — Lights, policies, metrics → Model v1
- [ ] `setup-lights` + `update-lights` with `traffic-light-method` chooser:
  - `fixed`: switch every `fixed-green-time` ticks
  - `adaptive`: stays green while cars keep arriving, switches when none are coming (within `smart-min-green` / `smart-max-green`)
  - `coordinated` (if time allows): also reads neighbour lights' queues
- [ ] `update-metrics` + reporters: `avg-speed`, `throughput`, `avg-wait`, `pct-stopped`, `max-queue`, `gridlocked?`
- [ ] Plots: speed vs. time, queue vs. time, flow vs. density. Monitors for every metric.
- [ ] Runtime intervention buttons: "rush hour +", "rush hour -", "cause incident", policy switch during a run.
- [ ] **Evening: push Model v1, tag `v0.1`, tell the team to download and play with it.**

### Sun 13 Dec — Experiments + teaching
- [ ] BehaviorSpace experiments (saved inside the .nlogox):
  - **E1:** `number-of-cars` 10→300 step 10 × `traffic-light-method` × 50 repetitions (4,500 runs)
  - **E2:** `random-braking` 0→0.5 step 0.1 × `traffic-light-method` × 50 repetitions at 150 cars (900 runs)
  - **E3:** `percent-aggressive` 0→80% × `traffic-light-method` × 50 repetitions (750 runs)
  - **E4:** time series, 3 policies × 50 repetitions at 175 cars (150 runs)
  - 1,000 ticks per run, 200-tick warm-up, table output.
- [ ] Split the runs across the team's laptops: **Leader = E1, M2 = E2, M3 = E3, M4 = E4**. Each person commits their own CSVs to `data/` (see `experiments/README.md`).
- [ ] Write `analysis/plot_results.py` (mean ± 95% CI, time series with error bands, flow-vs-density, bar charts per policy). Show M4 how to run it.
- [ ] **1-hour code walkthrough** with the team. Assign adopted modules: M2 = cars, M3 = lights, M4 = metrics/BehaviorSpace.

### Mon 14 Dec — Polish + your report section
- [ ] Fix bugs reported by the team. Add comments to every procedure (examiners read the code).
- [ ] Error handling: e.g., stop with a message if `number-of-cars` > available road patches.
- [ ] Update README: how to run, parameters, experiment list.
- [ ] Write your report sections (see §3). Commit to `report/sections/`.
- [ ] Check by 11:59 pm: every member's section draft is in the repo.

### Tue 15 Dec — Compile + rehearse
- [ ] **Code freeze:** tag `v1.0`. After this, only critical bug fixes.
- [ ] Merge all sections into the final report (one style, numbered figures and tables, IEEE references, contribution table).
- [ ] Run **2 timed rehearsals** of the 15-min demo.
- [ ] **Live-tweak drill:** ask each member to make 3 random code changes in their module (list in their task file). Repeat until each change takes them under 1 minute.
- [ ] Prepare a backup: model on a USB drive + a second laptop with NetLogo installed.

### Wed 16 Dec — Submit + defend
- [ ] Submit report (PDF) + GitHub link / .nlogox file.
- [ ] Open NetLogo before the demo starts, model loaded, `setup` pressed.

---

## 3. Your report sections

| Section | Contents | Length |
|---|---|---|
| **Implementation & Code Architecture** | NetLogo 7.0.4. Breeds and their variables (table). Procedure list with one-line purpose. **Tick schedule** (what happens each tick, in order, and why: lights before cars). Data structures (patch variables, agentsets). Stochastic elements. Git workflow + commit summary. Screenshot of the interface. | 2–3 pages |
| **Appendix** | Full code listing (or link), BehaviorSpace experiment settings, Git log screenshot, **member contribution table**, lecturer approval note. | as needed |
| **Final edit** | Consistent tone and terms. Figures numbered and cited in the text. IEEE references. Cover page, table of contents. Page limit if the lecturer set one. | — |

---

## 4. Your demo slot (Slot 2, about 3 min)

1. Show the interface: sliders, chooser, monitors, plots.
2. Open the Code tab: explain the breeds, state variables and **tick schedule** inside `go`.
3. Explain how randomness works (`random-braking`, random placement, driver mix) and why we run 50 repetitions.
4. Show the GitHub commit history briefly.

You are also the backup for any question another member gets stuck on, but **let them answer first**: the rubric penalises one person dominating.

---

## 5. Lecturer approval message (template)

> Assalamualaikum / Good day Dr. ______,
>
> Our group (members: ______, ______, ______, ______) would like to propose an alternative domain for the ISP623 Group Project, under the "equivalent domain approved by the instructor" option.
>
> **Title:** Agent-Based Simulation of Emergent Traffic Congestion and Adaptive Traffic Light Governance Using NetLogo
>
> **Summary:** We will model a city road grid in NetLogo with heterogeneous driver agents (cautious, normal, aggressive) that sense the car ahead and traffic lights, and decide to accelerate or brake with stochastic slowdowns. Congestion, stop-and-go waves and gridlock emerge from these local decisions. Traffic-light agents act as the governance mechanism: we compare fixed-time, adaptive (queue-sensing) and coordinated (neighbour-communicating) control policies, using BehaviorSpace sweeps (≥50 runs per condition) over car density and driver behaviour.
>
> We believe this matches the core problem statement (emergent breakdown from decentralized agents + empirical evaluation of governance) at equal complexity to the listed challenges. May we proceed?
>
> Thank you.

---

## 6. Things only you can unblock

- Model v1 by **Sat 12 Dec evening**. Every report section after that depends on it.
- The code walkthrough on **Sun 13 Dec**. Without it, members can't do the live tweaks.
