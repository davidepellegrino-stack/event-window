"""Event Window Nº14: take-private offer prices against two reference closes.
Premium = offer price / reference close - 1. Data: Yahoo Finance daily closes (XETRA), pinned at the 30 Dec 2026 close.
Run: python3 take_private_premiums.py   (writes results/premiums.csv and results/summary.json)"""
import csv, json, datetime as dt, urllib.request, os
END = int(dt.datetime(2026, 12, 31, tzinfo=dt.UTC).timestamp()); START = int(dt.datetime(2026, 1, 1, tzinfo=dt.UTC).timestamp())
DEALS = [  # name, ticker, bidder, offer price EUR, undisturbed date (per bidder release), last close before announcement
    ("Qiagen", "QIA.DE", "EQT XI", 46.50, "2026-07-08", "2026-10-21"),
    ("Stroer", "SAX.DE", "I Squared / InfraVia", 44.75, "2026-04-08", "2026-12-08"),
]
def closes(t):
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?period1={START}&period2={END}&interval=1d"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})))["chart"]["result"][0]
    return {dt.datetime.fromtimestamp(a, dt.UTC).date().isoformat(): c for a, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if c}
dax = closes("^GDAXI"); rows = []
for name, t, bidder, offer, und, pre in DEALS:
    p = closes(t); u, b, last = p[und], p[pre], p[max(p)]
    rows.append(dict(deal=name, ticker=t, bidder=bidder, offer=offer, undisturbed_date=und, undisturbed_close=round(u, 2),
        pre_offer_date=pre, pre_offer_close=round(b, 2), premium_undisturbed_pct=round((offer/u-1)*100, 2),
        premium_pre_offer_pct=round((offer/b-1)*100, 2), runup_pct=round((b/u-1)*100, 2),
        dax_pct=round((dax[pre]/dax[und]-1)*100, 2), runup_net_of_dax_pct=round(((b/u)/(dax[pre]/dax[und])-1)*100, 2),
        last_date=max(p), last_close=round(last, 2), last_vs_offer_pct=round((last/offer-1)*100, 2)))
os.makedirs("results", exist_ok=True)
with open("results/premiums.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
json.dump(rows, open("results/summary.json", "w"), indent=1)
for r in rows: print(r)
