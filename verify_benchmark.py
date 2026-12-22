"""Recompute the PiRepro tables using Python 3.10+ and the published CSV files."""
import csv
import math
import statistics as stats
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "assets"
MODES = ("dense", "actgra")
SEEDS = (42, 7, 101, 2026)


def read(name):
    with (ROOT / f"pi05-vlm-ce-5090-{name}.csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_pairs(rows, held):
    require(len(rows) == 960 and len(held) == 48, "Unexpected sample count")
    seen = set()
    for seed in SEEDS:
        runs = [[r for r in rows if int(r["seed"]) == seed and r["mode"] == m] for m in MODES]
        n = 312 if seed == 2026 else 56
        require(all(len(run) == n for run in runs), f"Incomplete pair for {seed}")
        sample = runs[0] if seed == 2026 else runs[0][8:]
        counts = Counter(x["task"] for x in sample)
        require(len(counts) == 12 and set(counts.values()) == {len(sample) // 12}, "Task balance")
        for k, (d, a) in enumerate(zip(*runs, strict=True), 1):
            for key in ("step", "input_sha256", "lr", "subtask_targets", "fast_targets",
                        "action_codes", "task", "episode", "frame"):
                require(d[key] == a[key], f"Unpaired {key} at {seed}/{k}")
            if k == 1:
                for key in ("subtask_ce", "fast_ce"):
                    require(d[key] == a[key], "Different initial loss")
            eid = (d["task"], d["episode"])
            require(eid not in seen, "Reused episode")
            seen.add(eid)
            for r in (a, d):
                require(int(r["step"]) == k and int(r["timed"]) == (k > 8), "Step index")
                require(int(r["refresh"]) == (r is a and (k - 1) % 8 == 0), "Refresh schedule")
                require(float(r["memory_ce"]) == 0, "Writer enabled")
                require(int(r["fast_targets"]) == int(r["action_codes"]) + 2, "FAST mask")
                for key in ("subtask_ce", "fast_ce", "grad_norm", "step_ms", "running_peak_GiB",
                            "lr", "subtask_targets", "action_codes"):
                    x = float(r[key])
                    require(math.isfinite(x) and x > 0, f"Invalid {key}")
    counts = Counter(r["task"] for r in held)
    require(len(counts) == 12 and set(counts.values()) == {4}, "Holdout balance")
    for r in held:
        eid = (r["task"], r["episode"])
        require(eid not in seen, "Holdout overlap")
        seen.add(eid)
        for objective in ("subtask", "fast"):
            for m in ("base", *MODES):
                value = float(r[f"{m}_{objective}_ce"])
                require(math.isfinite(value) and value > 0, "Invalid evaluation loss")
    require(len(seen) == 528, "Missing episodes")


def timing(label, sample):
    results = []
    print(f"\n{label}")
    for m in MODES:
        group = [x for x in sample if x["mode"] == m]
        times = [float(x["step_ms"]) for x in group]
        mean = stats.mean(times)
        p95 = stats.quantiles(times, n=100, method="inclusive")[94]
        peak = max(float(x["running_peak_GiB"]) for x in group)
        results.append((mean, peak))
        print(f"{m:7} n={len(times)}   mean {mean:.2f} ms   median {stats.median(times):.2f} ms"
              f"   p95 {p95:.2f} ms   {1000/mean:.3f} updates/s   peak {peak:.3f} GiB")
        if m == "actgra":
            for flag in ("0", "1"):
                part = [float(x["step_ms"]) for x in group if x["refresh"] == flag]
                print(f"  refresh={flag}: {len(part)} steps, {stats.mean(part):.2f} ms")
    (dt, dm), (at, am) = results
    print(f"Mean time reduction {100*(1-at/dt):.2f}%   peak reduction {100*(1-am/dm):.2f}%")


def main():
    short, extended, held = map(read, ("steps", "extended", "heldout"))
    require(len(short) == 336 and len(extended) == 624, "Wrong experiment files")
    require(all(r["seed"] == "2026" for r in extended), "Unexpected extended seed")
    check_pairs(short + extended, held)
    print("Matched inputs and schedules. 480 training and 48 held-out episodes.")
    timed = [x for x in short if x["timed"] == "1"]
    timing("Original three pairs", timed)
    for seed in SEEDS[:3]:
        timing(f"Seed {seed}", [x for x in timed if int(x["seed"]) == seed])
    timing("Independent pair, steps 9-312", [x for x in extended if x["timed"] == "1"])
    print("\nPost-warm-up time only, steps 201-312")
    for m in MODES:
        t = [float(x["step_ms"]) for x in extended if int(x["step"]) > 200 and x["mode"] == m]
        print(f"{m:7} n={len(t)}  mean {stats.mean(t):.2f} ms")
    print("\nHeld-out CE, equal weight per episode")
    for objective in ("subtask", "fast"):
        values = [[float(r[f"{m}_{objective}_ce"]) for r in held] for m in ("base", *MODES)]
        base, dense, act = map(stats.mean, values)
        print(f"{objective:7} base {base:.5f}   dense {dense:.5f}   actgra {act:.5f}"
              f"   actgra - dense {act-dense:+.5f}")


if __name__ == "__main__":
    main()
