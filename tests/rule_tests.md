
# Rule tests (manual, NetLogo 7.0.4)

The tests were run in the NetLogo app with `same-run-again?` switched on.

| Test | How | Expected | Observed | Result |
|---|---|---|---|---|
| A car stops at red | Follow one car at 60 cars | The car stops at a red traffic light. | The car stopped and the decision box displayed "stopped at a red light". | Pass |
| Yellow rule | Observe cars when a traffic light turns yellow. | Only cars close to the junction and moving fast continue. | Cars close to the junction and moving fast continued, while other cars stopped. | Pass |
| Driver types differ | Set `colour-cars-by` to driver type. | Aggressive cars drive faster and maintain shorter gaps than cautious cars. | Pink aggressive cars generally moved faster and maintained shorter gaps than blue cautious cars on clear roads. | Pass |
| Breakdown | Press Cause a breakdown. | A queue forms behind the broken-down car, which recovers after 150 ticks. | A queue formed behind the violet car. The car recovered after 150 ticks and the queue cleared. | Pass |
| Rush hour | Press + Rush hour cars five times, increasing from 60 to 160 cars. | Traffic congestion increases until gridlock occurs. | Traffic became increasingly congested and the status changed to GRIDLOCK. | Pass |
| Maximum green time | Compare the adaptive policy with `smart-max-green` set to 20 and 60. | Traffic lights switch more frequently with a shorter maximum green time. | Traffic lights switched more frequently with a maximum green time of 20 ticks than with 60 ticks. | Pass |
