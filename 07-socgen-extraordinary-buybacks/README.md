# Event Window Nº07: Société Générale's extraordinary buybacks, July 2025 to December 2026

**Question.** Société Générale announced a EUR 1.25bn extraordinary buyback on 2 December 2026. How large is the total since July 2025, and how did the shares behave on the earlier announcement days relative to euro area banks?

**Sample.** All extraordinary buybacks announced since July 2025: 31 Jul 2025 (EUR 1bn, with H1 results), 17 Nov 2025 (EUR 1bn, standalone, released 08:00 Paris), 30 Jul 2026 (EUR 1.5bn, with H1 results), 2 Dec 2026 (EUR 1.25bn, standalone, released after the Paris close). Total EUR 4.75bn. Ordinary buybacks are excluded. The 3 December reaction is not measured: the session was open at build time.

**Method.** Market model on daily log returns (MacKinlay, 1997), estimation window [-200,-20] trading days, 181 observations. Benchmark EA9: equal-weight BNP Paribas, Crédit Agricole, Santander, UniCredit, ING, Deutsche Bank, Intesa Sanpaolo, Commerzbank, BBVA. Robustness FR2: BNP Paribas and Crédit Agricole only. t = AR / residual standard deviation; CAR[0,+1] scaled by sqrt(2). Price returns on days where all ten stocks traded.

**Results** (results/events.csv). Abnormal return on day 0 against EA9: +5.95% (t 3.68), +1.95% (t 1.34), +2.44% (t 2.19). Against FR2: +6.53% (t 3.70), +0.92% (t 0.59), +3.00% (t 2.40). CAR[0,+1] exceeds |t| = 1.96 only for July 2025.

**Data.** Daily closes from Bigdata.com, 1 July 2024 to 2 December 2026. The vendor prices are not redistributed here. To run the script, put your own daily closes in data/prices.csv (columns: date, GLE, BNP, ACA, SAN, UCG, INGA, DBK, ISP, CBK, BBVA). Another vendor may give slightly different figures.

**Input check.** The 30 July 2026 close-to-close return of +5.71% is consistent with the +5.74% pre-market move from the same previous close (EUR 76.72) quoted in the H1 2026 call transcript.

**Caveats.** Three closed events. Two coincide with half-year results, so their moves cannot be attributed to the buyback. CET1: the new programme costs about 30 bp (company); 13.4% at 30 September less 30 bp gives about 13.1% pro forma (own arithmetic, ignores later earnings and distribution accrual), against a 10.26% requirement.

**Sources.**
- https://globenewswire.com/news-release/2026/12/02/3414241/0/en/societe-generale-extraordinary-share-buy-back-of-eur-1-25-billion.html
- https://www.globenewswire.com/news-release/2025/11/17/3188812/0/en/societe-generale-new-additional-share-buy-back-programme-of-eur-1-billion.html
- https://www.societegenerale.com/sites/default/files/resultats-publication/en/2025-07/q2-2025-press-release-en.pdf
- https://www.investing.com/news/transcripts/earnings-call-transcript-societe-generale-posts-record-h1-2026-profit-shares-rise-93CH-4823210?ampMode=1
- https://www.globenewswire.com/news-release/2026/10/29/3390904/0/en/societe-generale-third-quarter-2026-earnings.html
- https://in.investing.com/news/stock-market-news/earnings-call-transcript-societe-generale-tops-q3-2026-forecasts-on-record-profit-93CH-5663691
