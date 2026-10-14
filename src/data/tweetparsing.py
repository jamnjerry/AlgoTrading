import pandas as pd
import sys
from dataclasses import dataclass
sys.path.append('../../')

from config import config


@dataclass
class TweetIngestion:
    Config: config
    raw_path = str(config.load_config().tweet_data_path)
    parsed_path = str(config.load_config().tweet_parsed_path)
    raw_df = pd.read_csv(raw_path, skipinitialspace=True)

    def load_tweets(self):
        # take tweets, remove everything except the text and date columns, and return a dataframe
        self.raw_df = self.raw_df[['date', 'text']]

        #get dates from 2025-08-01 to 2026-01-01
        self.parsed_df = self.raw_df[(self.raw_df['date'] >= str(self.Config.start_date)) & (self.raw_df['date'] <= str(self.Config.end_date))]
        self.parsed_df.to_csv(self.parsed_path, index=False)

        return self.parsed_df



