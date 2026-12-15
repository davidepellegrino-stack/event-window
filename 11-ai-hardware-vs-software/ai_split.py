"""Event Window 11: AI hardware vs AI software stocks, 2026 year to date.
Price change (split-adjusted close, no dividends) per stock and for two equal-weighted buy-and-hold baskets, from the 31 Dec 2025 close to the 14 Dec 2026 close.
Selection: 10 AI hardware and 10 AI software names (our choice, stated in the README); ETF check: SMH and IGV.
Data: Yahoo Finance chart API, downloaded at run time. Run: python3 -I ai_split.py (standard library only)."""
import json, csv, os, statistics, datetime as dt, urllib.request, urllib.parse
BASE, END = '2025-12-31', '2026-12-14'
GROUPS = {
 'hardware': [('NVDA','Nvidia'),('AVGO','Broadcom'),('AMD','AMD'),('TSM','TSMC'),('MU','Micron'),('DELL','Dell'),('ANET','Arista'),('VRT','Vertiv'),('SMCI','Supermicro'),('INTC','Intel')],
 'software': [('MSFT','Microsoft'),('ORCL','Oracle'),('CRM','Salesforce'),('NOW','ServiceNow'),('ADBE','Adobe'),('PLTR','Palantir'),('SNOW','Snowflake'),('DDOG','Datadog'),('INTU','Intuit'),('WDAY','Workday')],
 'benchmark': [('SMH','VanEck Semiconductor ETF'),('IGV','iShares Expanded Tech-Software ETF'),('^NDX','Nasdaq-100'),('^GSPC','S&P 500')]}
HERE = os.path.dirname(os.path.abspath(__file__))
def closes(t):
    p1 = int(dt.datetime(2025, 12, 20, tzinfo=dt.timezone.utc).timestamp()); p2 = int(dt.datetime(2026, 12, 16, tzinfo=dt.timezone.utc).timestamp())
    u = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(t)}?period1={p1}&period2={p2}&interval=1d"
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30))['chart']['result'][0]
    return {dt.datetime.fromtimestamp(s, dt.timezone.utc).date().isoformat(): c for s, c in zip(r['timestamp'], r['indicators']['quote'][0]['close']) if c is not None}
rows = []; series = {}
for g, lst in GROUPS.items():
    for t, name in lst:
        c = closes(t); series[t] = c; b = c[BASE]; e = c[END]
        rows.append(dict(group=g, ticker=t, name=name, close_2025_12_31=round(b, 2), close_2026_12_14=round(e, 2), change_pct=round((e / b - 1) * 100, 1)))
os.makedirs(os.path.join(HERE, 'results'), exist_ok=True)
with open(os.path.join(HERE, 'results', 'ytd_2026.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
summ = {}
for g in ('hardware', 'software'):
    v = [r['change_pct'] for r in rows if r['group'] == g]
    summ[g] = dict(n=len(v), up=sum(x > 0 for x in v), median=round(statistics.median(v), 1), mean=round(statistics.mean(v), 1), best=max(v), worst=min(v))
# equal-weighted buy-and-hold baskets (each stock's close / its 31 Dec 2025 close, averaged), common trading days
basket = {}
for g in ('hardware', 'software'):
    ts = [t for t, _ in GROUPS[g]]
    days = sorted(set.intersection(*[set(d for d in series[t] if BASE <= d <= END) for t in ts]))
    basket[g] = {d: 100 * sum(series[t][d] / series[t][BASE] for t in ts) / len(ts) for d in days}
days = sorted(set(basket['hardware']) & set(basket['software']))
with open(os.path.join(HERE, 'results', 'baskets_2026.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['date', 'hardware', 'software'])
    for d in days: w.writerow([d, round(basket['hardware'][d], 2), round(basket['software'][d], 2)])
hw = basket['hardware']; pk = max(hw, key=hw.get)
summ['basket_hardware_pct'] = round(hw[END] - 100, 1); summ['basket_software_pct'] = round(basket['software'][END] - 100, 1)
summ['basket_hardware_peak'] = dict(date=pk, pct=round(hw[pk] - 100, 1))
summ['median_gap_pp'] = round(summ['hardware']['median'] - summ['software']['median'], 1)
summ['benchmarks'] = {r['ticker']: r['change_pct'] for r in rows if r['group'] == 'benchmark'}
json.dump(summ, open(os.path.join(HERE, 'results', 'summary.json'), 'w'), indent=1)
print(json.dumps(summ, indent=1))
for r in rows: print(r['group'], r['name'], r['change_pct'])
