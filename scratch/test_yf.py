import yfinance as yf
try:
    print("Attempting to download data for AAPL...")
    data = yf.download(tickers='AAPL', period='1d', interval='1d')
    print("Download result:")
    print(data)
    if data.empty:
        print("Data is empty!")
    else:
        print("Success!")
except Exception as e:
    print(f"Error: {e}")
