import numpy as np
import pandas as pd

class Analysis():
    # Dictionary mapping defense company names to their stock tickers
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

    # Sentiment probabilities (assumed values)
    negsent = 0.655
    possent = 0.345

    # Main function to process each stock's data
    def start(self):
        for self.stock in self.defense_stocks.keys():
            file = self.stock + '_data.csv'  # File name for each stock's data
            self.df = pd.read_csv(file)  # Read stock data from CSV
            self.probfunc()  # Calculate probabilities
            print(self.stock)  # Print the stock name
            self.condprob()  # Calculate conditional probabilities
    
    # Function to calculate intersection probabilities
    def probfunc(self):
        # Initialize a dictionary to store counts for different conditions
        self.probdict = {'P(-|p)': 0, 'P(-|n)': 0, 'P(-|o)': 0, 
                         'P(+|p)': 0, 'P(+|n)': 0, 'P(+|o)': 0, 
                         'PO': 0, 'NO': 0, 'OO': 0}
        
        # Loop through each row of the data frame
        for index, row in self.df.iterrows():
            sentiment = ''.join(char for char in row['sentiment'] if char.isalpha())  # Clean sentiment text
            
            # Check conditions for probabilities and increment counts accordingly
            if 'POSITIVE' in sentiment and row['linregslope'] < 0:
                self.probdict['P(-|p)'] += 1
            elif 'NEGATIVE' in sentiment and row['linregslope'] < 0:
                self.probdict['P(-|n)'] += 1
            elif 'NEUTRAL' in sentiment and row['linregslope'] < 0:
                self.probdict['P(-|o)'] += 1
            elif 'POSITIVE' in sentiment and row['linregslope'] > 0:
                self.probdict['P(+|p)'] += 1
            elif 'NEGATIVE' in sentiment and row['linregslope'] > 0:
                self.probdict['P(+|n)'] += 1
            elif 'NEUTRAL' in sentiment and row['linregslope'] > 0:
                self.probdict['P(+|o)'] += 1
            elif 'POSITIVE' in sentiment and np.isnan(row['linregslope']):
                self.probdict['PO'] += 1
            elif 'NEGATIVE' in sentiment and np.isnan(row['linregslope']):
                self.probdict['NO'] += 1
            elif 'NEUTRAL' in sentiment and np.isnan(row['linregslope']):
                self.probdict['OO'] += 1
        
        # Print the probabilities dictionary
        print(self.probdict)
    
    # Function to calculate conditional probabilities
    def condprob(self):
        # Initialize a dictionary to store conditional probabilities
        self.condprobdict = {'P(-|p)':[], 'P(-|n)':[], 'P(-|o)':[], 
                             'P(+|p)':[], 'P(+|n)':[], 'P(+|o)':[]}
        
        # Loop through each key in the conditional probability dictionary
        for key in self.condprobdict.keys():
            # Check the condition (positive, negative, or neutral sentiment)
            if key.split('|')[1][0] == 'p':
                condprob = (self.probdict[key]/1459)/self.possent  # Conditional probability for positive sentiment
            elif key.split('|')[1][0] == 'n':
                condprob = (self.probdict[key]/1459)/self.negsent  # Conditional probability for negative sentiment
            
            # Append the calculated probability to the dictionary
            self.condprobdict[key].append(condprob)
        
        # Create a DataFrame from the conditional probabilities dictionary
        df = pd.DataFrame(self.condprobdict)
        
        # Save the conditional probabilities to a CSV file
        name = self.stock + '_CondProb.csv'
        df.to_csv(name, index=False)

# Run the analysis
Analysis().start()
