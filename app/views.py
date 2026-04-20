from urllib import request
from django.shortcuts import render
from django.http import HttpResponse
from django.template import RequestContext

from plotly.offline import plot
import plotly.graph_objects as go
import plotly.express as px
from plotly.graph_objs import Scatter

import pandas as pd
import numpy as np
import json

import yfinance as yf
import datetime as dt
import qrcode

from .models import Project

from sklearn.linear_model import LinearRegression
from sklearn import preprocessing, model_selection, svm




# The Home page when Server loads up
def index(request):
    # ================================================= Left Card Plot =========================================================
    # Here we use yf.download function
    data = yf.download(
        
        # passes the ticker
        tickers=['TCS.NS', 'INFY.NS', 'HCLTECH.NS', 'WIPRO.NS', 'LTIM.NS', 'TECHM.NS'],
        
        group_by = 'ticker',
        
        threads=True, # Set thread value to true
        
        # used for access data[ticker]
        period='1mo', 
        interval='1d',
        auto_adjust=True
    
    )

    data.reset_index(level=0, inplace=True)



    fig_left = go.Figure()
    fig_left.add_trace(
                go.Scatter(x=data['Date'], y=data['TCS.NS']['Close'], name="TCS.NS")
            )
    fig_left.add_trace(
                go.Scatter(x=data['Date'], y=data['INFY.NS']['Close'], name="INFY.NS")
            )
    fig_left.add_trace(
                go.Scatter(x=data['Date'], y=data['HCLTECH.NS']['Close'], name="HCLTECH.NS")
            )
    fig_left.add_trace(
                go.Scatter(x=data['Date'], y=data['WIPRO.NS']['Close'], name="WIPRO.NS")
            )
    fig_left.add_trace(
                go.Scatter(x=data['Date'], y=data['LTIM.NS']['Close'], name="LTIM.NS")
            )
    fig_left.add_trace(
                go.Scatter(x=data['Date'], y=data['TECHM.NS']['Close'], name="TECHM.NS")
            )
    fig_left.update_layout(paper_bgcolor="#14151b", plot_bgcolor="#14151b", font_color="white")

    plot_div_left = plot(fig_left, auto_open=False, output_type='div')


    # ================================================ To show recent stocks ==============================================
    
    tickers = ['TCS.NS', 'INFY.NS', 'HCLTECH.NS', 'WIPRO.NS', 'LTIM.NS', 'TECHM.NS']
    stocks_data = []
    
    for ticker_symbol in tickers:
        df_temp = yf.download(tickers=ticker_symbol, period='1d', interval='1d', auto_adjust=True, multi_level_index=False)
        if not df_temp.empty:
            df_temp.insert(0, "Ticker", ticker_symbol)
            stocks_data.append(df_temp)

    if stocks_data:
        df = pd.concat(stocks_data, axis=0)
        df.reset_index(level=0, inplace=True)
        # Ensure consistent column naming
        if len(df.columns) == 7:
            df.columns = ['Date', 'Ticker', 'Close', 'High', 'Low', 'Open', 'Volume']
        
        convert_dict = {'Date': object}
        df = df.astype(convert_dict)
        df.drop('Date', axis=1, inplace=True)

        json_records = df.reset_index().to_json(orient ='records')
        recent_stocks = json.loads(json_records)
    else:
        recent_stocks = []

    # ========================================== Page Render section =====================================================

    return render(request, 'index.html', {
        'plot_div_left': plot_div_left,
        'recent_stocks': recent_stocks
    })

def search(request):
    return render(request, 'search.html', {})

def ticker(request):
    # ================================================= Load Ticker Table ================================================
    ticker_df = pd.read_csv('app/Data/Indian_new_tickers.csv') 
    json_ticker = ticker_df.reset_index().to_json(orient ='records')
    ticker_list = []
    ticker_list = json.loads(json_ticker)


    return render(request, 'ticker.html', {
        'ticker_list': ticker_list
    })


# The Predict Function to implement Machine Learning as well as Plotting
def predict(request, ticker_value, number_of_days):
    try:
        # ticker_value = request.POST.get('ticker')
        ticker_value = ticker_value.upper()
        # Fetch 5 days to ensure we get a full intraday session for the current day
        df = yf.download(tickers = ticker_value, period='5d', interval='1m', auto_adjust=True, multi_level_index=False)
        if not df.empty:
            df.index = df.index.tz_convert('Asia/Kolkata')
            # Slice to only include the latest trading day found in the data
            latest_day = df.index.date[-1]
            df = df[df.index.date == latest_day]
        
        print("Downloaded ticker = {} successfully".format(ticker_value))
    except:
        return render(request, 'API_Down.html', {})

    try:
        # number_of_days = request.POST.get('days')
        number_of_days = int(number_of_days)
    except:
        return render(request, 'Invalid_Days_Format.html', {})

    Valid_Ticker = [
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

    if ticker_value not in Valid_Ticker:
        return render(request, 'Invalid_Ticker.html', {})
    
    if number_of_days < 0:
        return render(request, 'Negative_Days.html', {})
    
    if number_of_days > 365:
        return render(request, 'Overflow_days.html', {})
    

    fig = go.Figure()
    fig.add_trace(go.Candlestick(x=df.index,
                open=df['Open'],
                high=df['High'],
                low=df['Low'],
                close=df['Close'], name = 'market data'))
    fig.update_layout(
                        title='{} live share price evolution'.format(ticker_value),
                        yaxis_title='Stock Price (INR per Shares)')
    # Set x-axis range from 9:00 AM to 4:00 PM IST based on the latest date in the data
    if not df.empty:
        current_date = df.index[0].date()
        start_time = dt.datetime.combine(current_date, dt.time(9, 0))
        end_time = dt.datetime.combine(current_date, dt.time(16, 0))
        fig.update_xaxes(range=[start_time, end_time])
    else:
        # Fallback if df is empty but we still want to show the range for today
        import datetime as dt_local
        today_ist = dt_local.date.today()
        start_time = dt_local.datetime.combine(today_ist, dt_local.time(9, 0))
        end_time = dt_local.datetime.combine(today_ist, dt_local.time(16, 0))
        fig.update_xaxes(range=[start_time, end_time])

    fig.update_xaxes(
        rangeslider_visible=True,
    rangeselector=dict(
        buttons=list([
            dict(count=15, label="15m", step="minute", stepmode="backward"),
            dict(count=45, label="45m", step="minute", stepmode="backward"),
            dict(count=1, label="HTD", step="hour", stepmode="todate"),
            dict(count=3, label="3h", step="hour", stepmode="backward"),
            dict(step="all")
        ])
        )
    )
    fig.update_layout(paper_bgcolor="#14151b", plot_bgcolor="#14151b", font_color="white")
    plot_div = plot(fig, auto_open=False, output_type='div')



    # ========================================== Machine Learning ==========================================


    try:
        df_ml = yf.download(tickers = ticker_value, period='3mo', interval='1h', auto_adjust=True, multi_level_index=False)
    except:
        ticker_value = 'TCS.NS'
        df_ml = yf.download(tickers = ticker_value, period='3mo', interval='1m', auto_adjust=True, multi_level_index=False)

    # Fetching ticker values from Yahoo Finance API 
    df_ml = df_ml[['Close']].copy()
    forecast_out = int(number_of_days)
    df_ml['Prediction'] = df_ml[['Close']].shift(-forecast_out)
    # Splitting data for Test and Train
    X = np.array(df_ml.drop(['Prediction'], axis=1))
    X = preprocessing.scale(X)
    X_forecast = X[-forecast_out:]
    X = X[:-forecast_out]
    y = np.array(df_ml['Prediction'])
    y = y[:-forecast_out]
    X_train, X_test, y_train, y_test = model_selection.train_test_split(X, y, test_size = 0.2)
    # Applying Linear Regression
    clf = LinearRegression()
    clf.fit(X_train,y_train)
    # Prediction Score
    confidence = clf.score(X_test, y_test)
    # Predicting for 'n' days stock data
    forecast_prediction = clf.predict(X_forecast)
    forecast = forecast_prediction.tolist()


    # ========================================== Plotting predicted data ======================================


    pred_dict = {"Date": [], "Prediction": []}
    for i in range(0, len(forecast)):
        pred_dict["Date"].append(dt.datetime.today() + dt.timedelta(days=i))
        pred_dict["Prediction"].append(forecast[i])
    
    pred_df = pd.DataFrame(pred_dict)
    pred_fig = go.Figure([go.Scatter(x=pred_df['Date'], y=pred_df['Prediction'])])
    pred_fig.update_xaxes(rangeslider_visible=True)
    pred_fig.update_layout(paper_bgcolor="#14151b", plot_bgcolor="#14151b", font_color="white")
    plot_div_pred = plot(pred_fig, auto_open=False, output_type='div')

    # ========================================== Display Ticker Info ==========================================

    ticker = pd.read_csv('app/Data/Indian_Tickers.csv')
    to_search = ticker_value
    ticker.columns = ['Symbol', 'Name', 'Last_Sale', 'Net_Change', 'Percent_Change', 'Market_Cap',
                    'Country', 'IPO_Year', 'Volume', 'Sector', 'Industry']
    for i in range(0,ticker.shape[0]):
        if ticker.Symbol[i] == to_search:
            Symbol = ticker.Symbol[i]
            Name = ticker.Name[i]
            Last_Sale = ticker.Last_Sale[i]
            Net_Change = ticker.Net_Change[i]
            Percent_Change = ticker.Percent_Change[i]
            Market_Cap = ticker.Market_Cap[i]
            Country = ticker.Country[i]
            IPO_Year = ticker.IPO_Year[i]
            Volume = ticker.Volume[i]
            Sector = ticker.Sector[i]
            Industry = ticker.Industry[i]
            break

    # ========================================== Page Render section ==========================================
    

    return render(request, "result.html", context={ 'plot_div': plot_div, 
                                                    'confidence' : confidence,
                                                    'forecast': forecast,
                                                    'ticker_value':ticker_value,
                                                    'number_of_days':number_of_days,
                                                    'plot_div_pred':plot_div_pred,
                                                    'Symbol':Symbol,
                                                    'Name':Name,
                                                    'Last_Sale':Last_Sale,
                                                    'Net_Change':Net_Change,
                                                    'Percent_Change':Percent_Change,
                                                    'Market_Cap':Market_Cap,
                                                    'Country':Country,
                                                    'IPO_Year':IPO_Year,
                                                    'Volume':Volume,
                                                    'Sector':Sector,
                                                    'Industry':Industry,
                                                    })
