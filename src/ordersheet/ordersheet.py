import alpaca_trade_api as tradeapi
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Alpaca API credentials (Replace these with your own keys)
API_KEY = "PKILINJVA4NZNFISQJ7W"
API_SECRET = "PNhHOQ5gjWnxxvXvk8aYWQVfXplnzQp46xcWkEFz"
BASE_URL = "https://paper-api.alpaca.markets"

# Initialize Alpaca API
api = tradeapi.REST(API_KEY, API_SECRET, BASE_URL, api_version='v2')

# Set the initial account balance
initial_balance = 1000000  # $100,000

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
scoredsorted = pd.read_csv('scored_sorted.csv')
# Function to fetch historical data for a stock
def get_historical_data(symbol, start_date, end_date):
    return api.get_barset(symbol, 'day', start=start_date, end=end_date).df

# Function to calculate simple moving averages
def calculate_sma(data, window):
    return data['close'].rolling(window=window).mean()

# Example trading strategy (simple moving average crossover)
def sma_crossover_strategy(symbol, start_date, end_date):
    # data['SMA_20'] = calculate_sma(data, 20)
    # data['SMA_50'] = calculate_sma(data, 50)
    name = list(defense_stocks.keys())[list(defense_stocks.values()).index(symbol)]
    condprob = pd.read_csv(f'{name}_CondProb.csv')
    condprob['max'] = condprob.max(axis=1)
    key = condprob.iloc[np.where(condprob == condprob['max'][0])].columns[0].split('(')[1].split(')')[0]
    information = pd.read_csv(f'{name}_information.csv')
    print(information[key][0])
    print(symbol)
    qty = round(1 + abs((1 * information[key][0])))
    print(qty)
    if '+' in key:  # Buy signal
        place_order(symbol, qty, "buy")
    elif '-' in key:  # Sell signal
        place_order(symbol, qty, "sell")

# Function to place an order
def place_order(symbol, qty, side):
    try:
        api.submit_order(
            symbol=symbol,
            qty=qty,
            side=side,
            type='trailing_stop',
            time_in_force='day',
            trail_percent=5.00
        )
        print(f"Order placed: {side} {qty} shares of {symbol}")
    except Exception as e:
        print(f"Error placing order: {e}")

# Main function to execute the trading algorithm
def main():
    format_string = '%Y-%m-%d'
    scoredsorted['timecut'] = scoredsorted['date'].str.split(' ').str[0]
    for start_date in scoredsorted['timecut'].unique():
        start_date = datetime.strptime(start_date, format_string)
        for symbol in defense_stocks.values():
            # Define trading parameters
            end_date = (start_date + timedelta(days=365)).strftime('%Y-%m-%d') 
            # end_date = datetime.now().strftime('%Y-%m-%d')

            # Execute the strategy
            sma_crossover_strategy(symbol, start_date, end_date)

            # Print account information
            account = api.get_account()
            print("Account Balance:", account.equity)

if __name__ == "__main__":
    main()

