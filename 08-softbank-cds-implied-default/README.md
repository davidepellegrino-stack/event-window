# Event Window No.08: SoftBank's CDS-implied five-year default probability

**Question.** What five-year default probability does SoftBank Group's CDS spread imply, and how does it compare with historical default rates by rating?

**Inputs** (`data/inputs.csv`; there is no price file because the study uses no price series)
- Five-year CDS spread: about 585 bp as of 5 December 2026, 6:30 a.m. Tokyo time (Bloomberg data as reported by BigGo Finance; the Bloomberg page itself was not accessed). Earlier reading: 516 bp as of 26 November (Seoul Economic Daily, citing Bloomberg).
- Historical rates: S&P Global Ratings, global corporate average cumulative default rates by rating, 1981-2024, five-year horizon (Table 26 of the 2024 annual study).
- Rating: S&P BB+, outlook revised to negative in March 2026.

**Method.** Flat hazard rate from one tenor (credit triangle): h = s / (1 - R), PD(5) = 1 - exp(-5h). Robustness: the hazard rate is also solved from a CDS pricing equation with quarterly premiums, accrued premium and a flat 4% discount rate; recovery R is varied over 20%, 35% and 40%.

**Results** (`results/`)

| Recovery | Triangle | Quarterly pricing |
|---|---|---|
| 40% | 38.6% | 38.4% |
| 35% | 36.2% | 36.1% |
| 20% | 30.6% | 30.5% |

The corresponding historical five-year rates are 2.90% (BB+), 22.03% (B-) and 46.53% (CCC/C). At 40% recovery, the BB+ historical rate corresponds to a spread of about 35 bp. At 516 bp the implied probability is 34.9%.

**Caveats**
- The CDS-implied probability is risk-neutral: it includes a risk premium and is not a default forecast.
- Historical rates are real-world averages for all issuers in a rating category, not an estimate for SoftBank. The two measures are not like for like.
- A flat hazard rate from a single tenor ignores the shape of the credit curve.
- The spread is a single reported quote, not a downloaded series, and may have moved since.
- The 4% discount rate is an assumption used only in the robustness check.

**Run**
```
python3 cds_implied_pd.py
```
