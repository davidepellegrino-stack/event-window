# Event Window Nº10: three S&P 500 falls of 2.9% or more in 24 sessions

**Question.** The S&P 500 closed down 2.9% or more on 5 Nov (-4.36%), 20 Nov (-3.70%) and 10 Dec 2026 (-2.91%). How often have three such falls come within 24 sessions, and how does this cluster compare with the earlier ones?

**Data.** Yahoo Finance chart API, `^GSPC` daily closes (price index, no dividends), 30 Dec 1927 to the 14 Dec 2026 close (24,856 sessions). The script downloads the series on first run and caches it in `data/gspc_close.csv`; the end date is pinned at 14 Dec 2026. The cached file is not uploaded here (redistribution of vendor data); a clean download reproduces `results/` exactly.

**Method.**
- Fall: close-to-close simple return <= -2.9% (the threshold is set to match 10 Dec 2026, -2.914%).
- Cluster: a run of three or more falls in which every three consecutive falls have the first and the last at most 24 sessions apart (sessions elapsed between the two dates). Overlapping windows are merged, so one cluster can hold many falls. Span = sessions elapsed from the first to the last fall of the cluster.
- Benchmark: the median span of all clusters since 1950 (12, this one included) and of all 30.

**Results** (`results/`).
- 408 falls of 2.9% or more since 1928 (160 since 1950); 30 clusters, 18 before 1950 and 12 since.
- The 11 clusters before this one since 1950 all begin in October 1987 or later (none between 1950 and September 1987).
- This cluster: 3 falls, 24 sessions (5 Nov to 10 Dec 2026), the 5th shortest of the 12 since 1950 (median 33.5); 13th shortest of 30 (median 30).
- 14 Dec 2026 close 6,984.58; 10 Dec close 7,046.57, 9.9% below the 6 Oct 2026 record close of 7,818.93.

**Validation.** Closes on 6 Oct, 5 Nov, 19 and 20 Nov, 9, 10 and 11 Dec match FRED `SP500` to the cent; the 14 Dec close is not yet on FRED. 5 Nov (-4.4%, 7,353.73) and 20 Nov (-3.7%, 6,910.39) match the AP reports; 19 Oct 1987 (-20.47%) and 3, 4 and 10 Apr 2025 (-4.84%, -5.97%, -3.46%) match the known figures.

**Sensitivity** (`results/sensitivity.csv`). Threshold 2.5 / 2.9 / 3.0% and window 20 / 24 / 30 sessions. This cluster is included at a 24 and a 30-session window and at 2.5% and 2.9%; it is excluded at a 20-session window (its span is exactly 24) and at a 3.0% threshold (10 Dec was -2.91%). The result is therefore a boundary case by construction. Since 1950 the cluster count is 12 at 2.9%/24 sessions, 11 at 2.9%/30, 21 at 2.5%/24.

**Caveats.** Closes are price-index closes. Clusters before 1950 reflect a different market structure (1929-39 holds most of them). The count describes the past and says nothing about future returns. The causes of the falls are not modelled.

Run: `python3 -I fall_clusters.py` (standard library only).
