import yfinance as yf
import sys
from dataclasses import dataclass
import pandas as pd
from transformers import pipeline
from transformers import AutoTokenizer
from transformers import AutoModelForSequenceClassification
from scipy.special import softmax

sys.path.append('../../')

from config import config


@dataclass
class DataIngestion:
    Config: config
    spy = pd.read_csv(config.load_config().spy)
    processed_path = str(config.load_config().stock_data_path)
    raw_path = str(config.load_config().tweet_data_path)
    parsed_path = str(config.load_config().tweet_parsed_path)
    raw_df = pd.read_csv(raw_path, skipinitialspace=True)
    MODEL = f'cardiffnlp/twitter-roberta-base-sentiment-latest'
    sentiment_analyzer = AutoModelForSequenceClassification.from_pretrained(MODEL)
    tokenizer = AutoTokenizer.from_pretrained(MODEL)


    def load_tweets(self):
        # take tweets, remove everything except the text and date columns, and return a dataframe
        self.raw_df = self.raw_df[['date', 'text']]

        #get dates from 2025-08-01 to 2026-01-01
        self.raw_df = self.raw_df[(self.raw_df['date'] >= str(self.Config.start_date))
                                     & (self.raw_df['date'] <= str(self.Config.end_date))]

        dates = []
        trigger_list = []
        sentiments = []
        with open("triggers.txt", "r", encoding="utf-8") as file:
            triggers = file.readlines()
            for row in self.raw_df.itertuples(index=False):
                date = row[0]
                text = row[1]
                new_text = []
                for t in text.split(" "):
                    t = '@user' if t.startswith('@') and len(t) > 1 else t
                    t = 'http' if t.startswith('http') else t
                    new_text.append(t)
                text = " ".join(new_text)
                # print(text)
                used_triggers = []
                encoded_text = self.tokenizer(text,
                                              max_length= 512,
                                              truncation=True,
                                              return_tensors="pt"
                                              )
                print(encoded_text)
                output = self.sentiment_analyzer(**encoded_text)
                sentiment = output[0][0].detach().numpy()
                sentiment = softmax(sentiment)
                sentiments.append(sentiment)
                print("HERE")
                print(sentiments)
                for trigger in triggers:
                    if trigger.strip().lower() in text.lower():
                        used_triggers.append(trigger.rstrip("\n"))
                        print(used_triggers)
                    else:
                        print("NOT FOUND")

                dates.append(date)
                trigger_list.append(used_triggers)

                
        self.parsed_df = {'date':dates, 'sentiment': sentiments, 'triggers': trigger_list}
        self.parsed_df = pd.DataFrame(self.parsed_df)
        print(self.parsed_df)

                
        self.parsed_df.to_csv(self.parsed_path, index=False)

        return self.parsed_df.head(20)

    def load_spx_data(self):
            # Download S&P 500 data from Yahoo Finance
            spx_data = yf.download('^GSPC', start=self.Config.start_date, end=self.Config.end_date)
    
            # Calculate the 20-day EMA
            spx_data['EMA_10'] = spx_data['Close'].ewm(span=10, adjust=False).mean()
    
            # Save the data to a CSV file
            spx_data.to_csv('spx_ema.csv')
    
            return spx_data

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
        
    def load_model_data(self):
        tweets = self.load_tweets()
        spx_ema = self.load_spx_data()
        stock_ema = self.load_stock_data()



        return tweets, spx_ema, stock_ema


