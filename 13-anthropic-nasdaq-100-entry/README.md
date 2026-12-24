# Event Window Nº13: Index funds' deadline to buy Anthropic was its record close

**Question.** What happened to Anthropic around its Nasdaq-100 entry, and how does it compare with other well-known index entries?

**Data.** Yahoo Finance daily closes (split-adjusted), pinned at the 23 December 2026 close. All four announcements came after the close on the date shown.

**Method.** Run-up: announcement close to last close before entry. Day one: last close before entry to first close in the index. Net figures subtract QQQ (SPY for Tesla). Market value uses 13.37bn shares, implied by Yahoo's $2.073tn at $155.07.

| Company | Index | Announced | Last close before entry | Run-up % | Day one % | Day one net, pp | Two days % |
|---|---|---|---|---|---|---|---|
| Tesla | S&P 500 | 2020-11-16 | 2020-12-18 | 70.31 | -6.49 | -6.14 | -7.86 |
| Palantir | Nasdaq-100 | 2024-12-13 | 2024-12-20 | 5.89 | 0.17 | -0.64 | 2.27 |
| SpaceX | Nasdaq-100 | 2026-06-26 | 2026-07-06 | 4.69 | -6.83 | -4.97 | -7.56 |
| Anthropic | Nasdaq-100 | 2026-12-03 | 2026-12-18 | 28.11 | -4.24 | -4.25 | -11.1 |

Anthropic: 155.07 (18 Dec), 137.85 (22 Dec, -11.10%, about -$230bn), 152.91 (23 Dec, +10.92%, about +$201bn).

**Caveats.** Four hand-picked names, not a sample. No causal claim about index buying. Share-count sources differ (up to 13.68bn, which gives about -$236bn and +$206bn). Anthropic listed on 19 November 2026, so there is no market model.

**Run.** `python3 index_entry.py` downloads the prices and rewrites `results/`.
