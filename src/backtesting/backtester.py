from dataclasses import dataclass
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yfinance as yf  # or yfinance
from config import config
from src.data.dataingestion import DataIngestion
from src.features.feature_engineering import FeatureEngineer


@dataclass
class Backtester:
    Config = config.load_config()
    initial_capital = Config.backtest_start_capital
    commission = 0.001  # Commission per trade (0.1% in this case)
    

    def run(self, model, stock, short_window: int = 50, long_window: int = 200, ):
        """Implements strategy."""

        stock_ticker = stock["ticker"].iloc[0] if "ticker" in stock.columns else "FIS"

        stock = stock.tail(int(len(stock) * 0.2)).copy()
        stock = stock.drop(columns=["Target", "ticker"])

        predictions = model.predict(stock)

        print("PREDICTIONS", predictions)


        print(f"Downloading historical data for {stock_ticker}...")

        data = yf.download(
                stock_ticker, start=config.load_config().start_date, end=config.load_config().end_date, progress=False
            )
        
            # Handle multi-index columns if returned by newer yfinance versions
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)
    
            # Ensure 'Close' column exists and drop NaNs
            data = data[["Close"]].dropna().copy()

            # Grab the last 20% of rows cleanly
    
            data = data.tail(int(len(data) * 0.2)).copy()

            data = data.iloc[1:]

            data["predictions"] = predictions
            print("DATA:", data)

        # Generate trading signals: 1 for long (buy), 0 for cash (flat)
        data["Signal"] = 0
        data.loc[
            data["predictions"] > 0, "Signal"
        ] = 1

        # # Shift signals by 1 day to prevent look-ahead bias
        # self.data["Position"] = self.data["Signal"].shift(1)
        # self.data["Position"].fillna(0, inplace=True)

        # Calculate underlying market returns and strategy returns
        data["Market_Return"] = data["Close"].pct_change(periods=2)
        data["Strategy_Return"] = (
            data["Signal"] * data["Market_Return"]
        )

        # Deduct transaction costs on position changes
        trades = data["Signal"].diff().abs().fillna(0)
        data["Strategy_Return"] -= trades * self.commission

        print("INITIAL CAPITAL:", self.initial_capital)

        # Calculate cumulative portfolio value and buy-and-hold benchmark
        data["Portfolio_Value"] = self.initial_capital * (
            1 + data["Strategy_Return"].fillna(0)
        ).cumprod()
        data["Buy_And_Hold"] = self.initial_capital * (
            1 + data["Market_Return"].fillna(0)
        ).cumprod()

        
        print("Backtest completed.")

        data['ticker'] = stock_ticker

        print("DATA", data)

        return data

    def calculate_metrics(self, data) -> dict:
        """Calculates key performance metrics."""
        portfolio_values = data["Portfolio_Value"]
        total_return = (
            portfolio_values.iloc[-1] - self.initial_capital
        ) / self.initial_capital

        strategy_returns = data["Strategy_Return"].dropna()
        sharpe_ratio = (
            np.sqrt(252) * strategy_returns.mean() / strategy_returns.std()
            if strategy_returns.std() != 0
            else 0
        )

        maxim = portfolio_values.cummax()
        drawdown = (portfolio_values - maxim) / maxim
        max_drawdown = drawdown.min()

        return {
            "Initial Capital": self.initial_capital,
            "Final Portfolio Value": portfolio_values.iloc[-1],
            "Total Return (%)": total_return * 100,
            "Sharpe Ratio": sharpe_ratio,
            "Max Drawdown (%)": max_drawdown * 100,
        }

    def plot_results(self, data):
        ticker = data['ticker'].iloc[0] if 'ticker' in data.columns else 'FIS'
        """Plots the equity curve against the buy-and-hold benchmark."""
        plt.figure(figsize=(12, 6))
        plt.plot(
            data.index,
            data["Portfolio_Value"],
            label="Trump Tweets Strategy",
            color="blue",
            linewidth=1.5,
        )
        plt.plot(
            data.index,
            data["Buy_And_Hold"],
            label="Buy & Hold Benchmark",
            color="orange",
            linestyle="--",
            linewidth=1.2,
        )
        plt.title(f"Backtest Results: Trump Tweets HistGib ({ticker})", fontsize=14)
        plt.xlabel("Date", fontsize=12)
        plt.ylabel("Portfolio Value ($)", fontsize=12)
        plt.legend(loc="upper left")
        plt.grid(True, linestyle=":", alpha=0.6)
        plt.tight_layout()
        plt.savefig(self.Config.plot_path / f"{ticker}_backtest.png", dpi=300)


# # --- Execution ---
# backtester = Backtester(
#     data, initial_capital=10000.0, commission=0.001
# )
# backtester.run_sma_crossover(short_window=50, long_window=200)
# metrics = backtester.calculate_metrics()

# print(f"\n--- Backtest Performance Results ({ticker}) ---")
# for key, value in metrics.items():
#   if isinstance(value, float):
#     print(f"{key}: {value:.2f}")
#   else:
#     print(f"{key}: {value}")

# # Display the performance chart
# backtester.plot_results()