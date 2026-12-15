"""Event Window 10: clusters of large S&P 500 daily falls since 1928.
Data: Yahoo Finance ^GSPC daily closes (price index), pinned at the 14 Dec 2026 close.
Fall = daily simple return of the close <= -THR. Cluster = 3+ falls such that every
three consecutive falls have first and last at most WIN sessions apart (sessions elapsed between the first and the last fall);
overlapping windows are merged. Run: python3 -I fall_clusters.py"""
import json, csv, os, statistics, datetime as dt, urllib.request
END = dt.date(2026, 12, 14)
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, 'data', 'gspc_close.csv')
def load():
    if not os.path.exists(P):
        url = "https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?period1=-1325635200&period2=1797379200&interval=1d"
        d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})))
        r = d['chart']['result'][0]; rows = []
        for t, c in zip(r['timestamp'], r['indicators']['quote'][0]['close']):
            day = dt.datetime.fromtimestamp(t, dt.timezone.utc).date()
            if c is not None and day <= END: rows.append((day.isoformat(), round(c, 2)))
        with open(P, 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['date', 'close']); w.writerows(rows)
    with open(P) as f:
        return [(a, float(b)) for a, b in list(csv.reader(f))[1:]]
D = load(); dates = [a for a, _ in D]; cl = [b for _, b in D]
ret = [None] + [cl[i] / cl[i-1] - 1 for i in range(1, len(cl))]
def clusters(thr, win):
    idx = [i for i in range(1, len(cl)) if ret[i] <= -thr]
    groups = []; cur = None
    for k in range(len(idx) - 2):
        if idx[k+2] - idx[k] <= win:
            a, b = k, k + 2
            if cur and a <= cur[1]: cur[1] = b
            else:
                cur = [a, b]; groups.append(cur)
    out = []
    for a, b in groups:
        s, e = idx[a], idx[b]
        out.append(dict(first=dates[s], last=dates[e], falls=b - a + 1, span=e - s,
                        worst=round(min(ret[idx[j]] for j in range(a, b + 1)) * 100, 2)))
    return idx, out
idx, cs = clusters(0.029, 24)
with open(os.path.join(HERE, 'results', 'falls.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['date', 'close', 'return_pct'])
    for i in idx: w.writerow([dates[i], cl[i], round(ret[i]*100, 2)])
with open(os.path.join(HERE, 'results', 'clusters.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(cs[0])); w.writeheader(); w.writerows(cs)
sens = []
for thr in (0.025, 0.029, 0.03):
    for win in (20, 24, 30):
        i2, c2 = clusters(thr, win)
        last = c2[-1]['first'] if c2 else ''
        cur = [c for c in c2 if c['last'] == '2026-12-10']
        sens.append(dict(threshold_pct=thr*100, window=win, falls=len(i2), clusters=len(c2),
                         clusters_since_1950=len([c for c in c2 if c['first'] >= '1950']),
                         median_span=statistics.median(c['span'] for c in c2),
                         current_included=bool(cur), current_span=cur[0]['span'] if cur else ''))
with open(os.path.join(HERE, 'results', 'sensitivity.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(sens[0])); w.writeheader(); w.writerows(sens)
hi = max(range(len(cl)), key=lambda i: cl[i])
cur = [c for c in cs if c['last'] == '2026-12-10'][0]
post50 = [c for c in cs if c['first'] >= '1950']
summ = dict(end=dates[-1], close=cl[-1], record_close_date=dates[hi], record_close=cl[hi],
            below_record_pct=round((cl[-1]/cl[hi]-1)*100, 2),
            close_10dec=cl[dates.index('2026-12-10')], below_record_10dec_pct=round((cl[dates.index('2026-12-10')]/cl[hi]-1)*100, 2),
            falls_total=len(idx), falls_since_1950=len([i for i in idx if dates[i] >= '1950']),
            clusters=len(cs), clusters_since_1950=len(post50), current=cur,
            median_span_all=statistics.median(c['span'] for c in cs),
            median_span_since_1950=statistics.median(c['span'] for c in post50) if post50 else None,
            rank_current_by_span_all=1 + sum(c['span'] < cur['span'] for c in cs),
            rank_current_by_span_1950=1 + sum(c['span'] < cur['span'] for c in post50))
json.dump(summ, open(os.path.join(HERE, 'results', 'summary.json'), 'w'), indent=1)
print(json.dumps(summ, indent=1)); print(open(os.path.join(HERE,'results','clusters.csv')).read())
print(open(os.path.join(HERE,'results','falls.csv')).read().splitlines()[-8:])
print(open(os.path.join(HERE,'results','sensitivity.csv')).read())
