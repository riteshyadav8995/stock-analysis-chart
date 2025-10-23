from google.colab import drive
drive.mount('/content/drive')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv('/content/drive/MyDrive/Colab Notebooks/Csv_data/infy_stock.csv')

df[:10]

df.isnull().sum()

df['Open'].fillna(value=df['Open'].mean(), inplace=True)
df['Close'].fillna(value=df['Close'].mean(), inplace=True)
df['High'].fillna(value=df['High'].mean(), inplace=True)
df['Low'].fillna(value=df['Low'].mean(), inplace=True)
df['Adj Close'].fillna(value=df['Adj Close'].mean(), inplace=True)
df['Volume'].fillna(value=df['Volume'].mean(), inplace=True)

df.isnull().sum()

df.describe()
import datetime
df['Date']=pd.to_datetime(df['Date'])
plt.figure(figsize=(15,5))
plt.plot(df['Date'],df['Close'])
plt.gca().xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter('%Y-%m-%d'))
plt.gcf().autofmt_xdate()
plt.title('Date vs Close')
plt.xlabel('Date')
plt.ylabel('Close')
plt.show()
!pip install mplfinance

import mplfinance as mpf
df1 = df.set_index('Date')
mpf.plot(df1,type='candle',ylabel='Close')
df['Daily return percentage']=(df['Close']-df['Open'])/df['Open']*100
df.head()

df['Daily return percentage'].mean()
df['Daily return percentage'].median()
df['Close'].std()

df_50_day=[]
df_200_day=[]
df_50_day=df['Close'].rolling(window=50).mean()
df_200_day=df['Close'].rolling(window=200).mean()

plt.plot(df_50_day,label='50 day moving average')
plt.xlabel('Date')
plt.ylabel('Close')
plt.legend()
plt.show()

plt.plot(df_200_day,label='200 day moving average')
plt.xlabel('Date')
plt.ylabel('Close')
plt.legend()
plt.show()

df_30_day_volatility=[]
df_30_day_volatility=df['Volume'].rolling(window=30).std()

plt.figure(figsize=(15,5))
plt.plot(df_30_day_volatility,label='30 day volatility')
plt.xlabel('Date')
plt.ylabel('Volume')
plt.legend()
plt.show()

# bullish and Bearish
df['bullish']=np.where((df['Close']>df_50_day) & (df['Close'].shift(1)<df_50_day.shift(1)),True,False)
df['bearish']=np.where((df['Close']<df_50_day) & (df['Close'].shift(1)>df_50_day.shift(1)),True,False)

plt.figure(figsize=(15,5))
plt.plot(df['Date'], df_50_day ,label='50 day moving average', zorder=2)
plt.plot(df['Date'], df['Close'] ,label='Closing Price', zorder=1)

plt.scatter(df[df['bullish']]['Date'], df[df['bullish']]['Close'], color='red', marker='.',label='Bullish', zorder=4)
plt.scatter(df[df['bearish']]['Date'], df[df['bearish']]['Close'], color='black', marker='*',label='Bearish', zorder=3)
plt.xlabel('Date')
plt.ylabel('Close')
plt.legend()
plt.show()

# bullish and Bearish
df['bullish1']=np.where((df['Close']>df_200_day) & (df['Close'].shift(1)<df_200_day.shift(1)),True,False)
df['bearish1']=np.where((df['Close']<df_200_day) & (df['Close'].shift(1)>df_200_day.shift(1)),True,False)

plt.figure(figsize=(15,5))
plt.plot(df['Date'], df_200_day ,label='200 day moving average', zorder=2)
plt.plot(df['Date'], df['Close'] ,label='Closing Price', zorder=1)

plt.scatter(df[df['bullish1']]['Date'], df[df['bullish1']]['Close'], color='red', marker='.',label='Bullish', s=100, zorder=4)
plt.scatter(df[df['bearish1']]['Date'], df[df['bearish1']]['Close'], color='black', marker='*',label='Bearish', zorder=3)
plt.xlabel('Date')
plt.ylabel('Close')
plt.legend()
plt.show()

