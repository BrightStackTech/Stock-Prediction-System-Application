import yfinance as yf
import pandas as pd

tickers = ['AAPL', 'AMZN', 'GOOGL', 'UBER', 'TSLA', 'TWTR']
dfs = []
for t in tickers:
    print(f"Downloading {t}...")
    df_t = yf.download(tickers=t, period='1d', interval='1d', auto_adjust=True, multi_level_index=False)
    if not df_t.empty:
        df_t.insert(0, "Ticker", t)
        dfs.append(df_t)

if dfs:
    df = pd.concat(dfs, axis=0)
    df.reset_index(level=0, inplace=True)
    print("Columns after reset_index:")
    print(df.columns.tolist())
    print(f"Count: {len(df.columns)}")
else:
    print("No data downloaded.")
