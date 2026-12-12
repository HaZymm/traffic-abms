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

[1] R. A. Shaharuddin and M. Y. Misro, "Controlling traffic congestion in urbanised city: A framework using agent-based modelling and simulation approach," ISPRS Int. J. Geo-Inf., vol. 12, no. 6, Art. no. 226, 2023, doi: 10.3390/ijgi12060226. [Online]. Available: https://www.mdpi.com/2220-9964/12/6/226

[2] L. Ambühl, M. Menendez, and M. C. González, "Understanding congestion propagation by combining percolation theory with the macroscopic fundamental diagram," Commun. Phys., vol. 6, Art. no. 26, 2023, doi: 10.1038/s42005-023-01144-w. [Online]. Available: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11041767/

[3] S. Achter, M. Borit, C. Cottineau, M. Meyer, J. G. Polhill, and V. Radchuk, "How to conduct more systematic reviews of agent-based models and foster theory development," Environ. Model. Softw., vol. 173, Art. no. 105867, 2024, doi: 10.1016/j.envsoft.2023.105867. [Online]. Available: https://repository.tudelft.nl/record/uuid:512ca0f2-7b8a-45fa-9b8b-266508e77126

[4] V. Grimm, U. Berger, M. Meyer, and I. Lorscheid, "Theory for and from agent-based modelling: Insights from a virtual special issue and a vision," Environ. Model. Softw., vol. 178, Art. no. 106088, 2024, doi: 10.1016/j.envsoft.2024.106088. [Online]. Available: https://tore.tuhh.de/bitstreams/eaa8052e-669d-46a6-93c3-7b0af047a554/download

[5] A. Saval, D. P. Minh, K. Chapuis, P. Tranouez, C. Caron, É. Daudé, and P. Taillandier, "Dealing with mixed and non-normative traffic. An agent-based simulation with the GAMA platform," PLoS ONE, vol. 18, no. 3, Art. no. e0281658, 2023, doi: 10.1371/journal.pone.0281658. [Online]. Available: https://pmc.ncbi.nlm.nih.gov/articles/PMC9987808

[6] J. B. Soriano, A. R. L. Valdez, A. J. C. Tomacruz, J. O. Chavez, and P. S. Amoranto, "Improving throughput using traffic signalization based on critical queuing and addition of superstreets," J. East. Asia Soc. Transp. Stud., vol. 15, pp. 2606–2615, 2024, doi: 10.11175/easts.15.2606. [Online]. Available: https://www.jstage.jst.go.jp/article/easts/15/0/15_2606/_article

[7] K. Yuan and V. L. Knoop, "Hysteresis and the unobserved congestion branch in the macroscopic fundamental diagram: Theoretical considerations and modeling," J. Adv. Transp., vol. 2023, Art. no. 8797109, 2023, doi: 10.1155/2023/8797109. [Online]. Available: https://repository.tudelft.nl/file/File_0451f541-5e80-4fbf-8bdb-2f5aa20f3123

[8] A. Shams, A. M. T. Emtenan, and C. M. Day, "A taxonomy of adaptive traffic signal control," arXiv:2308.01952, 2023, doi: 10.48550/arXiv.2308.01952. [Online]. Available: https://arxiv.org/abs/2308.01952

[9] M. Korecki, "Deep reinforcement meta-learning and self-organization in complex systems: Applications to traffic signal control," Entropy, vol. 25, no. 7, Art. no. 982, 2023, doi: 10.3390/e25070982. [Online]. Available: https://pmc.ncbi.nlm.nih.gov/articles/PMC10378142

[10] M. W. Levin, "Max-pressure traffic signal timing: A summary of methodological and experimental results," J. Transp. Eng., Part A: Syst., vol. 149, no. 4, Art. no. 03123001, 2023, doi: 10.1061/JTEPBS.TEENG-7578. [Online]. Available: https://par.nsf.gov/servlets/purl/10419441

[11] T. Xu, S. Barman, and M. W. Levin, "Smoothing-MP: A novel max-pressure signal control considering signal coordination to smooth traffic in urban networks," Transp. Res. Part C, vol. 166, Art. no. 104760, 2024. [Online]. Available: https://par.nsf.gov/servlets/purl/10537751

[12] D. Liu and L. Li, "A traffic light control method based on multi-agent deep reinforcement learning algorithm," Sci. Rep., vol. 13, Art. no. 9396, 2023, doi: 10.1038/s41598-023-36606-2. [Online]. Available: https://pmc.ncbi.nlm.nih.gov/articles/PMC10256792

[13] M. Kolat, B. Kővári, T. Bécsi, and S. Aradi, "Multi-agent reinforcement learning for traffic signal control: A cooperative approach," Sustainability, vol. 15, no. 4, Art. no. 3479, 2023, doi: 10.3390/su15043479. [Online]. Available: https://www.mdpi.com/2071-1050/15/4/3479

Other sources used in the model:

- U. Wilensky, NetLogo, Center for Connected Learning and Computer-Based Modeling, Northwestern University, Evanston, IL, 1999. [Online]. Available: http://ccl.northwestern.edu/netlogo/
- K. Nagel and M. Schreckenberg, "A cellular automaton model for freeway traffic," J. Phys. I France, vol. 2, no. 12, pp. 2221–2229, 1992, doi: 10.1051/jp1:1992277. Our random braking rule comes from this model.

The NetLogo Models Library Traffic Grid model was used as conceptual inspiration only; all code in this repository is our own.
