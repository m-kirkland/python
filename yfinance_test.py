import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

dat = yf.Ticker("MSFT")
history = dat.history(period='1mo')

print(history)

history.to_csv('history.csv')

csv_history = pd.read_csv("history.csv") 

print(csv_history)