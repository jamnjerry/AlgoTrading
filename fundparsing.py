import yfinance as yfn
import matplotlib as mtp
import pandas as pd

defense_stocks = {
    "Lockheed Martin": "LMT",
    "Northrop Grumman": "NOC",
    "General Dynamics": "GD",
    "Raytheon Technologies": "RTX",
    "Boeing": "BA",
    "L3Harris Technologies": "LHX",
    "Huntington Ingalls Industries": "HII",
    "Textron": "TXT",
    "SAIC": "SAIC",
    "AeroVironment": "AVAV"
}
csv = 'scored_sorted.csv'

defense_stocks_df = pd.read_csv(csv)

fund_dict = {'entry': [], 'exit': [], 'plpercent': [], 'linregfc': [], 'liregslope': [], 'win': []}

stoploss = 0.05
switchprofit = 0.20
takeprofit = 0.50

for stock in defense_stocks.keys():
    for index, row in defense_stocks_df.iterrows():
        entry_time = row['date']
        entry_px = yfn.Ticker(defense_stocks[stock])



