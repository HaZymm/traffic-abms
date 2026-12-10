# Traffic ABMS

Agent-Based Simulation of Emergent Traffic Congestion and Adaptive Traffic Light Governance Using NetLogo

Group project for ISP623 Autonomous Agents (Dec 2026).

## About

We built a small city in NetLogo. Each car is a driver agent that can only see a few cells ahead. Every tick it checks the space in front, then speeds up, brakes, or sometimes brakes for no reason. There are three kinds of drivers: cautious, normal and aggressive.

Nothing in the code tells a jam to form. Jams, stop-and-go waves and gridlock come out of the drivers' own choices once the roads get busy.

The traffic lights are our way of controlling the city. You can pick one of three methods:

- fixed: changes every 30 ticks no matter what
- adaptive: works like a sensor light, stays green while cars are still coming
- coordinated: adaptive, but it also asks the next junction if the road ahead is full, and won't send cars into a full road

We then run each method many times with more and more cars to see which one keeps the city moving longest.

## Running it

You need NetLogo 7.0.4.

1. Open `model/traffic.nlogox`.
2. Pick the number of cars and a light method, then press SETUP and GO.
3. You can change things while it runs, like adding rush hour cars or causing a breakdown.
4. To watch slowly, turn down `animation-speed` and press Follow one car.

The Info tab in the model explains the rules and every slider. The experiments are described in [experiments/README.md](experiments/README.md).

## Folders

```
model/            the NetLogo model
experiments/      notes on the BehaviorSpace experiments
data/             experiment results (CSV)
analysis/         script that makes the charts
figures/          charts used in the report
report/sections/  report sections
slides/           presentation slides
```

## References

- U. Wilensky, NetLogo, Northwestern University, 1999.
- K. Nagel and M. Schreckenberg, "A cellular automaton model for freeway traffic", 1992. Our random braking rule comes from this model.
- We looked at the Traffic Grid model in the NetLogo Models Library for ideas. The code here is our own.
