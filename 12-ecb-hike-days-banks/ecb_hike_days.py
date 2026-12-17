"""Euro area bank shares on ECB hike announcement days (Event Window Nº12)."""
import csv, datetime as dt, json, os, statistics, urllib.request
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
END = "2026-12-16"                      # pinned: last close before the 17 Dec 2026 decision
HIKES = ["2022-07-21", "2022-09-08", "2022-10-27", "2022-12-15", "2023-02-02", "2023-03-16",
         "2023-05-04", "2023-06-15", "2023-07-27", "2023-09-14", "2026-06-11", "2026-09-10"]
TICKERS = ["EXX1.DE", "^STOXX50E", "EXW1.DE", "BNP.PA", "GLE.PA", "ACA.PA"]

def fetch(t):
    p1 = int(dt.datetime(2021, 6, 1, tzinfo=dt.timezone.utc).timestamp())
    p2 = int(dt.datetime(2026, 12, 17, tzinfo=dt.timezone.utc).timestamp())
    u = (f"https://query1.finance.yahoo.com/v8/finance/chart/{t.replace('^', '%5E')}"
         f"?period1={p1}&period2={p2}&interval=1d&events=div%2Csplit")
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30))["chart"]["result"][0]
    close = r["indicators"]["quote"][0]["close"]
    adj = r["indicators"].get("adjclose", [{"adjclose": close}])[0]["adjclose"]
    off = r["meta"]["gmtoffset"]
    out = {}
    for ts, c, a in zip(r["timestamp"], close, adj):
        d = dt.datetime.fromtimestamp(ts + off, dt.timezone.utc).date().isoformat()
        if c is not None and d <= END:
            out[d] = (c, a)
    return out

cache = os.path.join(HERE, "data", "prices.csv")
if not os.path.exists(cache):
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    with open(cache, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["ticker", "date", "close", "adjclose"])
        for t in TICKERS:
            for d, (c, a) in sorted(fetch(t).items()):
                w.writerow([t, d, repr(c), repr(a)])
P = {}
with open(cache) as f:
    for r in csv.DictReader(f):
        P.setdefault(r["ticker"], {})[r["date"]] = (float(r["close"]), float(r["adjclose"]))

# common trading calendar, so every series is measured over the same sessions
days = sorted(set.intersection(*[set(P[t]) for t in TICKERS]))
col = lambda t, i: np.array([P[t][d][i] for d in days])
# simple daily return r_t = P_t / P_{t-1} - 1  (aligned with days[1:])
ret = lambda x: x[1:] / x[:-1] - 1
price = {t: ret(col(t, 0)) for t in TICKERS}
total = {t: ret(col(t, 1)) for t in TICKERS}
rdays = days[1:]
french_p = sum(price[t] for t in ["BNP.PA", "GLE.PA", "ACA.PA"]) / 3   # equal weight

def market_model(y, x, i):
    """OLS y = a + b x on sessions [-200, -20] before event index i; returns abnormal returns and sigma."""
    ye, xe = y[i-200:i-19], x[i-200:i-19]
    b, a = np.polyfit(xe, ye, 1)
    resid = ye - (a + b * xe)
    return (lambda j: y[j] - (a + b * x[j])), resid.std(ddof=2), b

rows = []
for h in HIKES:
    i = rdays.index(h)                   # raises if an event day is not a trading day
    ar, sd, beta = market_model(price["EXX1.DE"], price["^STOXX50E"], i)
    rows.append({
        "date": h,
        "banks_pct": 100 * price["EXX1.DE"][i],
        "stoxx50_pct": 100 * price["^STOXX50E"][i],
        "gap_pp": 100 * (price["EXX1.DE"][i] - price["^STOXX50E"][i]),
        "gap_total_return_pp": 100 * (total["EXX1.DE"][i] - total["EXW1.DE"][i]),
        "market_model_ar_pp": 100 * ar(i), "beta": beta, "t": ar(i) / sd,
        "gap_0_1_pp": 100 * ((1 + price["EXX1.DE"][i]) * (1 + price["EXX1.DE"][i+1])
                             - (1 + price["^STOXX50E"][i]) * (1 + price["^STOXX50E"][i+1])),
        "french_vs_stoxx50_pp": 100 * (french_p[i] - price["^STOXX50E"][i]),
        "french_vs_banks_pp": 100 * (french_p[i] - price["EXX1.DE"][i]),
    })
os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
with open(os.path.join(HERE, "results", "hike_days.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader()
    for r in rows:
        w.writerow({k: (v if k == "date" else f"{v:.4f}") for k, v in r.items()})

# base rate: the same gap on every session from the first hike to END
start = rdays.index(HIKES[0])
allgap = 100 * (price["EXX1.DE"] - price["^STOXX50E"])[start:]
summary = {"sessions_since_first_hike": int(len(allgap)),
           "all_sessions_share_lagged": float((allgap < 0).mean()),
           "all_sessions_median_gap_pp": float(np.median(allgap)),
           "all_sessions_median_abs_gap_pp": float(np.median(np.abs(allgap))),
           "hike_days_median_abs_gap_pp": float(np.median([abs(r["gap_pp"]) for r in rows]))}
for k in ["gap_pp", "gap_total_return_pp", "market_model_ar_pp", "gap_0_1_pp",
          "french_vs_stoxx50_pp", "french_vs_banks_pp"]:
    v = [r[k] for r in rows]
    summary[k] = {"lagged": int(sum(x < 0 for x in v)), "led": int(sum(x > 0 for x in v)),
                  "median": round(statistics.median(v), 4), "mean": round(statistics.mean(v), 4)}
summary["n_significant_abs_t_gt_1_96"] = int(sum(abs(r["t"]) > 1.96 for r in rows))
with open(os.path.join(HERE, "results", "summary.json"), "w") as f:
    json.dump(summary, f, indent=1)

if __name__ == "__main__":
    for r in rows:
        print(" ".join(v if k == "date" else f"{k.split('_pp')[0]}={v:+.2f}" for k, v in r.items()))
    print(json.dumps(summary))
