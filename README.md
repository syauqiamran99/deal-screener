# Deal Screener

Screens five Bursa Malaysia consumer companies using Python and Yahoo Finance data.
GitHub Actions refreshes `shortlist.xlsx` weekly.

## Scoring
Equal-weighted percentile ranks: higher revenue growth and EBITDA margin,
lower debt/equity and EV/EBITDA.

## Limitations
- Yahoo Finance data can have gaps or errors.
- Five companies is a small sample.
- EV/EBITDA can mislead where much profit comes from associates (e.g. PPB).
- A high score means "look further", not "buy".
