"""Event Window Nº13: Anthropic's Nasdaq-100 entry, set against Tesla, Palantir and SpaceX.
Yahoo Finance daily closes (split-adjusted). Run: python3 index_entry.py"""
import csv, datetime, json, os, time, urllib.request
SHARES = 2.073e12 / 155.07   # implied by Yahoo's market value at the 18 Dec 2026 close
# name, ticker, index ETF, announcement close (news came after it), last close before entry, first close in the index
EV = [("Tesla", "TSLA", "SPY", "2020-11-16", "2020-12-18", "2020-12-21"),
      ("Palantir", "PLTR", "QQQ", "2024-12-13", "2024-12-20", "2024-12-23"),
      ("SpaceX", "SPCX", "QQQ", "2026-06-26", "2026-07-06", "2026-07-07"),
      ("Anthropic", "ANT", "QQQ", "2026-12-03", "2026-12-18", "2026-12-21")]
def closes(t, a, b):
    os.makedirs("data", exist_ok=True); p = f"data/{t}_{a}.json"
    if not os.path.exists(p):
        s = lambda d, k: int((datetime.datetime.fromisoformat(d + "T00:00:00+00:00") + datetime.timedelta(days=k)).timestamp())
        u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?period1={s(a,-3)}&period2={s(b,6)}&interval=1d"
        open(p, "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})).read()); time.sleep(1)
    r = json.load(open(p))["chart"]["result"][0]
    return {datetime.datetime.fromtimestamp(x, datetime.timezone.utc).date().isoformat(): c
            for x, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if c}
ret = lambda s, x, y: (s[y] / s[x] - 1) * 100
os.makedirs("results", exist_ok=True); out = []
for n, t, m, a, l, e in EV:
    s, k = closes(t, a, e), closes(m, a, e)
    second = [d for d in sorted(s) if d > e][0]
    out.append(dict(name=n, index="S&P 500" if m == "SPY" else "Nasdaq-100", announced=a, last_close=l, first_day=e,
        run_up_pct=round(ret(s,a,l),2), run_up_net_pp=round(ret(s,a,l)-ret(k,a,l),2), day1_pct=round(ret(s,l,e),2),
        day1_net_pp=round(ret(s,l,e)-ret(k,l,e),2), two_day_pct=round(ret(s,l,second),2), two_day_net_pp=round(ret(s,l,second)-ret(k,l,second),2)))
csv.DictWriter(f := open("results/index_entries.csv","w",newline=""), out[0].keys()).writeheader(); csv.DictWriter(f, out[0].keys()).writerows(out); f.close()
s = closes("ANT", "2026-12-03", "2026-12-21")
s = {d: c for d, c in s.items() if "2026-12-03" <= d <= "2026-12-23"}
with open("results/ant_closes.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["date","close"]); w.writerows([d, f"{s[d]:.2f}"] for d in sorted(s))
A, B, C = s["2026-12-18"], s["2026-12-22"], s["2026-12-23"]
summ = dict(record_close=round(A,2), low_close=round(B,2), last_close=round(C,2), two_day_pct=round((B/A-1)*100,2), rebound_pct=round((C/B-1)*100,2),
    vs_record_pct=round((C/A-1)*100,2), shares_bn=round(SHARES/1e9,2), lost_bn=round((B-A)*SHARES/1e9,1), regained_bn=round((C-B)*SHARES/1e9,1))
json.dump(summ, open("results/summary.json","w"), indent=1); print(*out, summ, sep="\n")
