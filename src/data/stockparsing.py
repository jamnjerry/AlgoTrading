import yfinance as yf
import sys
from dataclasses import dataclass
import pandas as pd

sys.path.append('../../')

from config import config


@dataclass
class StockIngestion:
    Config: config
    spy = pd.read_csv(config.load_config().spy)
    processed_path = str(config.load_config().stock_data_path)
    
    def load_stock_data(self):
        for stock in self.spy['Ticker']:
            print(f"Loading data for {stock}")
            
            
            if 'sector' in yf.Ticker(stock).info.keys():
                sector = yf.Ticker(stock).info['sector']
                self.stock_data = yf.Ticker(stock).history(start=self.Config.start_date, end=self.Config.end_date)
                self.stock_data['sector'] = sector
                self.stock_data['ema_10'] = self.stock_data['Close'].ewm(span=10, adjust=False).mean()
            else:
                self.stock_data['sector'] = "Special"
                print(f"Sector information not available for {stock}. Skipping.")
                continue
            self.stock_data.to_csv(f"{self.processed_path}/{stock}_ema.csv")
            return self.stock_data


