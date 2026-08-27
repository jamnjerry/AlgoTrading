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
        self.parsed_df = self.raw_df[(self.raw_df['date'] >= '2025-08-01') & (self.raw_df['date'] <= '2026-01-01')]
        self.parsed_df.to_csv(self.parsed_path, index=False)

        return self.parsed_df
        
        
        

    # #Initialising total of values in trigger dictionary
    # total = sum(triggers.values())

    # #Initialising dictionary that will  become final csv
    # csv_dict = {'score':[], 'date':[]}

    # #For loop itering through tweets
    # for index, row in df.iterrows():

    #     #Initializing individual scores
    #     score = 0

    #     #Ittering through trigger words
    #     for word in triggers.keys():
    #         tweet = [x.casefold() for x in row['text'].split(' ')]
    #         #Adding associated score to score variable based on the amount of time it appears
    #         if word.casefold() in tweet:
    #             score += triggers[word] * tweet.count(word.casefold())
    #     #calculating percentages
    #     perc = round((score/total)*100, 2)
    #     if perc>0:
    #         #adding scores with data of tweet associated to dictionary that will become csv
    #         csv_dict['score'].append(perc)
    #         csv_dict['date'].append(row['date'])

    # #sorts csv by data and saves it in "scored_scorted.csv"
    # dfinal = pd.DataFrame(csv_dict).sort_values(by='date')
    # dfinal.to_csv('scored_sorted.csv', index=False)



