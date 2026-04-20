import os
import sys
import django
import pandas as pd
import yfinance as yf

# Mocking django setup if needed, but easier to just mock yf data or run yf calls
def test_index_logic():
    print("Testing index view logic...")
    # Mocking line 31
    data = yf.download(
        tickers=['AAPL', 'AMZN', 'QCOM', 'META', 'NVDA', 'JPM'],
        group_by = 'ticker',
        period='1mo', 
        interval='1d',
        auto_adjust=True
    )
    print("Download 1 success.")
    data.reset_index(level=0, inplace=True)
    
    # Testing line 52 access
    print("Testing trace access...")
    try:
        val = data['AAPL']['Close']
        print(f"data['AAPL']['Close'] sample: {val.iloc[0]}")
    except Exception as e:
        print(f"Trace access FAILED: {e}")

    # Testing recent stocks logic
    print("Testing recent stocks logic...")
    tickers = ['AAPL', 'AMZN', 'GOOGL', 'UBER', 'TSLA', 'MSFT']
    stocks_data = []
    for t in tickers:
        df_temp = yf.download(tickers=t, period='1d', interval='1d', auto_adjust=True, multi_level_index=False)
        if not df_temp.empty:
            df_temp.insert(0, "Ticker", t)
            stocks_data.append(df_temp)
    
    if stocks_data:
        df = pd.concat(stocks_data, axis=0)
        df.reset_index(level=0, inplace=True)
        print(f"Final columns: {df.columns.tolist()} (Count: {len(df.columns)})")
        if len(df.columns) == 7:
            df.columns = ['Date', 'Ticker', 'Close', 'High', 'Low', 'Open', 'Volume']
        print("Rename success.")
    else:
        print("No stock data found.")

if __name__ == "__main__":
    test_index_logic()
