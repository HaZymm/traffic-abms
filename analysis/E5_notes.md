# E5 results — Effect of maximum green time on traffic

Source: `data/E5_maxgreen_x_policy.csv` (NetLogo 7.0.4, BehaviorSpace). The export contains 900 distinct runs, all recorded at tick 1,000, with 50 runs per combination. Gridlock percentages and mean speed use all 50 runs. Mean delay uses only runs without gridlock. Its 95% confidence interval is the mean ± 1.96 × sample standard deviation / √n, where n is the number of runs without gridlock.

| Cars | Light policy | Maximum green (ticks) | Runs | Runs reaching gridlock | Runs without gridlock | Delay ± 95% CI (ticks per crossing) | Mean speed (cells per tick) |
|---:|---|---:|---:|---:|---:|---:|---:|
| 80 | adaptive | 20 | 50 | 0/50 (0%) | 50 | 34.9 ± 1.2 | 0.2172 |
| 80 | adaptive | 30 | 50 | 0/50 (0%) | 50 | 34.3 ± 1.3 | 0.2216 |
| 80 | adaptive | 60 | 50 | 0/50 (0%) | 50 | 40.7 ± 1.7 | 0.2024 |
| 80 | coordinated | 20 | 50 | 0/50 (0%) | 50 | 34.5 ± 1.3 | 0.2188 |
| 80 | coordinated | 30 | 50 | 0/50 (0%) | 50 | 34.8 ± 1.5 | 0.2202 |
| 80 | coordinated | 60 | 50 | 0/50 (0%) | 50 | 40.0 ± 2.1 | 0.2061 |
| 100 | adaptive | 20 | 50 | 0/50 (0%) | 50 | 67.6 ± 4.0 | 0.1435 |
| 100 | adaptive | 30 | 50 | 0/50 (0%) | 50 | 80.9 ± 20.3 | 0.1377 |
| 100 | adaptive | 60 | 50 | 1/50 (2%) | 49 | 98.5 ± 9.8 | 0.1141 |
| 100 | coordinated | 20 | 50 | 0/50 (0%) | 50 | 70.4 ± 6.8 | 0.1419 |
| 100 | coordinated | 30 | 50 | 0/50 (0%) | 50 | 81.7 ± 10.7 | 0.1322 |
| 100 | coordinated | 60 | 50 | 1/50 (2%) | 49 | 86.7 ± 4.1 | 0.1200 |
| 120 | adaptive | 20 | 50 | 11/50 (22%) | 39 | 180.7 ± 26.8 | 0.0613 |
| 120 | adaptive | 30 | 50 | 13/50 (26%) | 37 | 237.8 ± 53.4 | 0.0521 |
| 120 | adaptive | 60 | 50 | 16/50 (32%) | 34 | 244.0 ± 30.2 | 0.0454 |
| 120 | coordinated | 20 | 50 | 14/50 (28%) | 36 | 175.6 ± 22.2 | 0.0579 |
| 120 | coordinated | 30 | 50 | 9/50 (18%) | 41 | 205.9 ± 34.6 | 0.0584 |
| 120 | coordinated | 60 | 50 | 14/50 (28%) | 36 | 228.4 ± 26.8 | 0.0483 |

## Findings at 100 and 120 cars

At 100 cars, both shorter green times reduced observed mean delay under both policies. With a 20-tick limit, delay fell from 98.5 to 67.6 ticks per crossing for adaptive lights and from 86.7 to 70.4 for coordinated lights. The E1 fixed-policy baseline was 76.8 ± 3.9. For each E5 policy, one run reached gridlock at 60 ticks and none at 20 or 30.

At 120 cars, 20 ticks gave the lowest mean delay under both policies. Adaptive gridlock fell from 32% at 60 ticks to 26% at 30 and 22% at 20. Coordinated gridlock was 28% at both 60 and 20 ticks, and lowest at 30 ticks (18%). The E1 fixed-policy gridlock rate was 24%. For coordinated lights, the lowest observed delay and the lowest observed gridlock rate occurred at different settings.
