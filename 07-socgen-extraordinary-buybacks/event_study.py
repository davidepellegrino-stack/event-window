import numpy as np, pandas as pd, os
PEERS=["BNP","ACA","SAN","UCG","INGA","DBK","ISP","CBK","BBVA"]
END="2026-12-02"
EVENTS=[("2025-07-31",1.00,"with H1 results"),("2025-11-17",1.00,"standalone"),("2026-07-30",1.50,"with H1 results")]
# data/prices.csv: column "date" plus one column of daily closes (EUR, split-adjusted) per ticker, from 2024-07-01
px=pd.read_csv("data/prices.csv",index_col="date").sort_index().loc[:END,["GLE"]+PEERS].dropna()
r=np.log(px/px.shift()).dropna()   # daily log returns on common trading days
rows=[]
for day,eur,kind in EVENTS:
    i=r.index.get_loc(day)
    for bench,cols in [("EA9",PEERS),("FR2",["BNP","ACA"])]:
        m=r[cols].mean(axis=1)                         # equal-weight benchmark
        x,y=m.iloc[i-200:i-19],r.GLE.iloc[i-200:i-19]  # estimation window [-200,-20]
        beta,alpha=np.polyfit(x,y,1)                   # OLS market model
        res=y-alpha-beta*x; sd=res.std(ddof=2)         # residual volatility
        ar=r.GLE-alpha-beta*m                          # abnormal return
        a0,car=ar.iloc[i],ar.iloc[i:i+2].sum()         # AR day 0, CAR[0,+1]
        raw=np.exp(r.GLE.iloc[i])-1; br=np.exp(r[cols].iloc[i]).mean()-1
        rows.append(dict(day0=day,amount_eur_bn=eur,type=kind,benchmark=bench,n_est=len(x),beta=round(beta,3),r2=round(1-res.var()/y.var(),3),
          gle_return_pct=round(100*raw,2),benchmark_return_pct=round(100*br,2),gap_pp=round(100*(raw-br),2),
          ar0_pct=round(100*a0,2),t_ar0=round(a0/sd,2),car01_pct=round(100*car,2),t_car01=round(car/(sd*2**.5),2),
          share_est_days_abs_residual_ge_abs_ar0_pct=round(100*(res.abs()>=abs(a0)).mean(),1)))
os.makedirs("results",exist_ok=True)
pd.DataFrame(rows).to_csv("results/events.csv",index=False)
