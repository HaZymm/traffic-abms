# Experiments (BehaviorSpace)

All experiments are saved inside `model/traffic.nlogox`. Every condition is repeated **50 times**; each run is **1,000 ticks**. Summary metrics ignore the first **200 ticks** (warm-up).

## Who runs what

| Experiment | Runs | Who | Output file |
|---|---|---|---|
| `E1_density_x_policy` | 30 densities × 3 policies × 50 = **4,500** | Leader | `data/E1_density_x_policy.csv` |
| `E2_slowdown_x_policy` | 6 `random-braking` × 3 policies × 50 = **900** | M2 | `data/E2_slowdown_x_policy.csv` |
| `E3_driver_mix_x_policy` | 5 `percent-aggressive` × 3 policies × 50 = **750** | M3 | `data/E3_driver_mix_x_policy.csv` |
| `E4_timeseries_by_policy` | 3 policies × 50 = **150** (metrics every 10 ticks) | M4 | `data/E4_timeseries_by_policy.csv` |
| `TEST_quick` | 12 (smoke test, 400 ticks) | anyone | not committed |

Rough run times on the Leader's laptop (6 threads): 180 runs ≈ 35 s, so E1 takes ≈ 15 min and the others take a few minutes each.

## Fixed settings (unless the experiment varies them)

`city-size` 5 · `road-length` 9 · `number-of-cars` 200 (E2, E3: 150 · E4: 175) · `random-braking` 0.1 · `percent-aggressive` 20 · `percent-cautious` 20 (E3: 0) · `fixed-green-time` 30 · `smart-min-green` 10 · `smart-max-green` 60 · `same-run-again?` off

## How to run (NetLogo app)

1. `git pull` (or **Fetch origin → Pull** in GitHub Desktop) so you have the latest model.
2. Open `model/traffic.nlogox` in **NetLogo 7.0.4**.
3. **Tools → BehaviorSpace** → select your experiment → **Run**.
4. Output: tick **Table output** only, untick Spreadsheet. Save as the file name in the table above, inside `data/`.
5. Simultaneous runs: leave the default (number of CPU cores).
6. Untick **Update view** and **Update plots and monitors** in the progress window. It runs much faster.
7. Commit the CSV with a message like `Add E2 results (900 runs)` and push.

**Do not change the experiment settings.** If something looks wrong, tell the Leader.

## How to run (command line, optional)

```powershell
& "C:\Program Files\NetLogo 7.0.4\NetLogo_Console.exe" --headless --model model\traffic.nlogox --experiment E2_slowdown_x_policy --table data\E2_slowdown_x_policy.csv
```

## Metrics

| Column | Meaning |
|---|---|
| `density` | cars per road cell (0 = empty, 1 = every cell full) |
| `mean-speed-post` | mean car speed after warm-up (patches/tick; max 1) |
| `mean-throughput-post` | intersection crossings per intersection per tick after warm-up (network flow) |
| `mean-stopped-post` | mean % of cars stopped after warm-up |
| `delay-per-crossing` | ticks spent stopped per intersection crossed (lower = better) |
| `gridlocked?` | true if ≥ 95% of cars were stopped for 50 ticks in a row at any point |
| `gridlock-tick` | tick when gridlock was first detected (−1 = never) |
| `total-switches` | total light phase changes (how "busy" the controllers are) |

E4 columns (every 10 ticks): `avg-speed`, `pct-stopped`, `throughput`, `mean-queue`, `max-queue`, `avg-wait`.

### Analysis notes

- Report **mean ± 95% CI** per condition: mean ± 1.96 × SD / √50.
- In gridlocked runs almost no car crosses an intersection, so `delay-per-crossing` becomes huge (it divides by ~0 crossings). For the delay chart, use only non-gridlocked runs or plot the **median**. Use the **% of runs gridlocked** chart for the high-density region.
- Fundamental diagram: x = `density`, y = `mean-throughput-post`, one line per policy.

## First results (5-run pilot sweep, for orientation only)

- Throughput peaks at about 100 cars (density ≈ 0.24), then collapses. This is the **phase transition**.
- In normal traffic (50–100 cars), adaptive and coordinated lights cut waiting per junction by about **40–45%** vs the fixed timer (e.g., 50 cars: 6.7–7.3 vs 12.5 ticks).
- Near the tipping point the gap shrinks: at 150 cars all three are about equal.
- Gridlock starts around 175–200 cars. At 175 cars, 1/5 coordinated runs froze vs 3/5 adaptive and 3/5 fixed. Past ~200 cars every method freezes.
- So smart lights help a lot in normal traffic but cannot prevent gridlock once the roads have no free space. That is an important point for the governance discussion.
- Removing cars after gridlock does **not** always clear it (hysteresis).
