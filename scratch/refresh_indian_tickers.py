import yfinance as yf
import pandas as pd
import os

tickers = [
    'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'ICICIBANK.NS', 'BHARTIARTL.NS', 
    'SBIN.NS', 'INFY.NS', 'LT.NS', 'ITC.NS', 'HINDUNILVR.NS', 
    'BAJFINANCE.NS', 'ADANIENT.NS', 'HCLTECH.NS', 'AXISBANK.NS', 'MARUTI.NS', 
    'SUNPHARMA.NS', 'KOTAKBANK.NS', 'TITAN.NS', 'NTPC.NS', 'M&M.NS', 
    'ULTRACEMCO.NS', 'ONGC.NS', 'ASIANPAINT.NS', 'COALINDIA.NS', 'BAJAJFINSV.NS',
    'ADANIPORTS.NS', 'DMART.NS', 'NESTLEIND.NS', 'POWERGRID.NS', 'JSWSTEEL.NS',
    'ADANIGREEN.NS', 'ADANIPOWER.NS', 'TATASTEEL.NS', 'HDFCLIFE.NS', 'SIEMENS.NS',
    'HINDZINC.NS', 'IOC.NS', 'BAJAJ-AUTO.NS', 'DLF.NS', 'GRASIM.NS',
    'BRITANNIA.NS', 'TECHM.NS', 'HINDALCO.NS', 'INDUSINDBK.NS', 'VEDL.NS',
    'HAVELLS.NS', 'GODREJCP.NS', 'VBL.NS', 'INDIGO.NS', 'EICHERMOT.NS',
    'BEL.NS', 'GAIL.NS', 'AMBUJACEM.NS', 'ABB.NS', 'CIPLA.NS',
    'BANKBARODA.NS', 'SHREECEM.NS', 'DIVISLAB.NS', 'DRREDDY.NS', 'JIOFIN.NS',
    'HEROMOTOCO.NS', 'APOLLOHOSP.NS', 'BPCL.NS', 'WIPRO.NS', 'MANKIND.NS',
    'TVSMOTOR.NS', 'HAL.NS', 'ICICIPRULI.NS', 'CHOLAFIN.NS', 'LODHA.NS',
    'JINDALSTEL.NS', 'BHEL.NS', 'TRENT.NS', 'PIDILITIND.NS', 'UNITDSPR.NS'
]

data = []

for symbol in tickers:
    print(f"Fetching {symbol}...")
    try:
        t = yf.Ticker(symbol)
        info = t.info
        
        # Get regular market price efficiently
        price = info.get('regularMarketPrice')
        prev_close = info.get('previousClose')
        
        net_change = "N/A"
        perc_change = "N/A"
        if price and prev_close:
            net_change = round(price - prev_close, 2)
            perc_change = round((price - prev_close) / prev_close * 100, 2)
            perc_change = f"{perc_change}%"
        
        data.append({
            'Symbol': symbol,
            'Name': info.get('shortName', 'N/A'),
            'Last Sale': price if price else 'N/A',
            'Net Change': net_change,
            '% Change': perc_change,
            'Market Cap': info.get('marketCap', 'N/A'),
            'Country': 'India',
            'IPO Year': 'N/A',
            'Volume': info.get('regularMarketVolume', 'N/A'),
            'Sector': info.get('sector', 'N/A'),
            'Industry': info.get('industry', 'N/A')
        })
    except Exception as e:
        print(f"Error fetching {symbol}: {e}")
        data.append({
            'Symbol': symbol,
            'Name': 'N/A',
            'Last Sale': 'N/A',
            'Net Change': 'N/A',
            '% Change': 'N/A',
            'Market Cap': 'N/A',
            'Country': 'India',
            'IPO Year': 'N/A',
            'Volume': 'N/A',
            'Sector': 'N/A',
            'Industry': 'N/A'
        })

df = pd.DataFrame(data)
output_path = 'app/Data/Indian_Tickers.csv'
df.to_csv(output_path, index=False)
print(f"Saved data for {len(data)} tickers to {output_path}")
