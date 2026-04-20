import yfinance as yf
import pandas as pd

tickers = [
    "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "ICICIBANK.NS", "BHARTIARTL.NS",
    "SBIN.NS", "INFY.NS", "LT.NS", "ITC.NS", "HINDUNILVR.NS",
    "BAJFINANCE.NS", "ADANIENT.NS", "HCLTECH.NS", "AXISBANK.NS", "MARUTI.NS",
    "SUNPHARMA.NS", "KOTAKBANK.NS", "TITAN.NS", "NTPC.NS", "TATAMOTORS.NS",
    "ULTRACEMCO.NS", "ONGC.NS", "ASIANPAINT.NS", "COALINDIA.NS", "BAJAJFINSV.NS",
    "WIPRO.NS", "LTIM.NS", "TECHM.NS"
]

data = []
for t in tickers:
    print(f"Fetching {t}...")
    try:
        info = yf.Ticker(t).info
        data.append({
            "Symbol": t,
            "Name": info.get("longName", t),
            "Last Sale": info.get("currentPrice", "N/A"),
            "Net Change": "N/A",
            "% Change": "N/A",
            "Market Cap": info.get("marketCap", "N/A"),
            "Country": "India",
            "IPO Year": "N/A",
            "Volume": info.get("volume", "N/A"),
            "Sector": info.get("sector", "N/A"),
            "Industry": info.get("industry", "N/A")
        })
    except Exception as e:
        print(f"Error fetching {t}: {e}")
        data.append({
            "Symbol": t,
            "Name": t,
            "Last Sale": "N/A",
            "Net Change": "N/A",
            "% Change": "N/A",
            "Market Cap": "N/A",
            "Country": "India",
            "IPO Year": "N/A",
            "Volume": "N/A",
            "Sector": "N/A",
            "Industry": "N/A"
        })

df = pd.DataFrame(data)
df.to_csv("app/Data/Indian_Tickers.csv", index=False)
df.to_csv("app/Data/Indian_new_tickers.csv", index=False)
print("Done!")
