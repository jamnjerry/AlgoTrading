from dataclasses import dataclass
from pathlib import Path
import os
from dotenv import load_dotenv
import datetime as dt

src_dir = Path(__file__).resolve().parent

root_dir = src_dir.parent

env_path = root_dir / '.env'

# 4. Load the file
load_dotenv(dotenv_path=env_path)
@dataclass
class BacktestConfig:
    tweet_data_path = Path(os.getenv("TWEET_DATA_PATH", "data/raw/raw_tweets.csv"))
    tweet_parsed_path = Path(os.getenv("TWEET_PARSED_PATH", "data/processed/tweets/parsed_tweets.pkl"))
    stock_data_path = Path(os.getenv("STOCK_DATA_PATH", "data/processed/stocks"))
    stock_trans_path = Path(os.getenv("STOCK_TRANS_PATH", "data/transformed/stocks"))
    plot_path = Path(os.getenv("PLOT_PATH", "data/plots"))
    spy = Path(os.getenv("SPY_DATA_PATH", "data/stocks/spy_holdings.csv"))
    tickers = Path(os.getenv("TICKERS_PATH", "tickers.csv"))
    model_output_path = Path(os.getenv("MODEL_OUTPUT_PATH", "models/trained"))
    knn_neighbors = int(os.getenv("KNN_NEIGHBORS", "5"))
    log_level = os.getenv("LOG_LEVEL", "INFO")
    test_size = float(os.getenv("TEST_SIZE", "0.2"))
    random_state = int(os.getenv("RANDOM_STATE", "42"))
    backtest_start_capital = float(os.getenv("BACKTEST_START_CAPITAL", "1000"))
    backtest_risk_per_trade = float(os.getenv("BACKTEST_RISK_PER_TRADE", "0.01"))
    start_date = dt.date.fromisoformat(os.getenv("START_DATE", "2025-08-01"))
    end_date = dt.date.fromisoformat(os.getenv("END_DATE", "2026-01-01"))



def load_config(env_path: Path = Path(".env"), classification: str = "backtest") -> BacktestConfig:
    if env_path.exists():
        load_dotenv(dotenv_path=env_path)
    else:
        raise FileNotFoundError(f"Environment file not found: {env_path}")


    return BacktestConfig()