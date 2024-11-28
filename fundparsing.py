import yfinance as yfn
import matplotlib as mtp
import pandas as pd
import datetime as dt

class Analysis():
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


    format_string = '%Y-%m-%d %H:%M:%S'

    def check(self, pl):
        stoploss = -5
        switchprofit = 5
        takeprofit = 10
        print('CHECK', pl)
        if pl <= stoploss:
            #linreg(pl)
            print('LOSS', pl)
            self.start = False
        elif pl >= takeprofit:
            print('PROFIT',  pl)
            self.start = False
        elif pl >= switchprofit and pl < takeprofit:
            print('SWITCHPROFIT', pl)
            self.entry_px = self.current_px

    def parsing(self):
        for stock in self.defense_stocks.keys():
            for index, row in self.defense_stocks_df.iterrows():
                entry_time = dt.datetime.strptime( row['date'], self.format_string)
                final_exit = entry_time + dt.timedelta(weeks=4)
                ticker = yfn.Ticker(self.defense_stocks[stock])
                entry_history = ticker.history(start=entry_time, end=final_exit, interval='1d')
                old_close = None
                self.entry_px = entry_history['Open'][0]
                status = 'O'
                self.start = True
                for index, row in entry_history.iterrows():
                    if self.start == True:
                        if status == 'O':
                            self.current_px = row['Close']
                            pl = (( self.current_px - self.entry_px)/self.entry_px)*100
                            status = 'C'
                            self.check(pl)
                        if status == 'C':
                            self.current_px = row['Open']
                            pl = ((self.current_px - self.entry_px)/self.entry_px)*100
                            status = 'O'
                            self.check(pl)
                    else:
                        break
#pl = current - old /old

Analysis().parsing()
