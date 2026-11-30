# Event Window Nº06: equal weight vs the falling S&P 500 (November 2026)

**Question.** How unusual was the November 2026 gap between the equal-weighted and the cap-weighted S&P 500?

**Sample.** Every month since June 2003 (start of RSP data, first full month) in which SPY's total return was -2% or worse: 54 months out of 282. Valuation date pinned at 30 Nov 2026.

**Data.** Yahoo Finance chart API: adjusted closes of RSP and SPY; ^SPXEW and ^GSPC price indices (from 2007) as robustness check. The script downloads them on the first run and caches them in `data/prices.csv` (not committed). A later revision of Yahoo's adjusted closes could move the last decimal.

**Method.** Month-end to month-end simple returns. Gap = equal weight minus cap weighted, in percentage points.

**Results.** November 2026: RSP -0.28%, SPY -3.02%, gap +2.74 pp, the largest of the 54 months. Median gap -0.45 pp; equal weight ahead in 20 of 54. Price indices: -0.39% vs -3.10%, gap +2.71 pp, also first (51 months).

**Sensitivity** (`results/sensitivity.csv`). Rank 1 at the -3% cut (40 months). Rank 2 at -1% (77 months; June 2026 is larger). Rank 4 among all 93 down months (October 2026 is largest). Over all 282 months the gap ranks 8th. November does not reach a -4% cut.

**Caveats.** "Record" holds only for the stated cut-off. ETF returns include fees. October 2026 ETF gap (5.85 pp) is close to the S&P DJI total-return index gap (5.87 pp); the S&P DJI November dashboard was not yet available. The gap alone does not identify which stocks drove it.

Run: `python3 equal_weight.py` (needs pandas).
