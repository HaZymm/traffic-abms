# Traffic ABMS

**Agent-Based Simulation of Emergent Traffic Congestion and Adaptive Traffic Light Governance Using NetLogo**

ISP623 Autonomous Agents · Group Project (30%) · Due **Wednesday, 16 Dec 2026**

| Member | Role |
|---|---|
| M1 (Leader) | Model, experiments, charts, final report editing |
| M2 | Introduction, Related Work, Abstract, Conclusion, references, slide deck |
| M3 | (a) Conceptual Model, (b) Environment, Limitations, screenshots |
| M4 | (c) Emergence Analysis, (d) Governance Evaluation, results table |

Full plan: [`docs/PROJECT_PLAN.md`](docs/PROJECT_PLAN.md) · Task sheets: [`docs/tasks/`](docs/tasks/)

---

## What the model does

Cars on a road grid are autonomous agents with three driver types (cautious, normal, aggressive). Each tick they **sense** the car and traffic light ahead, **decide** to accelerate or brake (with a random slowdown chance), and **act** by moving. Traffic jams, stop-and-go waves and gridlock **emerge** from these local rules; nothing in the code tells a jam to form.

Traffic lights are the **governance mechanism**. We compare three control policies:

| Policy | Rule |
|---|---|
| `fixed` | Switch every `fixed-green-time` ticks (baseline) |
| `adaptive` | Like a sensor-controlled light: stays green while cars keep arriving, switches when none are coming and someone waits (within `smart-min-green` / `smart-max-green`) |
| `coordinated` | Adaptive, plus each light receives a message from the next light about how full the road ahead is, and never sends cars into a full road |

## How to run

1. Install **[NetLogo 7.0.4](https://ccl.northwestern.edu/netlogo/download.shtml)**.
2. Open `model/traffic.nlogox`.
3. Set the sliders, press **setup**, then **go**.
4. Change sliders, the `traffic-light-method` chooser and the intervention buttons **while it runs**.
5. To study it slowly: lower `animation-speed`, press **Follow one car** (the box on the right says what that driver is doing and why), and turn on `show-queue-numbers?`.
6. Experiments: see [`experiments/README.md`](experiments/README.md).

The model's **Info** tab explains every rule, slider and metric.

## Folder layout

```
model/            NetLogo model (.nlogox) — Leader only
experiments/      BehaviorSpace notes and settings
data/             Experiment CSV results (everyone commits their runs)
analysis/         Chart / statistics script
figures/          Final charts for the report (PNG)
report/sections/  Each member's report section drafts (.md)
slides/           Presentation slides
docs/             Project plan and task sheets
```

## How to contribute (for report writers)

No software needed:

1. Write your section in the shared Google Doc.
2. When it's finished, open this repo on github.com → `report/sections/` → **Add file → Upload files**.
3. Upload your section (.docx or .md) and write a short message, e.g. `Add introduction` → **Commit changes**.

Do this once per finished section; your commits count towards the marks. Don't edit `model/traffic.nlogox`; tell the Leader about bugs in the group chat.

## Credits

Built with NetLogo [Wilensky, 1999]. Car-following rules are based on the Nagel–Schreckenberg model [Nagel & Schreckenberg, 1992]. The NetLogo Models Library "Traffic Grid" model was used as conceptual inspiration only; all code in this repository is our own.
