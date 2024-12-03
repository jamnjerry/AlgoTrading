import yfinance as yfn
import matplotlib as plt
import pandas as pd
import datetime as dt
import numpy as np
from transformers import pipeline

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
    sort_csv = 'scored_sorted.csv'
    original_csv = 'tweets_01-08-2021.csv'

    defense_stocks_df = pd.read_csv(sort_csv)
    original_df = pd.read_csv(original_csv)

    classifier = pipeline('sentiment-analysis')


    format_string = '%Y-%m-%d %H:%M:%S'

    def linreg(self):
        print('LINREG')
        self.x = np.array(self.fund_dict['score'])
        self.y = np.array(self.fund_dict['plpercent'])
        print(len(self.x), len(self.y))
        coefficients = np.polyfit(self.x, self.y, 1)  # 1 is the degree of the polynomial (linear)
        slope, intercept = coefficients
        line = f"{slope}x + {intercept}"
        self.fund_dict['linregfc'].append(line)
        self.fund_dict['linregslope'].append(slope)

        print('LINE', line, 'SLOPE', slope)
        # plt.scatter(self.x, self.y, color='blue', label='Data Points')  # Scatter plot
        # plt.plot(self.x, line, color='red', label=f'Linear Fit: y={slope:.2f}x+{intercept:.2f}')  # Regression line
        # plt.xlabel('X-axis')
        # plt.ylabel('Y-axis')
        # plt.legend()
        # plt.title('Linear Regression with Matplotlib')
        # plt.show()

    def check(self, pl):
        stoploss = -5
        switchprofit = 5
        takeprofit = 10
        print('CHECK', pl)
        if pl <= stoploss or pl >= takeprofit:
            self.fund_dict['exit'].append(self.current_px)
            self.plfinal = (( self.current_px - self.entry_px)/self.entry_px)*100
            self.fund_dict['plpercent'].append(self.plfinal)
            print('PL', self.plfinal)
            self.start = False
            self.done = True
        elif pl >= switchprofit and pl < takeprofit:
            print('SWITCHPROFIT', pl)
            self.current_level = self.current_px



    def parsing(self):
        for stock in self.defense_stocks.keys():
            self.fund_dict = {'entry': [], 'exit': [], 'plpercent': [], 'linregfc': [], 'linregslope': [], 'score': [], 'sentiment': []}
            try:
                for index, row in self.defense_stocks_df.iterrows():
                    sentiment = self.classifier(self.original_df.loc[self.original_df['date'] == row['date'], 'text'].values[0])
                    self.fund_dict['sentiment'].append(sentiment)
                    self.y = 0
                    self.x = row['score']
                    self.fund_dict['score'].append(row['score'])
                    entry_time = dt.datetime.strptime( row['date'], self.format_string)
                    final_exit = entry_time + dt.timedelta(weeks=4)
                    ticker = yfn.Ticker(self.defense_stocks[stock])
                    entry_history = ticker.history(start=entry_time, end=final_exit, interval='1d')
                    self.entry_px = entry_history['Open'][0]
                    self.current_level =  entry_history['Open'][0]
                    self.fund_dict['entry'].append(self.entry_px)
                    # status = 'O'
                    self.start = True
                    self.plfinal = 0
                    for index, row in entry_history.iterrows():
                        if self.start == True:
                            # if status == 'O':
                            self.current_px = row['Close']
                            pl = (( self.current_px - self.current_level)/self.current_level)*100
                            # status = 'C'
                            self.check(pl)
                            # if status == 'C':
                            #     self.current_px = row['Open']
                            #     pl = ((self.current_px - self.current_level)/self.current_level)*100
                            #     status = 'O'
                            #     self.check(pl)
                        else:
                            break
                    if self.plfinal == 0:
                        self.fund_dict['exit'].append(self.current_px)
                        plfinal = (( self.current_px - self.entry_px)/self.entry_px)*100
                        self.fund_dict['plpercent'].append(plfinal)
                        print("DONE", plfinal, self.fund_dict['plpercent'])
                        print("STATS", self.current_px, self.entry_px)
                    else:
                        pass
                    self.linreg()
            except Exception as e:
                self.fund_dict['entry'] = 'Data may be wissing for these dates'
            dfinal = pd.DataFrame(self.fund_dict)
            name = stock + '_data.csv'
            dfinal.to_csv(name, index=True)
        
#pl = current - old /old

Analysis().parsing()
