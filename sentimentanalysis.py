import numpy as np
import pandas as pd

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

    negsent = 0.655
    possent = 0.345

    def start(self):
        for self.stock in self.defense_stocks.keys():
            file = self.stock + '_data.csv'
            self.df = pd.read_csv(file)
            self.probfunc()
            print(self.stock)
            self.condprob()
    
    def probfunc(self):
        self.probdict = {'P(-|p)': 0, 'P(-|n)': 0, 'P(-|o)': 0, 'P(+|p)': 0, 'P(+|n)': 0, 'P(+|o)': 0, 'PO': 0, 'NO': 0, 'OO': 0}
        for index, row in self.df.iterrows():
            sentiment = ''.join(char for char in row['sentiment'] if char.isalpha())
            if 'POSITIVE' in sentiment and row['linregslope'] <0:
                self.probdict['P(-|p)'] += 1
            elif 'NEGATIVE' in sentiment and row['linregslope'] <0:
                self.probdict['P(-|n)'] += 1
            elif 'NEUTRAL' in sentiment and row['linregslope'] <0:
                self.probdict['P(-|o)'] += 1
            elif 'POSITIVE' in sentiment and row['linregslope'] >0:
                self.probdict['P(+|p)'] += 1
            elif 'NEGATIVE' in sentiment and row['linregslope'] >0:
                self.probdict['P(+|n)'] += 1
            elif 'NEUTRAL' in sentiment and row['linregslope'] >0:
                self.probdict['P(+|o)'] += 1
            elif 'POSITIVE' in sentiment and np.isnan(row['linregslope']):
                self.probdict['PO'] += 1
            elif 'NEGATIVE' in sentiment and np.isnan(row['linregslope']):
                self.probdict['NO'] += 1
            elif 'NEUTRAL' in sentiment and np.isnan(row['linregslope']):
                self.probdict['OO'] += 1
        print(self.probdict)
    
    def condprob(self):
        self.condprobdict = {'P(-|p)':[], 'P(-|n)':[], 'P(-|o)':[], 'P(+|p)':[], 'P(+|n)':[], 'P(+|o)':[]}
        for key in self.condprobdict.keys():
            print(key.split('|')[1][0])
            if key.split('|')[1][0] == 'p':
                condprob = (self.probdict[key]/1459)/self.possent
            elif key.split('|')[1][0] == 'n':
                condprob = (self.probdict[key]/1459)/self.negsent
            self.condprobdict[key].append(condprob)
        df = pd.DataFrame(self.condprobdict)
        name = self.stock + '_CondProb.csv'
        df.to_csv(name, index=False)

# you have intersections, now do conditional probabilities
    

Analysis().start()