import yfinance as yf
data = yf.download(tickers=['AAPL', 'AMZN'], period='1mo', interval='1d', group_by='ticker')
data.reset_index(level=0, inplace=True)
print("Columns after reset_index:")
print(data.columns)
print("First few rows after reset_index:")
print(data.head())
print("Accessing 'Date' column:")
try:
    print(data['Date'])
except Exception as e:
    print(f"Error accessing 'Date': {e}")
