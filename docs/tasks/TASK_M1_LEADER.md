# Task Sheet — Member 1 (Leader)

**Name:** ____________________
**Role:** Developer · Experiments · Charts · Final report editor
**Deadline:** Wednesday, 16 Dec 2026 (submission + live demo)
**Why this role:** you built the model and can run everything on your laptop in minutes. Doing the technical work yourself is faster than teaching three people to do it.

---

## 1. Your jobs

| Job | Status |
|---|---|
| NetLogo model (`model/traffic.nlogox`) | ✅ done |
| GitHub repo + folder layout | ✅ done |
| Lecturer approval for the topic | ⬜ send today |
| Invite M2, M3, M4 to GitHub | ⬜ today |
| Run **all** experiments E1–E4 (≈ 12 min total) | ⬜ Fri 11 Dec |
| Make all charts (chart script) | ⬜ Fri 11 Dec |
| 1-hour code walkthrough for the team (record it) | ⬜ Sat 12 Dec |
| Report: Implementation, Experimental Design, Appendix | ⬜ Sun 13 Dec |
| Compile + format the full report | ⬜ Mon 14 Dec |
| Run 2 demo rehearsals | ⬜ Mon 14 + Tue 15 Dec |

---

## 2. Day by day

**Thu 10 Dec**
- [ ] Send the lecturer the approval message (template in §5). Keep the reply.
- [ ] Invite M2, M3, M4 on GitHub (repo → Settings → Collaborators).
- [ ] Send each member their task sheet. Create the shared Google Doc for the report with one heading per section.

**Fri 11 Dec**
- [ ] Run E1–E4 headless and commit the CSVs to `data/` (commands in `experiments/README.md`).
- [ ] Make the charts → `figures/`. Send them to M4 by Friday night.

**Sat 12 Dec**
- [ ] 1-hour online code walkthrough (record it so members can rewatch):
  - the tick order in `go`
  - how a car decides in `drive`
  - how a light decides in `want-to-switch?`
  - where the sliders are used
  - each member's 3 live tweaks
- [ ] Write **Experimental Design**.

**Sun 13 Dec**
- [ ] Write **Implementation & Code Architecture** + **Appendix**.
- [ ] Check all sections are in the Google Doc by 11:59 pm.

**Mon 14 Dec**
- [ ] Compile the report: one style, numbered figures and tables, IEEE references, contribution table.
- [ ] Rehearsal 1 (full 15 min, timed).

**Tue 15 Dec**
- [ ] Final edits → PDF.
- [ ] Rehearsal 2 + live-tweak drill (each member does their 3 tweaks).
- [ ] Backup: model on a USB drive + NetLogo 7.0.4 installed on a second laptop.

**Wed 16 Dec**
- [ ] Submit the report PDF + GitHub link. Open NetLogo before the demo, with the model loaded.

---

## 3. Your report sections

| Section | What to write | Length |
|---|---|---|
| **Experimental Design** | BehaviorSpace, 4 experiments (table from `experiments/README.md`), fixed settings, 1,000 ticks, 200-tick warm-up, 50 runs per setting and why, 95% CI formula (mean ± 1.96 × SD/√50) | 1–1.5 pages |
| **Implementation & Code Architecture** | NetLogo 7.0.4, breeds and their variables (table), procedure list, the **tick order** in `go` and why lights go before cars, interface screenshot, Git history | 2 pages |
| **Appendix** | Code (or link), experiment settings, Git log screenshot, **contribution table**, lecturer approval | as needed |

---

## 4. Your demo slot (Slot 3, about 4 min): how the code works

1. Open the Code tab and show the comment block at the top: the agents and the tick order.
2. `drive`: sense → think → act (point at `free-space-ahead`, the `ifelse`, `fd speed`).
3. `want-to-switch?`: the 3 light rules.
4. **Live tweak:** change something the examiner asks for, or for example change `yellow-time` in `set-constants` and press Check.

Let the members answer first when the examiner asks them. The rubric penalises one person dominating.

---

## 5. Lecturer approval message (template)

> Good day Dr. ______,
>
> Our group (______, ______, ______, ______) would like to propose an alternative domain for the ISP623 Group Project, under the "equivalent domain approved by the instructor" option.
>
> **Title:** Agent-Based Simulation of Emergent Traffic Congestion and Adaptive Traffic Light Governance Using NetLogo
>
> **Summary:** We model a city road grid in NetLogo with heterogeneous driver agents (cautious, normal, aggressive) that sense the car and traffic light ahead and decide to accelerate or brake, with random slowdowns. Congestion, stop-and-go waves and gridlock emerge from these local decisions. Traffic-light agents are the governance mechanism: we compare fixed-time, adaptive (sensor-based) and coordinated (neighbour-communicating) control, using BehaviorSpace sweeps (50 runs per condition) over car density, driver randomness and driver mix.
>
> We believe this matches the core problem statement (emergent breakdown from decentralised agents + empirical evaluation of governance) at the same complexity as the listed challenges. May we proceed?
>
> Thank you.
