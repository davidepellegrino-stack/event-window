"""Bitcoin drawdown episodes (>50% from a running peak), daily UTC closes, Yahoo Finance BTC-USD.
Run from this folder: python3 drawdown.py   (downloads data/btc_usd_daily_raw.csv if missing; valuation date pinned below)."""
import csv,json,os,statistics as st,datetime as dt,urllib.request
END="2026-12-09"
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('data',exist_ok=True);os.makedirs('results',exist_ok=True)
if not os.path.exists('data/btc_usd_daily_raw.csv'):
    p1=int(dt.datetime(2014,9,1,tzinfo=dt.timezone.utc).timestamp());p2=int(dt.datetime(2026,12,11,tzinfo=dt.timezone.utc).timestamp())
    u=f"https://query1.finance.yahoo.com/v8/finance/chart/BTC-USD?period1={p1}&period2={p2}&interval=1d"
    j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))['chart']['result'][0]
    q=j['indicators']['quote'][0]
    with open('data/btc_usd_daily_raw.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['date','close','low'])
        for a,c,l in zip(j['timestamp'],q['close'],q['low']):
            if c: w.writerow([dt.datetime.fromtimestamp(a,dt.timezone.utc).date().isoformat(),c,l])
rows=[r for r in csv.DictReader(open('data/btc_usd_daily_raw.csv')) if r['date']<=END]
D=[r['date'] for r in rows];C=[float(r['close']) for r in rows];L=[float(r['low']) for r in rows]
# running-peak drawdown episodes: >50% from running ATH, on daily closes
peak=C[0];pi=0;eps=[];cur=None
for i,c in enumerate(C):
    if c>=peak:
        if cur: eps.append(cur);cur=None
        peak=c;pi=i
    else:
        dd=c/peak-1
        if cur is None: cur=dict(pi=pi,peak=peak,ti=i,trough=c,mdd=dd)
        if dd<cur['mdd']: cur.update(ti=i,trough=c,mdd=dd)
if cur: eps.append(cur)
out=[e for e in eps if e['mdd']<-0.5]
res=[]
for e in out:
    # end of episode = next new ATH index or last
    res.append(e)
w=csv.writer(open('results/episodes.csv','w'));w.writerow(['peak_date','peak_close','trough_date','trough_close','max_drawdown_pct','days_peak_to_trough','last_status'])
for e in res:
    w.writerow([D[e['pi']],round(e['peak'],2),D[e['ti']],round(e['trough'],2),round(e['mdd']*100,1),e['ti']-e['pi'],'ongoing' if e is cur else 'recovered'])
    print(D[e['pi']],round(e['peak']),D[e['ti']],round(e['trough']),round(e['mdd']*100,1),e['ti']-e['pi'])
# paths
w=csv.writer(open('results/drawdown_paths.csv','w'));w.writerow(['episode_peak','day','date','drawdown_pct'])
for e in res:
    j=e['pi']
    k=j
    while k+1<len(C) and C[k+1]<e['peak']: k+=1
    end=min(k+1,len(C)-1)
    for i in range(j,end+1):
        w.writerow([D[j],i-j,D[i],round((C[i]/e['peak']-1)*100,2)])
last=res[-1]
print('last',D[-1],C[-1],round((C[-1]/last['peak']-1)*100,1),'day',len(C)-1-last['pi'])
print('intraday low in episode',min(L[last['pi']:]),D[last['pi']+L[last['pi']:].index(min(L[last['pi']:]))],round((min(L[last['pi']:])/last['peak']-1)*100,1))
json.dump(dict(end=END,last_close=C[-1],last_drawdown_pct=round((C[-1]/last['peak']-1)*100,1),day=len(C)-1-last['pi'],intraday_low_drawdown_pct=round((min(L[last['pi']:])/last['peak']-1)*100,1),n_episodes=len(res),median_mdd_pct=round(st.median([e['mdd'] for e in res])*100,1),median_days_peak_to_trough=st.median([e['ti']-e['pi'] for e in res])),open('results/summary.json','w'),indent=1)
print('median mdd',st.median([e['mdd'] for e in res]),'median days',st.median([e['ti']-e['pi'] for e in res]))
