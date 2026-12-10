# Experiments

The experiments are saved inside the model (Tools > BehaviorSpace). Each setting is run 50 times for 1,000 ticks. We ignore the first 200 ticks because the cars are still spreading out.

| Experiment | What changes | Runs |
|---|---|---|
| E1_density_x_policy | 5 to 200 cars (steps of 5), each light method | 6,000 |
| E2_slowdown_x_policy | random-braking 0 to 0.5, each light method, 80 cars | 900 |
| E3_driver_mix_x_policy | 0 to 80% aggressive drivers, each light method, 80 cars | 750 |
| E4_timeseries_by_policy | each light method at 110 cars, recorded every 10 ticks | 150 |
| TEST_quick | small test to check the model runs | 12 |

Everything else stays the same: 3 x 3 city, roads 15 cells long, 80 cars (110 in E4), random-braking 0.1, 20% aggressive, 20% cautious (0% in E3), fixed green time 30, smart min green 10, smart max green 60.

## How we ran them

From the `traffic-abms` folder:

```powershell
& "C:\Program Files\NetLogo 7.0.4\NetLogo_Console.exe" --headless --model model\traffic.nlogox --experiment E1_density_x_policy --table data\E1_density_x_policy.csv
```

Change the experiment name and file name for the others. E1 takes about 8 minutes, the rest 1 to 2 minutes each.

In the NetLogo app it also works: BehaviorSpace > pick the experiment > Run, tick Table output only, and untick the view and plot updates so it runs faster.

## What the columns mean

| Column | Meaning |
|---|---|
| density | cars per road cell (1 = every cell full) |
| mean-speed-post | average car speed after tick 200 (max 1) |
| mean-throughput-post | cars crossing a junction per junction per tick after tick 200 |
| mean-stopped-post | average % of cars stopped after tick 200 |
| delay-per-crossing | ticks spent waiting for each junction crossed (lower is better) |
| gridlocked? | true if 95% or more of the cars were stopped for 50 ticks in a row |
| gridlock-tick | when gridlock first happened (-1 = never) |
| total-switches | how many times the lights changed |

E4 also has avg-speed, pct-stopped, throughput, mean-queue, max-queue and avg-wait every 10 ticks.

For the charts we use the mean with a 95% confidence interval (mean ± 1.96 × SD / √50). When a run is gridlocked almost no car crosses a junction, so delay-per-crossing gets huge. For delay we only use runs that did not gridlock, and show the gridlocked ones in a separate "% of runs gridlocked" chart.

## Results (50 runs per condition)

Full tables are in [analysis/results_summary.md](../analysis/results_summary.md) and the charts are in `figures/`. To redo them: `python analysis/plot_results.py`.

- Flow peaks at 60 to 65 cars. More than half the runs gridlock from 125 to 130 cars, and all 50 runs freeze by 150 to 165 cars.
- Smart lights halve the waiting at junctions in light traffic (20 cars: 11.6 ticks fixed vs about 5.7 adaptive or coordinated).
- The gain is gone at 80 cars, and at 100 cars smart lights cause about 15% more delay than fixed.
- Smart lights do not delay gridlock. Near the tipping point they freeze as often as fixed or more (140 cars: fixed 78%, adaptive 82%, coordinated 92%).
- Random braking matters most: at 80 cars, going from 0 to 0.5 cuts speed from about 26% to 2% of top speed, whatever the light method.
- More aggressive drivers make traffic faster (the model has no crashes, so that is the only effect it can show).

Note: the E4 file has a row for every tick (about 30 MB). The chart only uses every 10th tick.
