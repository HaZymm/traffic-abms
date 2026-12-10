# Task Sheet — Member 2

**Name:** ____________________
**Role:** Writer and researcher · Reference list · Slide deck
**Deadline:** Wednesday, 16 Dec 2026 (submission + live demo)
**Why this role:** pure reading and writing. You don't need NetLogo to do your sections. You only need it to practise your demo slot.

---

## 1. Your jobs

1. Write: **Abstract, Introduction, Related Work, Conclusion**.
2. Keep the **reference list** in IEEE format for the whole report.
3. Put the **slide deck** together: collect one or two slides from each member, plus your own.
4. Present **Demo Slot 1** (about 2 min).

---

## 2. Day by day

**Thu 10 Dec**
- [ ] Accept the GitHub invite. Read `docs/PROJECT_PLAN.md` and the model's Info tab, or ask the Leader for a screenshot.
- [ ] Start reading the sources in §5.

**Fri 11 Dec**
- [ ] Write **Introduction** + **Related Work** in the shared Google Doc.

**Sat 12 Dec**
- [ ] Watch the Leader's code walkthrough (live or the recording).
- [ ] Finish the reference list.

**Sun 13 Dec**
- [ ] Write the **Abstract** and **Conclusion**, using M4's result numbers.
- [ ] Upload a copy of your sections to GitHub (§6). Everything done by 11:59 pm.

**Mon 14 Dec**
- [ ] Build the slide deck: collect slides from everyone, keep one consistent style.
- [ ] Rehearsal 1.

**Tue 15 Dec**
- [ ] Proofread the whole report. Rehearsal 2 + your live tweaks (§4).

---

## 3. What to write

### Introduction (1–1.5 pages)
- Traffic congestion as a real problem (time and money lost; Klang Valley is a good example).
- Congestion is **emergent**: no single driver causes it.
- **Why agent-based modelling, not equations:** drivers are different from each other, they only react to what is near them, and the road layout matters. Use the EBM vs ABMS table in the Chapter 7 study guide. The rubric asks for this explicitly.
- Epstein: *"If you didn't grow it, you didn't explain it."*
- 3 research questions:
  - RQ1: At how many cars does the city switch from flowing to gridlock?
  - RQ2: How does random braking create jams?
  - RQ3: Do smart traffic lights (adaptive, coordinated) delay gridlock compared with a fixed timer?

### Related Work (1–1.5 pages)
- Nagel–Schreckenberg: random braking creates jams.
- Sugiyama et al.: real jams appear with no bottleneck.
- Fundamental diagram of traffic flow (Greenshields).
- Smart and self-organising traffic lights (Gershenson; Varaiya's max-pressure).
- Agent-based modelling in general (Bonabeau; Epstein); NetLogo (Wilensky).
- Finish with what our model adds: different driver types + 3 light methods compared over many repeated runs.

### Abstract (150–250 words, write it last)
Problem → method (NetLogo, driver and light agents, 50 runs per setting) → main findings (numbers from M4) → which light method works best.

### Conclusion (0.5 page)
Answer RQ1–RQ3 in one or two sentences each, with numbers from M4.

---

## 4. Demo Slot 1 (about 2 min): the problem

1. Slide: why traffic jams matter, and that nobody "decides" to make one.
2. Slide: why we used agent-based modelling.
3. Slide: our 3 research questions.

**Live tweaks to practise** (the examiner may ask anyone):
1. Move `number-of-cars` and press SETUP.
2. Move `random-braking` from 0 to 0.4 while it runs, and say what happens (more stop-and-go waves).
3. In the Code tab, find `set-driver-type` and change an aggressive driver's `max-speed`.

**Likely question:** "Why is this agent-based and not an equation model?" Every car decides for itself based only on what it sees, and the jam appears from that. Equations would just assume an average driver.

---

## 5. Sources (IEEE format) — check each one yourself before citing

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

---

## 6. GitHub (2 minutes, no software needed)

When a section is finished: open the repo on github.com → folder `report/sections/` → **Add file → Upload files** → upload your section (.docx or .md) → write a short message such as `Add introduction` → **Commit changes**. Do this once per section; your commits count towards the marks.
