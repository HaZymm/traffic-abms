# Task Sheet — Member 3

**Name:** ____________________
**Role:** Model describer: how the agents and the city work
**Deadline:** Wednesday, 16 Dec 2026 (submission + live demo)
**Why this role:** you describe what is already built. The model's **Info tab** has almost everything you need. You only use NetLogo to watch it and take screenshots, not to code.

---

## 1. Your jobs

1. Write: **(a) Conceptual Model & Agent Specifications**, **(b) Environment & Spatial Topology**, **Limitations & Future Work**.
2. Take the **screenshots** of the city for the report.
3. Present **Demo Slot 2** (about 3 min): show the city running and explain the agents.

---

## 2. Day by day

**Thu 10 Dec**
- [ ] Accept the GitHub invite. Install **NetLogo 7.0.4**. Download `model/traffic.nlogox` from the repo.
- [ ] Open it, read the **Info tab**, press SETUP and GO, and try **Follow one car**.

**Fri 11 Dec**
- [ ] Take screenshots: the whole city, a close-up of one junction, a followed car, a jam, and gridlock.
- [ ] Write **(b) Environment** in the shared Google Doc.

**Sat 12 Dec**
- [ ] Watch the Leader's code walkthrough.
- [ ] Write **(a) Conceptual Model**.

**Sun 13 Dec**
- [ ] Write **Limitations**. Upload a copy of your sections to GitHub (§6). Everything done by 11:59 pm.

**Mon 14 Dec**
- [ ] Send your 1–2 slides to M2. Rehearsal 1.

**Tue 15 Dec**
- [ ] Rehearsal 2 + your live tweaks (§4).

---

## 3. What to write

### (a) Conceptual Model & Agent Specifications (2–3 pages) — **10 marks**
Use the **ODD** structure (Overview, Design concepts, Details):
1. **Purpose** of the model (one paragraph).
2. **Agents and their variables:** a table for cars and one for lights (copy the variable lists and comments from the top of the Code tab).
3. **The 3 driver types:** the table in the Info tab, "FOR THE REPORT: EXACT NUMBERS".
4. **Car decision rules** written as simple rules:
   - free space > speed + safe gap → speed up (up to max speed)
   - otherwise → brake
   - with probability `random-braking` × brake factor → brake for no reason
   - never move further than the free space
5. A **Sense → Think → Act** diagram for a car (PowerPoint or draw.io).
6. **Light decision rules** for fixed, adaptive and coordinated (Info tab, "HOW DOES A TRAFFIC LIGHT DECIDE?").
7. **Design concepts:** emergence, sensing, interaction, randomness, what is measured.
8. Link to the course: cars are **reactive agents** (Chapter 2); coordinated lights use **agent communication** (an "inform" message, Chapter 5).

### (b) Environment & Spatial Topology (1.5 pages)
- 3 × 3 blocks, roads 15 cells long, one-way (horizontal roads go right, vertical roads go down).
- The map **wraps around**: cars leaving one edge come back on the other. Why: the number of cars stays constant.
- 9 junctions, each with one light agent and two traffic-light icons.
- One tick = one step. The order inside a tick: lights decide, cars move, metrics are measured.
- Annotated screenshot of the city (label roads, junctions, lights, buildings and parks, car colours).
- Table of every slider: name, range, default.

### Limitations & Future Work (0.5 page)
- One-way roads, no turning, no pedestrians, made-up units, not based on real traffic data.
- Future work: real Malaysian junction data, turning cars, lights that learn (reinforcement learning), bigger cities.

---

## 4. Demo Slot 2 (about 3 min): the city and its agents

1. Press SETUP and GO at 60 cars. Explain what is on screen: roads and arrows, lights, car colours.
2. Press **Follow one car** and read out the box on the right as the car meets a red light.
3. Explain the 3 driver types (switch `colour-cars-by` to driver type).

**Live tweaks to practise:**
1. Change `animation-speed` and `colour-cars-by`.
2. In the Code tab, find `set-driver-type` and change the cautious driver's `safe-gap`.
3. In `set-constants`, change `yellow-time` from 3 to 5 and press Check.

**Likely question:** "What does a car actually see?" Up to 5 cells ahead: the nearest car, or a red or yellow light at the next junction. Nothing else.

---

## 5. Help

Everything about the rules is in the model's **Info tab** and in the comments at the top of the **Code tab**. If something is unclear, ask the Leader. Don't guess.

---

## 6. GitHub (2 minutes, no software needed)

When a section is finished: open the repo on github.com → folder `report/sections/` → **Add file → Upload files** → upload your section and screenshots → short message such as `Add environment section` → **Commit changes**.
