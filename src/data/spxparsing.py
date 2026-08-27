import yfinance as yf
import sys
from dataclasses import dataclass

sys.path.append('../../')

from config import config


@dataclass
class SPXIngestion:
    Config: config

    def load_spx_data(self):
        # Download S&P 500 data from Yahoo Finance
        spx_data = yf.download('^GSPC', start=self.Config.start_date, end=self.Config.end_date)

        # Calculate the 20-day EMA
        spx_data['EMA_10'] = spx_data['Close'].ewm(span=10, adjust=False).mean()

        # Save the data to a CSV file
        spx_data.to_csv('spx_ema.csv')

        return spx_data

