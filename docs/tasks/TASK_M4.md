# Task Sheet — Member 4

**Name:** ____________________
**Role:** Results analyst: what the experiments show
**Deadline:** Wednesday, 16 Dec 2026 (submission + live demo)
**Why this role:** the Leader runs the experiments and gives you finished charts. You don't run anything; you **explain** what the charts show and why.

---

## 1. Your jobs

1. Write: **(c) Emergent Phenomena Analysis**, **(d) Governance Evaluation**, and the **results summary table**.
2. Write a caption for every chart.
3. Present **Demo Slot 4** (about 4 min): make gridlock happen live, then show the results.

---

## 2. Day by day

**Thu 10 Dec**
- [ ] Accept the GitHub invite. Install **NetLogo 7.0.4** (for the demo only). Read the model's Info tab and `experiments/README.md`.

**Fri 11 Dec**
- [ ] Play with the model: push it into gridlock with **+ Rush hour cars**, then try each traffic-light method.
- [ ] Charts arrive from the Leader on Friday night.

**Sat 12 Dec**
- [ ] Watch the Leader's code walkthrough.
- [ ] Write **(c) Emergence** in the shared Google Doc.

**Sun 13 Dec**
- [ ] Write **(d) Governance** + the results table. Send the key numbers to M2 for the Abstract.
- [ ] Upload a copy of your sections to GitHub (§6). Everything done by 11:59 pm.

**Mon 14 Dec**
- [ ] Send 2 results slides to M2. Rehearsal 1.

**Tue 15 Dec**
- [ ] Rehearsal 2 + your live tweaks (§4).

---

## 3. What to write

For every point: **show the chart → give the numbers → explain which agent rule caused it.**

> Rubric warning: "Identifies macro-outcomes but fails to explain how micro-rules generated them" = only Developing. Always link each pattern back to a car or light rule.

### (c) Emergent Phenomena Analysis (2–3 pages) — part of 10 + 8 marks
1. **Phantom jams:** random braking. One car brakes, the car behind brakes harder, and a wave of stopping moves backwards. No accident needed. (Chart from E2.)
2. **Tipping point:** the city flows up to about 60 cars (the most cars get through junctions there), jams from about 100, and freezes completely at 120–140. A small increase in cars causes a big collapse. That's non-linear. (Charts from E1.)
3. **How gridlock spreads:** a car stuck inside a junction blocks the crossing road, which blocks the junction before it, and so on in a loop.
4. **Hard to undo:** removing cars after gridlock often doesn't fix it.

### (d) Governance Evaluation (2 pages) — part of 10 marks
1. The 3 light methods in one sentence each (Info tab).
2. Compare them with the charts: waiting time, speed, % of runs that froze, with 95% confidence intervals.
3. **Main finding:** smart lights cut waiting a lot in light traffic (30–60% in our pilot) but help little near gridlock. Once the roads are full, switching lights can't create space.
4. **Trade-offs:** fixed is simple and predictable; adaptive needs road sensors; coordinated needs lights to talk to each other.
5. Link to the course: traffic lights are a **social law** that limits what agents may do so the system doesn't break down, like the circuit breakers in the 2010 Flash Crash case in Chapter 7.

### Results summary table
Rows = the 3 light methods. Columns = average speed, waiting time, cars when gridlock starts. Each value as mean ± CI.

---

## 4. Demo Slot 4 (about 4 min): make it break, then show the proof

1. Live: start at 60 cars with `fixed`. Press **+ Rush hour cars** 3 times. The status goes Busy → Heavy jam → GRIDLOCK.
2. Live: press SETUP at 110 cars and run it once with `fixed`, then with `coordinated`. Turn `same-run-again?` ON so it's a fair comparison.
3. Slides: the tipping-point chart and the light-method comparison chart. Say the key numbers.

**Live tweaks to practise:**
1. Change `smart-min-green` and `smart-max-green` and explain what each does.
2. Press **Cause a breakdown** and show the queue growing behind it.
3. In `set-constants`, change `gridlock-threshold` from 95 to 90 and press Check.

**Likely question:** "How do you know it's emergence and not programmed?" There is no rule anywhere that says "make a jam". Each car only reacts to the road just ahead, and the jam grows out of that.

---

## 5. Things to know about the numbers

- Every setting was run **50 times**. The error bands show the 95% confidence interval: mean ± 1.96 × SD / √50.
- The first 200 ticks are ignored (warm-up), because cars start in random places.
- In gridlocked runs, "delay per crossing" becomes huge because almost no car crosses. Use **"% of runs that froze"** for the high-traffic part instead.

---

## 6. GitHub (2 minutes, no software needed)

When a section is finished: open the repo on github.com → folder `report/sections/` → **Add file → Upload files** → upload your section → short message such as `Add governance evaluation` → **Commit changes**.
