import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import regex as re
from sklearn.linear_model import LinearRegression
import os

def linreg():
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
    # Load data from the CSV file
    print('LINREG')
    for fund in defense_stocks.keys():
        fund_dict = pd.read_csv(f'{fund}_data.csv')

        x = []  # Placeholder for independent variable values
        y = []  # Placeholder for dependent variable values

        # Extract only alphabetic characters from the 'sentiment' column
        sentiment = ''.join(char for char in fund_dict['sentiment'] if char.isalpha())

        # Define conditions for subsets based on 'linregslope' and 'sentiment'
        conditions = {
            '-|p': [fund_dict['linregslope'] < 0, fund_dict['sentiment'].str.contains('positive', case=False)],
            '-|n': [fund_dict['linregslope'] < 0, fund_dict['sentiment'].str.contains('negative', case=False)],
            '+|p': [fund_dict['linregslope'] > 0, fund_dict['sentiment'].str.contains('positive', case=False)],
            '+|n': [fund_dict['linregslope'] > 0, fund_dict['sentiment'].str.contains('negative', case=False)]
        }

        dfdict = {}
        # Iterate through each condition to perform linear regression
        for key in conditions.keys():
            # Filter the data based on the current condition
            sub = fund_dict[conditions[key][0] & conditions[key][1]]

            print()  # Blank line for separation in output

            # Extract the 'score' and 'plpercent' columns as arrays
            x = np.array(sub['score'].to_list())
            y = np.array(sub['plpercent'].to_list())

            print(len(x))  # Print the number of data points in x
            print(len(y))  # Print the number of data points in y

            # Perform linear regression using numpy's polyfit
            coefficients = np.polyfit(x, y, 1)  # 1 is the degree of the polynomial (linear)
            slope, intercept = coefficients
            line = slope * x + intercept  # Calculate the regression line

            # Calculate R-squared value
            ss_res = np.sum((y - line) ** 2)  # Residual sum of squares
            ss_tot = np.sum((y - np.mean(y)) ** 2)  # Total sum of squares
            r_squared = 1 - (ss_res / ss_tot)  # R-squared formula
            print('R^2:', r_squared)

            # Plot the data points and the regression line
            # plt.scatter(x, y, color='blue', label='Data Points')  # Scatter plot for data points
            # plt.plot(x, line, color='red', label=f'Linear Fit: y={slope:.2f}x+{intercept:.2f}')  # Regression line
            # plt.xlabel('Score (X-axis)')  # Label for X-axis
            # plt.ylabel('PL Percent (Y-axis)')  # Label for Y-axis
            # plt.legend()  # Display the legend
            # plt.title('Linear Regression with Matplotlib')  # Title of the plot
            # plt.show()  # Display the plot
            dfdict[key] = [slope, r_squared]
        df = pd.DataFrame(dfdict)
        df.to_csv(f'{fund}_information.csv')
        

# Execute the linear regression function
linreg()
