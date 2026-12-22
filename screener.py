import pandas as pd
import yfinance as yf

TICKERS = ["4707.KL", "3689.KL", "7084.KL", "3026.KL", "4065.KL"]
FIELDS = ["shortName", "revenueGrowth", "ebitdaMargins",
          "debtToEquity", "enterpriseToEbitda"]

rows = []
for ticker in TICKERS:
    info = yf.Ticker(ticker).info
    rows.append({"ticker": ticker, **{f: info.get(f) for f in FIELDS}})

df = pd.DataFrame(rows)
# True = higher is better, False = lower is better
RULES = {"revenueGrowth": True, "ebitdaMargins": True,
         "debtToEquity": False, "enterpriseToEbitda": False}

ranks = [df[col].rank(pct=True, ascending=higher) for col, higher in RULES.items()]
df["score"] = (sum(ranks) / len(ranks) * 100).round(1)
df = df.sort_values("score", ascending=False)

df.to_excel("shortlist.xlsx", index=False)
print(df)