# Event Window Nº11: the market split AI in two (2026 year to date)

**Question.** How did AI hardware stocks and AI software stocks do in 2026, as two groups?

**Data.** Yahoo Finance chart API, daily closes (split-adjusted, no dividends), 31 Dec 2025 to the 14 Dec 2026 close, downloaded at run time.

**Selection** (ours, stated, not an index).
- Hardware (chips, memory, servers, networking, power): Nvidia, Broadcom, AMD, TSMC, Micron, Dell, Arista, Vertiv, Supermicro, Intel.
- Software: Microsoft, Oracle, Salesforce, ServiceNow, Adobe, Palantir, Snowflake, Datadog, Intuit, Workday.
- Checks: VanEck Semiconductor ETF (SMH), iShares Expanded Tech-Software ETF (IGV), Nasdaq-100, S&P 500.

**Method.** Price change of each stock from the 31 Dec 2025 close to the 14 Dec 2026 close. Baskets: equal-weighted buy-and-hold (each stock's close divided by its 31 Dec 2025 close, averaged across the ten), on common trading days.

**Results** (`results/`).
- Hardware basket +42.3%, software basket -21.7%; hardware peaked at +131.1% on 7 Oct 2026.
- Hardware: 8 of 10 up, median +23.4%, best Micron +159.2%, worst Nvidia -33.7%.
- Software: 2 of 10 up (Datadog +29.4%, Snowflake +26.8%), median -30.9%, worst Intuit -58.3%.
- SMH +15.2%, IGV -9.2%, Nasdaq-100 +2.8%, S&P 500 +2.0%.

**Validation.** Oracle -49.4% and Micron +159.2% are in line with figures published for 10 Dec (Oracle -49.3%, Micron +158%); Nvidia -33.7% is consistent with the reported -32% at 10 Dec.

**Caveats.** The selection is ours and 20 names is a small set; another selection would change the numbers. Price returns, no dividends. The baskets describe the past and say nothing about future returns.

Run: `python3 -I ai_split.py` (standard library only).
