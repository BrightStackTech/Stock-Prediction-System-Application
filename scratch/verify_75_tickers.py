import yfinance as yf

tickers = [
    "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "ICICIBANK.NS", "BHARTIARTL.NS", 
    "SBIN.NS", "INFY.NS", "LT.NS", "ITC.NS", "HINDUNILVR.NS", 
    "BAJFINANCE.NS", "ADANIENT.NS", "HCLTECH.NS", "AXISBANK.NS", "MARUTI.NS", 
    "SUNPHARMA.NS", "KOTAKBANK.NS", "TITAN.NS", "NTPC.NS", "TATAMOTORS.NS", 
    "ULTRACEMCO.NS", "ONGC.NS", "ASIANPAINT.NS", "COALINDIA.NS", "BAJAJFINSV.NS", 
    "ADANIPORTS.NS", "DMART.NS", "NESTLEIND.NS", "POWERGRID.NS", "JSWSTEEL.NS", 
    "ADANIGREEN.NS", "ADANIPOWER.NS", "TATASTEEL.NS", "LTIM.NS", "SIEMENS.NS", 
    "HINDZINC.NS", "IOC.NS", "BAJAJ-AUTO.NS", "DLF.NS", "GRASIM.NS", 
    "BRITANNIA.NS", "TECHM.NS", "HINDALCO.NS", "INDUSINDBK.NS", "VEDL.NS", 
    "ZOMATO.NS", "GODREJCP.NS", "VBL.NS", "INDIGO.NS", "EICHERMOT.NS", 
    "BEL.NS", "GAIL.NS", "AMBUJACEM.NS", "ABB.NS", "CIPLA.NS", 
    "BANKBARODA.NS", "SHREECEM.NS", "DIVISLAB.NS", "DRREDDY.NS", "JIOFIN.NS", 
    "HEROMOTOCO.NS", "APOLLOHOSP.NS", "BPCL.NS", "WIPRO.NS", "MANKIND.NS", 
    "TVSMOTOR.NS", "HAL.NS", "ICICIPRULI.NS", "CHOLAFIN.NS", "LODHA.NS", 
    "JINDALSTEL.NS", "BHEL.NS", "TRENT.NS", "PIDILITIND.NS", "UNITDSPR.NS"
]

failed = []
print(f"Verifying {len(tickers)} tickers...")

for symbol in tickers:
    try:
        t = yf.Ticker(symbol)
        # Check if we can get info or price
        price = t.info.get('regularMarketPrice')
        if price is None:
             # Try a small download if info fails
             df = yf.download(symbol, period='1d', progress=False)
             if df.empty:
                 failed.append(symbol)
                 print(f"FAILED: {symbol}")
        else:
            print(f"OK: {symbol}")
    except Exception as e:
        failed.append(symbol)
        print(f"ERROR: {symbol} - {e}")

print("\nVerification Complete.")
print(f"Total Tickers: {len(tickers)}")
print(f"Failed: {len(failed)}")
if failed:
    print(f"Failed list: {failed}")
