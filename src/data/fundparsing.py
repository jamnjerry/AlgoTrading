import yfinance as yfn
import matplotlib as plt
import pandas as pd
import datetime as dt
import numpy as np
from transformers import pipeline

# Class for analyzing stock data based on sentiment and price changes
class Analysis():
    # Dictionary mapping defense stocks to their tickers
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

    # File paths for CSV files
    sort_csv = 'scored_sorted.csv'
    original_csv = 'tweets_01-08-2021.csv'

    # Load data from CSV files
    defense_stocks_df = pd.read_csv(sort_csv)
    original_df = pd.read_csv(original_csv)

    # Sentiment analysis pipeline
    classifier = pipeline('sentiment-analysis')

    # Date format for parsing
    format_string = '%Y-%m-%d %H:%M:%S'

    # Function to perform linear regression
    def linreg(self):
        print('LINREG')
        self.x = np.array(self.fund_dict['score'])  # Independent variable (score)
        self.y = np.array(self.fund_dict['plpercent'])  # Dependent variable (percentage profit/loss)
        print(len(self.x), len(self.y))

        # Calculate coefficients for linear regression
        coefficients = np.polyfit(self.x, self.y, 1)  # Linear regression (degree 1)
        slope, intercept = coefficients
        line = f"{slope}x + {intercept}"  # Linear equation

        # Store regression results
        self.fund_dict['linregfc'].append(line)
        self.fund_dict['linregslope'].append(slope)

        print('LINE', line, 'SLOPE', slope)

    # Function to check profit/loss thresholds and update trading states
    def check(self, pl):
        stoploss = -5  # Stop loss threshold
        switchprofit = 5  # Switch profit threshold
        takeprofit = 10  # Take profit threshold
        print('CHECK', pl)

        if pl <= stoploss or pl >= takeprofit:  # Check if stop loss or take profit reached
            self.fund_dict['exit'].append(self.current_px)  # Record exit price
            self.plfinal = ((self.current_px - self.entry_px) / self.entry_px) * 100  # Calculate final P/L percentage
            self.fund_dict['plpercent'].append(self.plfinal)  # Record final P/L
            print('PL', self.plfinal)
            self.start = False  # Stop trade
            self.done = True
        elif switchprofit <= pl < takeprofit:  # Switch profit condition
            print('SWITCHPROFIT', pl)
            self.current_level = self.current_px  # Update current level

    # Main parsing function for processing data
    def parsing(self):
        for stock in self.defense_stocks.keys():  # Loop through each stock
            self.fund_dict = {'entry': [], 'exit': [], 'plpercent': [], 'linregfc': [], 'linregslope': [], 'score': [], 'sentiment': []}

            try:
                for index, row in self.defense_stocks_df.iterrows():  # Iterate over rows in the scored CSV
                    # Perform sentiment analysis on the tweet corresponding to the stock
                    sentiment = self.classifier(self.original_df.loc[self.original_df['date'] == row['date'], 'text'].values[0])
                    self.fund_dict['sentiment'].append(sentiment)  # Store sentiment

                    self.y = 0  # Initialize profit/loss
                    self.x = row['score']  # Retrieve score
                    self.fund_dict['score'].append(row['score'])

                    # Parse entry date and calculate exit date
                    entry_time = dt.datetime.strptime(row['date'], self.format_string)
                    final_exit = entry_time + dt.timedelta(weeks=4)

                    # Retrieve stock price history using yfinance
                    ticker = yfn.Ticker(self.defense_stocks[stock])
                    entry_history = ticker.history(start=entry_time, end=final_exit, interval='1d')

                    # Record entry price
                    self.entry_px = entry_history['Open'][0]
                    self.current_level = entry_history['Open'][0]
                    self.fund_dict['entry'].append(self.entry_px)

                    # Initialize trading state
                    self.start = True
                    self.plfinal = 0

                    # Iterate through stock price history
                    for index, row in entry_history.iterrows():
                        if self.start:
                            self.current_px = row['Close']  # Update current price
                            pl = ((self.current_px - self.current_level) / self.current_level) * 100  # Calculate P/L
                            self.check(pl)  # Check thresholds
                        else:
                            break

                    # Record final profit/loss if trade didn't complete
                    if self.plfinal == 0:
                        self.fund_dict['exit'].append(self.current_px)
                        plfinal = ((self.current_px - self.entry_px) / self.entry_px) * 100
                        self.fund_dict['plpercent'].append(plfinal)
                        print("DONE", plfinal, self.fund_dict['plpercent'])
                        print("STATS", self.current_px, self.entry_px)
                    else:
                        pass

                    # Perform linear regression on the collected data
                    self.linreg()

            except Exception as e:
                self.fund_dict['entry'] = 'Data may be missing for these dates'  # Handle missing data

            # Save processed data to CSV
            dfinal = pd.DataFrame(self.fund_dict)
            name = stock + '_data.csv'
            dfinal.to_csv(name, index=True)

# Execute the analysis
Analysis().parsing()

