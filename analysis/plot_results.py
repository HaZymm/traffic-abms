"""Make the report charts and a results summary from the BehaviorSpace CSV files.

Run from the traffic-abms folder:
    python analysis/plot_results.py

Reads   data/E1..E5 *.csv   (BehaviorSpace table output)
Writes  figures/fig3..fig9 *.png   and   analysis/results_summary.md
"""
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
FIGS = ROOT / "figures"
FIGS.mkdir(exist_ok=True)

# One look per policy: colour + line style + marker, so the charts still
# read in black-and-white print and for colour-blind readers.
POLICIES = ["fixed", "adaptive", "coordinated"]
LABEL = {"fixed": "Fixed", "adaptive": "Adaptive", "coordinated": "Coordinated"}
COLOR = {"fixed": "#257de0", "adaptive": "#f47230", "coordinated": "#00b894"}
STYLE = {"fixed": "-", "adaptive": "--", "coordinated": ":"}
MARKER = {"fixed": "o", "adaptive": "s", "coordinated": "^"}

# Average speed is in cells per tick; 1 cell per tick is the fastest any car can go,
# so speed x 100 = percentage of that maximum.
SPEED_LABEL = "Average speed (% of maximum speed)"

TEXT = "#191919"
MUTED = "#666666"
GRID = "#e6e6e6"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.edgecolor": "#bdbdbd",
    "axes.labelcolor": TEXT,
    "axes.titlesize": 11,
    "axes.titleweight": "bold",
    "axes.titlelocation": "left",
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
})


# ---------------------------------------------------------------- reading
def read_table(name):
    """Return a list of dicts, one per row, from a BehaviorSpace table CSV."""
    path = DATA / f"{name}.csv"
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    start = next(i for i, r in enumerate(rows) if r and r[0] == "[run number]")
    header = rows[start]
    return [dict(zip(header, r)) for r in rows[start + 1:] if r]


def num(x):
    return float(x)


def is_true(x):
    return str(x).strip().lower() == "true"


# ---------------------------------------------------------------- statistics
def mean_ci(values):
    """Mean and 95% confidence half-width: 1.96 * SD / sqrt(n)."""
    v = np.asarray(values, dtype=float)
    n = len(v)
    if n == 0:
        return np.nan, np.nan, 0
    if n == 1:
        return v[0], 0.0, 1
    return v.mean(), 1.96 * v.std(ddof=1) / np.sqrt(n), n


def wilson(k, n, z=1.96):
    """Share k/n with a 95% Wilson interval (works well near 0% and 100%)."""
    if n == 0:
        return np.nan, np.nan, np.nan
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, max(0.0, c - h), min(1.0, c + h)


def group(rows, xkey, ykey, filt=None):
    """{policy: (xs, means, halfwidths, ns)} grouped by x value."""
    out = {}
    for pol in POLICIES:
        buckets = defaultdict(list)
        for r in rows:
            if r["traffic-light-method"] != pol:
                continue
            if filt and not filt(r):
                continue
            buckets[num(r[xkey])].append(num(r[ykey]))
        xs = sorted(buckets)
        stats = [mean_ci(buckets[x]) for x in xs]
        out[pol] = (np.array(xs), np.array([s[0] for s in stats]),
                    np.array([s[1] for s in stats]), np.array([s[2] for s in stats]))
    return out


# ---------------------------------------------------------------- drawing
def line_with_band(ax, xs, m, h, pol, label_end=True, markevery=None):
    ax.fill_between(xs, m - h, m + h, color=COLOR[pol], alpha=0.18, linewidth=0)
    ax.plot(xs, m, STYLE[pol], color=COLOR[pol], linewidth=2, marker=MARKER[pol],
            markersize=5, markevery=markevery, label=LABEL[pol])


def direct_labels(ax, ends, dx=0.0):
    """Name each line at its right end; nudge labels apart so they never overlap."""
    ends = sorted(ends, key=lambda e: e[1])
    lo, hi = ax.get_ylim()
    gap = (hi - lo) * 0.06
    placed = []
    for pol, y, x in ends:
        if placed and y - placed[-1] < gap:
            y = placed[-1] + gap
        placed.append(y)
        ax.annotate(LABEL[pol], xy=(x, y), xytext=(6 + dx, 0), textcoords="offset points",
                    va="center", fontsize=9, color=TEXT)


def finish(ax, xlabel, ylabel, title):
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_title(title, color=TEXT, pad=10)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.savefig(FIGS / name)
    plt.close(fig)
    print("saved", name)


# ---------------------------------------------------------------- figures
def fig3_throughput(e1):
    g = group(e1, "number-of-cars", "mean-throughput-post")
    fig, ax = plt.subplots(figsize=(7, 4))
    ends = []
    for pol in POLICIES:
        xs, m, h, _ = g[pol]
        line_with_band(ax, xs, m, h, pol, markevery=4)
        ends.append((pol, m[-1], xs[-1]))
    finish(ax, "Number of cars", "Throughput (junction crossings per junction per tick)",
           "Throughput rises, peaks, then falls as the city fills")
    ax.set_ylim(bottom=0)
    secax = ax.secondary_xaxis("top", functions=(lambda c: c / 261, lambda d: d * 261))
    secax.set_xlabel("Density (cars per road cell)", color=MUTED)
    secax.tick_params(colors=MUTED)
    ax.legend(loc="upper right")
    save(fig, "fig3_throughput_vs_density.png")
    return g


def fig4_gridlock(e1):
    fig, ax = plt.subplots(figsize=(7, 4))
    table = {}
    for pol in POLICIES:
        buckets = defaultdict(list)
        for r in e1:
            if r["traffic-light-method"] == pol:
                buckets[num(r["number-of-cars"])].append(is_true(r["gridlocked?"]))
        xs = sorted(buckets)
        stats = [wilson(sum(buckets[x]), len(buckets[x])) for x in xs]
        p = np.array([s[0] for s in stats]) * 100
        lo = np.array([s[1] for s in stats]) * 100
        hi = np.array([s[2] for s in stats]) * 100
        inside = (p > 0) & (p < 100)
        ax.fill_between(xs, np.where(inside, lo, np.nan), np.where(inside, hi, np.nan),
                        color=COLOR[pol], alpha=0.18, linewidth=0)
        ax.plot(xs, p, STYLE[pol], color=COLOR[pol], linewidth=2, marker=MARKER[pol],
                markersize=5, markevery=4, label=LABEL[pol])
        table[pol] = dict(zip(xs, p))
    finish(ax, "Number of cars", "Runs that reached gridlock (%)",
           "Gridlock appears suddenly past the tipping point")
    ax.set_ylim(-2, 102)
    ax.legend(loc="upper left")
    save(fig, "fig4_gridlock_vs_cars.png")
    return table


def fig5_braking(e2):
    g = group(e2, "random-braking", "mean-speed-post")
    fig, ax = plt.subplots(figsize=(7, 4))
    ends = []
    for pol in POLICIES:
        xs, m, h, _ = g[pol]
        line_with_band(ax, xs, m * 100, h * 100, pol)
        ends.append((pol, m[-1] * 100, xs[-1]))
    finish(ax, "Random braking probability", SPEED_LABEL,
           "More random braking lowers average speed (80 cars)")
    ax.legend(loc="upper right")
    save(fig, "fig5_speed_vs_random_braking.png")
    return g


def fig6_driver_mix(e3):
    gs = group(e3, "percent-aggressive", "mean-speed-post")
    gd = group(e3, "percent-aggressive", "delay-per-crossing",
               filt=lambda r: not is_true(r["gridlocked?"]))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8))
    for pol in POLICIES:
        xs, m, h, _ = gs[pol]
        line_with_band(a1, xs, m * 100, h * 100, pol)
        xs, m, h, _ = gd[pol]
        line_with_band(a2, xs, m, h, pol)
    finish(a1, "Aggressive drivers (%)", SPEED_LABEL, "Average speed")
    finish(a2, "Aggressive drivers (%)", "Delay (ticks per crossing)", "Delay (runs without gridlock)")
    a1.legend(loc="best")
    fig.suptitle("Effect of driver mix (80 cars, no cautious drivers)", x=0.02, ha="left",
                 fontweight="bold", color=TEXT)
    fig.tight_layout()
    save(fig, "fig6_driver_mix.png")
    return gs, gd


def fig7_timeseries(e4):
    fig, ax = plt.subplots(figsize=(7, 4))
    out = {}
    for pol in POLICIES:
        buckets = defaultdict(list)
        for r in e4:
            if r["traffic-light-method"] == pol:
                if int(num(r["[step]"])) % 10 == 0:
                    buckets[num(r["[step]"])].append(num(r["avg-speed"]) * 100)
        xs = np.array(sorted(buckets))
        stats = [mean_ci(buckets[x]) for x in xs]
        m = np.array([s[0] for s in stats])
        h = np.array([s[1] for s in stats])
        line_with_band(ax, xs, m, h, pol, markevery=10)
        out[pol] = (xs, m, h)
    ax.axvspan(0, 200, color="#f3f3f3", zorder=0)
    ax.text(100, 0.97, "warm-up", transform=ax.get_xaxis_transform(), ha="center",
            va="top", fontsize=9, color=MUTED)
    finish(ax, "Tick", SPEED_LABEL,
           "Average speed over time near the tipping point (110 cars)")
    ax.set_ylim(bottom=0)
    ax.legend(loc="upper right")
    save(fig, "fig7_speed_over_time.png")
    return out


def fig8_delay_bars(e1, counts=(20, 40, 60, 80, 100)):
    fig, ax = plt.subplots(figsize=(7, 4))
    width = 0.26
    res = {}
    x = np.arange(len(counts))
    for i, pol in enumerate(POLICIES):
        ms, hs, ns = [], [], []
        for c in counts:
            vals = [num(r["delay-per-crossing"]) for r in e1
                    if r["traffic-light-method"] == pol and num(r["number-of-cars"]) == c
                    and not is_true(r["gridlocked?"])]
            m, h, n = mean_ci(vals)
            ms.append(m); hs.append(h); ns.append(n)
        res[pol] = (ms, hs, ns)
        ax.bar(x + (i - 1) * (width + 0.02), ms, width, color=COLOR[pol], label=LABEL[pol],
               hatch={"fixed": "", "adaptive": "///", "coordinated": "..."}[pol],
               edgecolor="white", linewidth=0)
        ax.errorbar(x + (i - 1) * (width + 0.02), ms, yerr=hs, fmt="none", ecolor=TEXT,
                    elinewidth=1, capsize=3)
    ax.set_xticks(x, [str(c) for c in counts])
    finish(ax, "Number of cars", "Delay (ticks per crossing)",
           "Sensor-based policies cut delay in light traffic, not in heavy traffic")
    ax.legend(loc="upper left")
    save(fig, "fig8_delay_by_policy.png")
    return res


def fig9_max_green(e5, e1):
    """E5: does a shorter maximum green time help the sensor-based policies in heavy traffic?
    Three panels: delay at 80 and 100 cars, and gridlock at 120 cars, against smart-max-green.
    The fixed policy from E1 at the same number of cars is drawn as a grey reference line."""
    pols = ["adaptive", "coordinated"]
    greens = sorted({num(r["smart-max-green"]) for r in e5})
    shift = {"adaptive": -0.8, "coordinated": 0.8}   # small side shift so error bars don't overlap
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.6))
    res = {}
    panels = [(80, "delay"), (100, "delay"), (120, "gridlock")]
    for ax, (cars, kind) in zip(axes, panels):
        for pol in pols:
            ms, los, his = [], [], []
            for g in greens:
                rs = [r for r in e5 if r["traffic-light-method"] == pol
                      and num(r["number-of-cars"]) == cars and num(r["smart-max-green"]) == g]
                if kind == "delay":
                    m, h, n = mean_ci([num(r["delay-per-crossing"]) for r in rs
                                       if not is_true(r["gridlocked?"])])
                    ms.append(m); los.append(h); his.append(h)
                else:
                    p, lo, hi = wilson(sum(is_true(r["gridlocked?"]) for r in rs), len(rs))
                    ms.append(p * 100); los.append((p - lo) * 100); his.append((hi - p) * 100)
            xs = np.array(greens) + shift[pol]
            ax.errorbar(xs, ms, yerr=[los, his], fmt=STYLE[pol], color=COLOR[pol], marker=MARKER[pol],
                        markersize=6, linewidth=2, elinewidth=1, capsize=3, label=LABEL[pol])
            res[(cars, kind, pol)] = ms
        # fixed policy reference from E1 (it has no maximum green time)
        rs = [r for r in e1 if r["traffic-light-method"] == "fixed" and num(r["number-of-cars"]) == cars]
        if kind == "delay":
            ref = mean_ci([num(r["delay-per-crossing"]) for r in rs if not is_true(r["gridlocked?"])])[0]
            ylabel, title = "Delay (ticks per crossing)", f"Delay at {cars} cars"
        else:
            ref = wilson(sum(is_true(r["gridlocked?"]) for r in rs), len(rs))[0] * 100
            ylabel, title = "Runs that reached gridlock (%)", f"Gridlock at {cars} cars"
        ax.axhline(ref, color=MUTED, linewidth=1.2, linestyle=(0, (4, 3)), zorder=0,
                   label="Fixed policy (E1, no maximum green time)")
        finish(ax, "Maximum green time (ticks)", ylabel, title)
        ax.set_xticks(greens, [f"{g:.0f}" for g in greens])
        ax.set_xlim(greens[0] - 6, greens[-1] + 6)
        lo, hi = ax.get_ylim()
        ax.set_ylim(0 if kind == "gridlock" else lo, hi * 1.08)
        res[(cars, kind, "fixed")] = ref
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.02))
    fig.suptitle("Shorter maximum green times for the sensor-based policies (E5)", x=0.02,
                 ha="left", fontweight="bold", color=TEXT)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    save(fig, "fig9_max_green_time.png")
    return res


# ---------------------------------------------------------------- summary
def fmt(m, h, d=2):
    return f"{m:.{d}f} ± {h:.{d}f}"


def write_summary(e1, g3, grid, g5, g6, ts, bars, e5):
    L = ["# Results summary (50 runs per condition, mean ± 95% CI)", ""]

    L += ["## E1: peak flow and tipping point", "",
          "| Policy | Peak flow (crossings/junction/tick) | At cars | First car count with ≥50% runs gridlocked | First car count with 100% gridlocked |",
          "| --- | --- | --- | --- | --- |"]
    for pol in POLICIES:
        xs, m, h, _ = g3[pol]
        i = int(np.nanargmax(m))
        g = grid[pol]
        half = next((int(c) for c in sorted(g) if g[c] >= 50), None)
        full = next((int(c) for c in sorted(g) if g[c] >= 100), None)
        L.append(f"| {LABEL[pol]} | {fmt(m[i], h[i], 3)} | {int(xs[i])} | {half} | {full} |")

    counts = [20, 40, 60, 80, 100, 110, 120, 130, 140, 150, 160]
    L += ["", "## E1: % of runs gridlocked", "",
          "| Cars | " + " | ".join(LABEL[p] for p in POLICIES) + " |",
          "| --- | --- | --- | --- |"]
    for c in counts:
        L.append(f"| {c} | " + " | ".join(f"{grid[p].get(float(c), float('nan')):.0f}%" for p in POLICIES) + " |")

    L += ["", "## E1: delay per crossing, non-gridlocked runs (ticks)", "",
          "| Cars | " + " | ".join(LABEL[p] for p in POLICIES) + " | Adaptive vs fixed | Coordinated vs fixed |",
          "| --- | --- | --- | --- | --- | --- |"]
    for j, c in enumerate((20, 40, 60, 80, 100)):
        cells, base = [], bars["fixed"][0][j]
        for p in POLICIES:
            m, h, n = bars[p][0][j], bars[p][1][j], bars[p][2][j]
            cells.append(f"{fmt(m, h)} (n={n})")
        ra = (bars["adaptive"][0][j] / base - 1) * 100
        rc = (bars["coordinated"][0][j] / base - 1) * 100
        L.append(f"| {c} | " + " | ".join(cells) + f" | {ra:+.0f}% | {rc:+.0f}% |")

    L += ["", "## E1: mean speed and throughput at selected car counts", "",
          "| Cars | Policy | Speed (% of max) | Throughput | Stopped (%) |", "| --- | --- | --- | --- | --- |"]
    gs = group(e1, "number-of-cars", "mean-speed-post")
    gst = group(e1, "number-of-cars", "mean-stopped-post")
    for c in (20, 60, 100, 120, 140):
        for p in POLICIES:
            xs = list(g3[p][0])
            if float(c) not in xs:
                continue
            k = xs.index(float(c))
            L.append(f"| {c} | {LABEL[p]} | {fmt(gs[p][1][k]*100, gs[p][2][k]*100, 1)} | "
                     f"{fmt(g3[p][1][k], g3[p][2][k], 3)} | {fmt(gst[p][1][k], gst[p][2][k], 1)} |")

    L += ["", "## E2: mean speed (% of max) by random braking, 80 cars", "",
          "| Random braking | " + " | ".join(LABEL[p] for p in POLICIES) + " |", "| --- | --- | --- | --- |"]
    for k, x in enumerate(g5["fixed"][0]):
        L.append(f"| {x:.1f} | " + " | ".join(fmt(g5[p][1][k]*100, g5[p][2][k]*100, 1) for p in POLICIES) + " |")

    gs3, gd3 = g6
    L += ["", "## E3: driver mix, 80 cars", "",
          "| Aggressive (%) | Policy | Speed (% of max) | Delay, non-gridlocked (ticks) |", "| --- | --- | --- | --- |"]
    for k, x in enumerate(gs3["fixed"][0]):
        for p in POLICIES:
            L.append(f"| {x:.0f} | {LABEL[p]} | {fmt(gs3[p][1][k]*100, gs3[p][2][k]*100, 1)} | "
                     f"{fmt(gd3[p][1][k], gd3[p][2][k])} |")

    L += ["", "## E4: average speed (% of max), 110 cars", "",
          "| Policy | Tick 200 | Tick 500 | Tick 1000 |", "| --- | --- | --- | --- |"]
    for p in POLICIES:
        xs, m, h = ts[p]
        cells = []
        for t in (200, 500, 1000):
            k = int(np.where(xs == t)[0][0]) if t in xs else -1
            cells.append(fmt(m[k], h[k], 1))
        L.append(f"| {LABEL[p]} | " + " | ".join(cells) + " |")

    L += ["", "## E5: maximum green time, sensor-based policies", "",
          "Delay uses runs without gridlock only. The fixed policy has no maximum green time; "
          "compare with E1 above.", "",
          "| Cars | Policy | Max green (ticks) | Gridlocked | Delay (ticks) | Speed (% of max) |",
          "| --- | --- | --- | --- | --- | --- |"]
    keys = sorted({(int(num(r["number-of-cars"])), r["traffic-light-method"], int(num(r["smart-max-green"])))
                   for r in e5}, key=lambda k: (k[0], POLICIES.index(k[1]), k[2]))
    for cars, pol, g in keys:
        rs = [r for r in e5 if int(num(r["number-of-cars"])) == cars and r["traffic-light-method"] == pol
              and int(num(r["smart-max-green"])) == g]
        k = sum(is_true(r["gridlocked?"]) for r in rs)
        m, h, n = mean_ci([num(r["delay-per-crossing"]) for r in rs if not is_true(r["gridlocked?"])])
        sm, sh, _ = mean_ci([num(r["mean-speed-post"]) * 100 for r in rs])
        L.append(f"| {cars} | {LABEL[pol]} | {g} | {k / len(rs) * 100:.0f}% | {fmt(m, h, 1)} (n={n}) | {fmt(sm, sh, 1)} |")

    (ROOT / "analysis" / "results_summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("saved analysis/results_summary.md")


def main():
    e1 = read_table("E1_density_x_policy")
    e2 = read_table("E2_slowdown_x_policy")
    e3 = read_table("E3_driver_mix_x_policy")
    e4 = read_table("E4_timeseries_by_policy")
    e5 = read_table("E5_maxgreen_x_policy")
    print("rows:", len(e1), len(e2), len(e3), len(e4), len(e5))
    g3 = fig3_throughput(e1)
    grid = fig4_gridlock(e1)
    g5 = fig5_braking(e2)
    g6 = fig6_driver_mix(e3)
    ts = fig7_timeseries(e4)
    bars = fig8_delay_bars(e1)
    fig9_max_green(e5, e1)
    write_summary(e1, g3, grid, g5, g6, ts, bars, e5)


if __name__ == "__main__":
    main()
