import pandas as pd
import sys
from dataclasses import dataclass
sys.path.append('../../')

from config import config


@dataclass
class TweetIngestion:
    Config: config
    raw_path = str(config.load_config().tweet_data_path)
    raw_df = pd.read_csv(raw_path, skipinitialspace=True)

    def load_tweets(self):
        
        return self.raw_df
    # #Initialising dictionary of trigger words
    # triggers = {
    #     'iran': 8,           # Iran's regional activities, nuclear ambitions, and ties with groups like Hamas impact U.S. allies and influence Middle Eastern stability.
    #     'east': 4,           # General term; relevance varies widely depending on context (e.g., East Asia, Eastern Europe).
    #     'afghanistan': 6,    # Continued humanitarian concerns and instability since U.S. withdrawal remain moderate in U.S. policy.
    #     'syria': 5,          # Syria's influence has waned slightly but still involves U.S. interests, especially regarding Russian presence.
    #     'tehran': 7,         # Tehran is specifically relevant due to nuclear talks, regional conflicts, and recent attacks impacting allies.
    #     'north korea': 7,    # Ongoing nuclear threat and weapons testing provoke consistent, moderate U.S. attention.
    #     'china': 9,          # China's economic and military rise, especially in the Indo-Pacific, is a top priority for U.S. policy.
    #     'russia': 9,         # Ongoing tensions, the Ukraine war, and regional influence make Russia a high-priority issue.
    #     'ukraine': 10,       # Central in U.S.-Russia relations, with significant military and financial support given by the U.S.
    #     'NATO': 8,           # Key for American alliances in response to Russian threats and global defense posturing.
    #     'nuclear': 10,       # Nuclear issues across multiple nations (e.g., Iran, North Korea) are top priorities due to security implications.
    #     'israel': 8,         # U.S.-Israel relations are critically important, especially with recent conflicts involving Hamas and Hezbollah.
    #     'palestines': 7,     # Palestinian issues have heightened in importance due to recent regional violence and humanitarian concerns.
    #     'missile': 6,        # Missile technology remains significant in defense, particularly regarding hypersonic developments by adversaries.
    #     'missiles': 6,       # Plural form with similar relevance to "missile."
    #     'war': 8,            # General concept, highly relevant due to conflicts in Ukraine, the Middle East, and potential East Asia escalations.
    #     'warheads': 7,       # Relevant to nuclear policy and deterrence, particularly in discussions around North Korea, Iran, and arms control.
    #     'terror': 6,         # Remains relevant with emerging and persistent threats, though focus has shifted to state-level threats.
    #     'terrorist': 5,      # Generalized term; more specific threats are prioritized.
    #     'terrorists': 5      # Similar importance as "terrorist."
    # }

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



