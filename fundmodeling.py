import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import regex as re
from sklearn.linear_model import LinearRegression

def linreg():
    
    print('LINREG')
    fund_dict = pd.read_csv('Northrop Grumman_data.csv')
    x = []
    y = []

        
    sentiment = ''.join(char for char in fund_dict['sentiment'] if char.isalpha())

    conditions = {'-|p':[fund_dict['linregslope'] <0, fund_dict['sentiment'].str.contains('positive', case=False)] , 
                    '-|n': [fund_dict['linregslope'] <0, fund_dict['sentiment'].str.contains('negative', case=False)], 
                    '+|p': [fund_dict['linregslope'] >0, fund_dict['sentiment'].str.contains('positive', case=False)], 
                    '+|n': [fund_dict['linregslope'] >0, fund_dict['sentiment'].str.contains('negative', case=False)]}
    
    for key in conditions.keys():

        sub  = fund_dict[conditions[key][0] & conditions[key][1]]

        print()

        x = np.array(sub['score'].to_list())
        y = np.array(sub['plpercent'].to_list())
    
        print(len(x))
        print(len(y))
        # model = LinearRegression()
        # model.fit(x,y)
        # y_pred = model.predict(x)
        coefficients = np.polyfit(x, y, 1)  # 1 is the degree of the polynomial (linear)
        slope, intercept = coefficients
        line = slope * x + intercept
        ss_res = np.sum((y - line) ** 2)  # Residual sum of squares
        ss_tot = np.sum((y - np.mean(y)) ** 2)  # Total sum of squares
        r_squared = 1 - (ss_res / ss_tot)
        print('R^2:', r_squared)
        plt.scatter(x, y, color='blue', label='Data Points')  # Scatter plot
        plt.plot(x, line, color='red', label=f'Linear Fit: y={slope:.2f}x+{intercept:.2f}')  # Regression line
        plt.xlabel('X-axis')
        plt.ylabel('Y-axis')
        plt.legend()
        plt.title('Linear Regression with Matplotlib')
        plt.show()

linreg()