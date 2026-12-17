# Nº12 · Euro area banks on ECB hike days

**Question.** How did euro area bank shares move against the market on the days the ECB announced a rate rise?

**Sample.** All 12 ECB meetings with a rate rise from 21 Jul 2022 to 10 Sep 2026 (10 in 2022-23, 2 in 2026). Dates checked against the ECB press releases. Data pinned at the 16 Dec 2026 close.

**Data.** Yahoo Finance daily closes: EXX1.DE (iShares EURO STOXX Banks 30-15), ^STOXX50E, EXW1.DE, BNP.PA, GLE.PA, ACA.PA.

**Method.** Main measure: EXX1 daily price return minus the Euro Stoxx 50. Checks: total return (EXX1 minus EXW1), market model estimated on sessions [-200,-20], window [0,+1], the three French banks (equal weight).

**Results.**
- Banks lagged on 7 of 12 days, median -0.38 pp.
- Total return: 7 of 12. Market model: 8 of 12. Two-day window: 6 of 12. French banks: 7 of 12 (median -0.75 pp).
- Base rate: banks lagged on 44% of the 1,107 sessions from the first hike to 16 Dec 2026.
- Only one day has |t| > 1.96: 8 Sep 2022 (+2.74 pp abnormal).

**Input check.** 15 Dec 2022: Euro Stoxx 50 -3.5% here and in published reports; EXX1 -2.7% against -2.6% reported for European banks.

**Caveats.** 12 events is a small sample and 7 of 12 is compatible with chance. Rate rises are usually priced in, so a day's move also reflects guidance and other news (16 Mar 2023 fell in the Credit Suisse week). The Euro Stoxx 50 contains banks, which narrows the gap. No forecast and no investment advice.

**Run.** python ecb_hike_days.py (needs numpy; downloads the prices on first run).
