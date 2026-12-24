# Event Window

One market event, measured. Each issue takes a news event and runs a short event study on it: what did the market actually price, beyond the normal market move?

Read them with their charts at [davide-pellegrino.github.io](https://davide-pellegrino.github.io/). Each folder's `site.json` holds the text and chart of its page.

The method is the one from my M1 thesis (market model, estimation window [-200, -20], abnormal returns and t-statistics). Every issue has its own folder with the code and the results, so anyone can re-run it.

| Nº | Date | Event | Main result |
|---|---|---|---|
| 01 | 10 Nov 2026 | [Binance hack, 29 Oct 2026](01-binance-hack) | BNB abnormal return −5.3% on the day (t = −3.75), about $5.3bn of market value |
| 02 | 17 Nov 2026 | [Nvidia CEO news, Oct–Nov 2026](02-nvidia-key-person) | NVDA abnormal return −13.7% vs chip peers on 9–10 Nov (t = −4.7), about $580bn of market value |
| 03 | 24 Nov 2026 | [Anthropic IPO: the first-trade buyers](03-anthropic-ipo) | First trade ($111.50) to day-3 close −21.4% (−18.4% net of the Nasdaq-100), 2nd worst of 12 large US IPOs since 2008 |
| 04 | 26 Nov 2026 | [The largest US IPOs of 2025–26 vs the Nasdaq](04-ipo-class-2025-26) | From the first-day close, 12 of 14 trade lower (median −37.9%) and 14 of 14 trail the Nasdaq Composite (median −42.6 pp) |
| 05 | 26 Nov 2026 | [The OAT–Bund spread and French bank shares](05-french-banks-oat-spread) | Spread at 147 bp in Oct 2026, widest since Nov 2011; historically −0.76 pp vs euro area banks per 10 bp (t = −2.5). French banks lagged in Aug (−9.1 pp) and Sep (−3.1 pp), not in Oct (+0.6 pp) |
| 06 | 1 Dec 2026 | [Equal weight vs the falling S&P 500, Nov 2026](06-equal-weight-november) | Equal weight minus cap weighted +2.74 pp (RSP vs SPY), the largest of the 54 months since June 2003 with SPY down 2% or more (median −0.45 pp) |
| 07 | 3 Dec 2026 | [Société Générale's extraordinary buybacks](07-socgen-extraordinary-buybacks) | EUR 4.75bn announced since July 2025; day-0 abnormal return vs nine euro area banks +5.95%, +1.95% (t = 1.34) and +2.44% on the three closed announcement days |
| 08 | 8 Dec 2026 | [SoftBank's CDS-implied default probability](08-softbank-cds-implied-default) | Five-year CDS of 585 bp implies a 38.6% risk-neutral default probability at 40% recovery, against 2.90% average five-year default rate for BB+ issuers (S&P, 1981–2024) |
| 09 | 10 Dec 2026 | [Bitcoin's drawdown from its October 2025 peak](09-bitcoin-drawdown) | Maximum drawdown of the daily close −65.5% (5 Dec 2026, day 425), the third deepest since 2017 after −83.4% (2018) and −76.6% (2022); −59.6% at the 9 Dec close |
| 10 | 15 Dec 2026 | [Clusters of large S&P 500 daily falls since 1928](10-sp500-fall-clusters) | Falls of 2.9% or more on 5 Nov, 20 Nov and 10 Dec 2026 form a cluster spanning 24 sessions, the 5th shortest of the 12 since 1950 (median 33.5); the 11 earlier ones all begin in Oct 1987 or later |
| 11 | 15 Dec 2026 | [AI hardware vs AI software stocks, 2026](11-ai-hardware-vs-software) | Equal-weighted baskets of ten each: hardware +42.3%, software −21.7% to the 14 Dec close; hardware peaked at +131.1% on 7 Oct; Nvidia −33.7%, the worst of the hardware group |
| 12 | 17 Dec 2026 | [Euro area banks on ECB hike days](12-ecb-hike-days-banks) | Banks lagged the Euro Stoxx 50 on 7 of the 12 rate-rise days from Jul 2022 to Sep 2026 (median −0.38 pp); only one day is significant in a market model |

## Method in one paragraph

Expected return comes from a market model, `R_asset = α + β · R_market`, estimated on the 180 trading days that end 20 days before the event. The abnormal return is the actual return minus the expected one. Cumulative abnormal returns (CAR) add these up over a window, and the t-statistic divides the CAR by the estimation-window residual volatility times the square root of the window length. For crypto assets the market benchmark is Bitcoin. New listings (Nº03, Nº04) have no estimation window, so they use market-adjusted returns (β = 1), the standard choice in IPO studies. Nº05 uses a monthly regression of relative returns on spread changes.

## Run it

```bash
pip install -r requirements.txt
python 01-binance-hack/event_study.py
cd 02-nvidia-key-person && python event_study.py
cd ../03-anthropic-ipo && python ipo_first_trade.py
cd ../04-ipo-class-2025-26 && python ipo_class.py
cd ../05-french-banks-oat-spread && python french_banks_spread.py
cd ../06-equal-weight-november && python equal_weight.py
cd ../07-socgen-extraordinary-buybacks && python event_study.py
cd ../08-softbank-cds-implied-default && python cds_implied_pd.py
cd ../09-bitcoin-drawdown && python drawdown.py
cd ../10-sp500-fall-clusters && python fall_clusters.py
cd ../11-ai-hardware-vs-software && python ai_split.py
cd ../12-ecb-hike-days-banks && python ecb_hike_days.py
cd ../13-anthropic-nasdaq-100-entry && python index_entry.py
```

Nº01 downloads its prices from the CoinGecko public API at run time. Nº02 ships its Yahoo Finance prices in `02-nvidia-key-person/data/`. Nº03 to Nº05 download their data at run time (Yahoo Finance; ECB for Nº05) and ship a copy in their `data/` folders. Nº06 downloads Yahoo Finance data at run time and caches it locally. Nº07 uses Bigdata.com daily closes, which are not redistributed: supply your own price file as described in its folder. Nº08 uses no price series: it computes the default probability from a reported CDS spread, with inputs in its `data/` folder. Nº09 downloads Yahoo Finance BTC-USD daily closes at run time, pinned at the 9 Dec 2026 close. Nº10 downloads Yahoo Finance ^GSPC daily closes at run time, pinned at the 14 Dec 2026 close, and uses the standard library only. Nº11 downloads Yahoo Finance daily closes at run time, pinned at the 14 Dec 2026 close (standard library only). Nº12 downloads Yahoo Finance daily closes at run time, pinned at the 16 Dec 2026 close (needs numpy). Nº13 downloads Yahoo Finance daily closes at run time, pinned at the 23 Dec 2026 close (standard library only).

## Author

Davide Pellegrino · M2 Financial Economics, Université Paris 1 Panthéon-Sorbonne · [LinkedIn](https://www.linkedin.com/in/pellegrino-davide/)

Related: [Sanctions and privacy coins (M1 thesis)](https://github.com/davidepellegrino-stack/sanctions-privacy-coins)
