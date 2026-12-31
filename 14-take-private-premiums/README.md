# Event Window Nº14: take-private premiums against two reference closes

**Question.** The headline premium of a take-private offer is measured against an undisturbed close, often months before the announcement. What is the premium against the last close before the announcement?

**Sample.** Qiagen (EQT XI, €46.50, announced 21 Oct 2026) and Ströer (I Squared Capital and InfraVia, €44.75, announced 9 Dec 2026). Two deals opened and checked from primary releases; this is a selection, not a sample. Recordati (CVC and GBL) is left out: its Milan price history was not available from the sources used, and the offer was raised to €53 and closed in November.

**Data.** Yahoo Finance daily closes (XETRA: QIA.DE, SAX.DE; DAX: ^GDAXI), pinned at the 30 Dec 2026 close. Undisturbed closes agree with the bidders' releases (Qiagen €33.15 on 8 Jul 2026, 40.3%; Ströer €32.14 on 8 Apr 2026, 39%). Offer prices and dates from the releases linked in `site.json`.

**Method.** Premium = offer price / reference close - 1. Last close before the announcement: 21 Oct 2026 for Qiagen (announced after the XETRA close) and 8 Dec 2026 for Ströer (announced at 13:44 CET on 9 Dec, during the session). Run-up = pre-offer close / undisturbed close - 1, also net of the DAX.

**Results** (`results/premiums.csv`). Qiagen 40.27% against 8 Jul, 8.59% against 21 Oct. Ströer 39.23% against 8 Apr, 9.04% against 8 Dec. Run-ups 29.17% and 27.69% (DAX +3.00% and +6.97%).

**Caveats.** Two deals. Reports of interest and leaks before the announcement are in the pre-offer close. Closes are price closes. No statement on whether an offer is fair, or on acceptance.

Re-run: `python3 take_private_premiums.py`.
