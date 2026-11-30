import json, pandas as pd, numpy as np, datetime as dt, sys, urllib.request, os
END = "2026-11-30"   # pinned valuation date
os.makedirs("data",exist_ok=True); os.makedirs("results",exist_ok=True)
if not os.path.exists("data/prices.csv"):
    cols={}
    for name,t in [("RSP","RSP"),("SPY","SPY"),("SPXEW","^SPXEW"),("GSPC","^GSPC")]:
        u=f"https://query1.finance.yahoo.com/v8/finance/chart/{t.replace('^','%5E')}?period1=1041379200&period2=1796169600&interval=1d&events=div,split"
        j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"})))["chart"]["result"][0]
        idx=pd.to_datetime(j["timestamp"],unit="s").normalize()
        c=j["indicators"]["adjclose"][0]["adjclose"] if "adjclose" in j["indicators"] else j["indicators"]["quote"][0]["close"]
        s=pd.Series(c,index=idx).dropna(); cols[name]=s[~s.index.duplicated()]
    pd.DataFrame(cols).sort_index().loc[:END].round(6).to_csv("data/prices.csv",index_label="date")
px=pd.read_csv("data/prices.csv",index_col=0,parse_dates=True).loc[:END]
def monthly(a,b):
    d=px[[a,b]].dropna()
    # month-end closes; a month return needs the previous month-end
    m=d.groupby(d.index.to_period("M")).last()
    r=(m.pct_change()*100).dropna()
    r["gap_pp"]=r[a]-r[b]
    return r, d
def stats(r,b,thr):
    s=r[r[b]<=thr]; nov=r.loc["2026-11","gap_pp"]
    return dict(threshold=thr,months=len(s),rank_nov=int((s.gap_pp>nov).sum()+1) if "2026-11" in s.index.astype(str) else None,
                median_gap=round(s.gap_pp.median(),2),ew_ahead=int((s.gap_pp>0).sum()))
out=[]
for a,b,lab in [("RSP","SPY","ETF total return"),("SPXEW","GSPC","index price return")]:
    r,d=monthly(a,b)
    print(lab,"data from",d.index[0].date(),"first month",r.index[0],"n",len(r),"last day",d.index[-1].date())
    nov=r.loc["2026-11"]; print("Nov",nov.round(3).to_dict(),"rank all",int((r.gap_pp>nov.gap_pp).sum()+1))
    print("Oct",r.loc["2026-10"].round(3).to_dict())
    for t in [0,-1,-2,-3,-4]:
        x=stats(r,b,t) if t else stats(r,b,-1e-9); x["series"]=lab; out.append(x); print(x)
    dn=r[r[b]<=-2].sort_values("gap_pp",ascending=False)
    print(dn.head(6).round(2))
    dn.round(2).to_csv(f"results/down_months_{a}_{b}.csv",index_label="month")
pd.DataFrame(out).to_csv("results/sensitivity.csv",index=False)
print(px.loc[["2026-10-30","2026-11-30"]])
