from pathlib import Path
import sys
from dataclasses import dataclass
import joblib
import pandas as pd
import glob

ROOT_DIR = Path(__file__).resolve().parent
sys.path.append(str(ROOT_DIR / "src"))

from src.config.config import load_config
from src.data.dataingestion import DataIngestion
from src.features.feature_engineering import FeatureEngineer
from src.ml.modeling import ModelTrainer
# from src.strategies.signal_generator import SignalGenerator
from src.backtesting.backtester import Backtester
# from src.execution.executor import ExecutionEngine
# from src.risk.risk_manager import RiskManager
# from src.utils.logger import configure_logger


def main() -> None:
    config = load_config(ROOT_DIR / ".env", classification="backtest")


    # logger = configure_logger(config)
    # logger.info("Starting Trump Tweet Analysis Application")

    dataingestion = DataIngestion()
    # tweet_data = dataingestion.load_tweets()
    tickers = pd.read_csv(config.tickers)
    for ticker in tickers["Ticker"]:
        dataingestion.load_stock_data(ticker)
    # spx = dataingestion.load_spx_data()
    

    # 1. Get path names for all files ending in .pkl inside the folder
    csv_files = glob.glob(f"{config.stock_data_path}/*.pkl")

    # 2. Read each file into a list of DataFrames
    df_list = [pd.read_pickle(str(config.stock_data_path) +
                            "/" + filename.split("stocks\\")[1]) for filename in csv_files]


    # df_list = pd.concat(df_list, ignore_index=True).groupby('Date').agg(list).reset_index()

    
    for stock in df_list:
        if not stock.empty:
            print("STOCK", stock)
            engineer = FeatureEngineer(config)
            features, labels = engineer.fit_transform(stock)

            histgb_trainer = ModelTrainer(config, model='histgb')
            histgb_metrics = histgb_trainer.train_and_evaluate(features, labels)

    stock_files = glob.glob(f"{config.stock_trans_path}/*.pkl")
    
    # 2. Read each file into a list of DataFrames
    stock_list = [pd.read_pickle(str(config.stock_trans_path) +
                            "/" + filename.split("stocks\\")[1]) for filename in stock_files]

    for st in  stock_list:
        if not st.empty:
            print("STOCK", st)

            ticker = st["ticker"].iloc[0] if "ticker" in st.columns else "FIS"
            model = joblib.load(config.model_output_path / f"{ticker}.joblib")

            backtester = Backtester()
            backtest_results = backtester.run(model,st)
            backtest_metrics = backtester.calculate_metrics(backtest_results)
            backtester.plot_results(backtest_results)

    # logger.info("Model metrics: %s", metrics)

    # strategy = SignalGenerator(config)
    # signals = strategy.generate_signals(features)

    
    # logger.info("Backtest results: %s", backtest_report)

    # executor = ExecutionEngine(config)
    # execution_report = executor.simulate(signals)
    # logger.info("Execution summary: %s", execution_report)

    # risk_manager = RiskManager(config)
    # risk_profile = risk_manager.analyze(backtest_report)
    # logger.info("Risk profile: %s", risk_profile)

    # logger.info("Application finished successfully")


if __name__ == "__main__":
    main()
