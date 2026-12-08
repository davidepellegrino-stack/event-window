"""Event Window No.08: SoftBank's five-year CDS-implied (risk-neutral) default probability.
Standard library only. Inputs: data/inputs.csv. Outputs: results/*.csv (deterministic)."""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
T = 5.0
FLAT_RATE = 0.04  # assumption used only in the pricing robustness check


def triangle_pd(spread_bp, recovery, years=T):
    """Credit triangle: flat hazard h = s / (1 - R), PD(T) = 1 - exp(-h T)."""
    h = spread_bp / 1e4 / (1 - recovery)
    return 1 - math.exp(-h * years)


def par_spread(h, recovery, r=FLAT_RATE, years=T, freq=4):
    """Par spread of a CDS with quarterly premiums and accrued premium on default
    (default assumed mid-period), flat hazard h and flat discount rate r."""
    dt = 1 / freq
    premium = protection = 0.0
    for i in range(1, int(years * freq) + 1):
        t = i * dt
        s0, s1 = math.exp(-h * (t - dt)), math.exp(-h * t)
        df_end, df_mid = math.exp(-r * t), math.exp(-r * (t - dt / 2))
        premium += dt * df_end * s1 + dt / 2 * df_mid * (s0 - s1)
        protection += (1 - recovery) * df_mid * (s0 - s1)
    return protection / premium


def bootstrap_pd(spread_bp, recovery, r=FLAT_RATE):
    """Solve par_spread(h) = market spread by bisection."""
    lo, hi = 1e-8, 5.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if par_spread(mid, recovery, r) < spread_bp / 1e4:
            lo = mid
        else:
            hi = mid
    return 1 - math.exp(-mid * T)


def spread_for_pd(pd, recovery, years=T):
    """Inverse triangle: the spread (bp) that corresponds to a given default probability."""
    return -math.log(1 - pd) / years * (1 - recovery) * 1e4


def write(name, header, rows):
    with open(os.path.join(HERE, "results", name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    with open(os.path.join(HERE, "data", "inputs.csv")) as f:
        inputs = list(csv.DictReader(f))
    spreads = [float(x["value"]) for x in inputs if x["kind"] == "cds_5y"]
    hist = [(x["label"], float(x["value"])) for x in inputs if x["kind"] == "hist_5y"]
    rows = []
    for s in spreads:
        for R in (0.20, 0.35, 0.40):
            rows.append([int(s), int(R * 100), f"{100*triangle_pd(s, R):.1f}",
                         f"{100*bootstrap_pd(s, R):.1f}"])
    write("implied_pd.csv", ["spread_bp", "recovery_pct", "pd5_triangle_pct", "pd5_quarterly_pricing_pct"], rows)
    base = triangle_pd(spreads[0], 0.40)
    write("vs_history.csv", ["rating", "hist_pd5_pct", "implied_over_hist", "spread_equivalent_bp_R40"],
          [[k, f"{v:.2f}", f"{100*base/v:.1f}", f"{spread_for_pd(v/100, 0.40):.0f}"] for k, v in hist])


if __name__ == "__main__":
    main()
