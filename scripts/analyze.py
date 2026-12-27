#!/usr/bin/env python3
"""Reproduce the analytical estimate and calculate metrics from reported markers."""
import argparse
import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def marker_metrics(times_ps, stages=3):
    if (stages < 1 or len(times_ps) < 2 or
            not all(math.isfinite(t) for t in times_ps) or
            any(b <= a for a, b in zip(times_ps, times_ps[1:]))):
        raise ValueError("Provide at least two finite, strictly increasing peak times and a positive stage count.")
    period = (times_ps[-1] - times_ps[0]) / (len(times_ps) - 1)
    return {"period_ps": period, "frequency_ghz": 1000 / period,
            "average_delay_ps": period / (2 * stages)}


def analytical(a):
    """First-order model; input values are assumed, not extracted."""
    n = a["stages"]
    v = a["supply_v"]
    length = a["channel_length_um"]
    cox_si = 8.8541878128e-12 * a["bulk_oxide_relative_permittivity"] / (a["oxide_thickness_nm"] * 1e-9)
    cox = cox_si * 1000  # F/m² -> fF/µm²
    currents = {}
    densities = {}
    for name in ("nmos", "pmos"):
        d = a[name]
        vsat = d["vsat_cm_s"] * 1e-2
        mobility = d["mobility_cm2_vs"] * 1e-4
        ec = 2 * vsat / mobility  # V/m
        ov = v - d["threshold_v"]
        if ov <= 0:
            raise ValueError("This on-current model requires positive overdrive.")
        # A/m has the same numerical value as µA/µm
        density = cox_si * vsat * ov**2 / (ov + ec * length * 1e-6)
        densities[name] = density
        currents[name] = density * d["width_um"]  # µA
    # Round Cox to 15 fF/µm², as in the documented hand calculation.
    gate_cap = round(cox, 1) * sum(a[name]["width_um"] for name in ("nmos", "pmos")) * length
    normal = gate_cap + sum(a[k] for k in (
        "overlap_allowance_ff", "junction_allowance_ff", "interconnect_allowance_ff"))
    caps = [normal] * (n - 1) + [normal + a["external_load_ff"]]
    delays = [
        (0.5175 * c * v / currents["nmos"] * 1000,
         0.5175 * c * v / currents["pmos"] * 1000)
        for c in caps
    ]  # fF/µA -> ns, then convert to ps
    period = sum(hl + lh for hl, lh in delays)
    freq = 1000 / period
    dynamic_mw = sum(caps) * v**2 * freq * 1e-3
    return {"cox_ff_um2": cox, "current_density_ua_um": densities,
            "drive_current_ua": currents, "load_capacitance_ff": caps,
            "stage_delay_ps": delays, "period_ps": period,
            "frequency_ghz": freq, "average_delay_ps": period / (2 * n),
            "dynamic_power_mw": dynamic_mw,
            "illustrative_total_power_mw": dynamic_mw * (1 + a["extra_power_fraction"])}


def average_supply_current(samples, start, stop, direction="into_source"):
    """Trapezoidal time average in A, with linear interpolation at boundaries."""
    if direction not in ("into_source", "delivered"):
        raise ValueError("Unknown current direction.")
    if (len(samples) < 2 or not math.isfinite(start) or not math.isfinite(stop)
            or not all(math.isfinite(t) and math.isfinite(i) for t, i in samples)
            or any(b[0] <= a[0] for a, b in zip(samples, samples[1:]))):
        raise ValueError("CSV must have at least two finite samples with increasing time.")
    if not samples[0][0] <= start < stop <= samples[-1][0]:
        raise ValueError("Integration interval must be covered by the data.")
    area = 0.0
    for (t0, i0), (t1, i1) in zip(samples, samples[1:]):
        left, right = max(t0, start), min(t1, stop)
        if right <= left:
            continue
        slope = (i1 - i0) / (t1 - t0)
        il, ir = i0 + slope * (left - t0), i0 + slope * (right - t0)
        area += (il + ir) / 2 * (right - left)
    sign = -1 if direction == "into_source" else 1
    return sign * area / (stop - start)


def read_csv(path, columns):
    with open(path, newline="", encoding="utf-8-sig") as file:
        return [tuple(float(row[c]) for c in columns) for row in csv.DictReader(file)]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--markers", type=Path, default=ROOT / "results/peak_markers.csv")
    p.add_argument("--assumptions", type=Path, default=ROOT / "results/assumptions.json")
    p.add_argument("--current-csv", type=Path)
    p.add_argument("--start-ns", type=float, default=1)
    p.add_argument("--stop-ns", type=float, default=5)
    p.add_argument("--current-direction", choices=["into_source", "delivered"], default="into_source")
    opts = p.parse_args()
    a = json.loads(opts.assumptions.read_text())
    theory = analytical(a)
    measured = marker_metrics([t for (t,) in read_csv(opts.markers, ["time_ps"])], a["stages"])
    deviation = abs(theory["frequency_ghz"] - measured["frequency_ghz"]) / theory["frequency_ghz"] * 100
    print("ANALYTICAL ESTIMATE (assumed process inputs)")
    print(f"Cox: {theory['cox_ff_um2']:.3f} fF/um^2")
    for name, current in theory["drive_current_ua"].items():
        print(f"{name.upper()} drive: {current:.2f} uA")
    print(f"Period: {theory['period_ps']:.3f} ps")
    print(f"Frequency: {theory['frequency_ghz']:.3f} GHz")
    print(f"Mean delay: {theory['average_delay_ps']:.3f} ps")
    print(f"Dynamic power: {theory['dynamic_power_mw']:.4f} mW")
    print(f"Illustrative total power: {theory['illustrative_total_power_mw']:.4f} mW")
    print("\nSCHEMATIC MARKER ANALYSIS (user-reported peak times)")
    print(f"Period: {measured['period_ps']:.4f} ps")
    print(f"Frequency: {measured['frequency_ghz']:.4f} GHz")
    print(f"Mean delay: {measured['average_delay_ps']:.4f} ps")
    print(f"Frequency deviation vs theory: {deviation:.2f}%")
    if opts.current_csv:
        samples = read_csv(opts.current_csv, ["time_s", "current_a"])
        current = average_supply_current(samples, opts.start_ns * 1e-9,
                                         opts.stop_ns * 1e-9, opts.current_direction)
        print(f"Average delivered current (export): {current * 1e6:.4f} uA")
        print(f"Average delivered power (constant VDD): {current * a['supply_v'] * 1e3:.4f} mW")
    else:
        print("Actual supply power: NOT MEASURED (no current export supplied)")
        sample = a["illustrative_supply_current_ua"]
        print(f"Example only: {sample:g} uA -> {sample * a['supply_v'] / 1000:.4f} mW")


if __name__ == "__main__":
    main()
