from pathlib import Path
import sys
from dataclasses import dataclass
import pandas as pd
import glob

ROOT_DIR = Path(__file__).resolve().parent
sys.path.append(str(ROOT_DIR / "src"))

from src.config.config import load_config
from src.data.dataingestion import DataIngestion
from src.features.feature_engineering import FeatureEngineer
from src.ml.modeling import ModelTrainer
# from src.strategies.signal_generator import SignalGenerator
# from src.backtesting.backtester import Backtester
# from src.execution.executor import ExecutionEngine
# from src.risk.risk_manager import RiskManager
# from src.utils.logger import configure_logger


def main() -> None:
    config = load_config(ROOT_DIR / ".env", classification="backtest")


    # logger = configure_logger(config)
    # logger.info("Starting MemeCoinTrading application")

    dataingestion = DataIngestion(config)
    # print(config.spy)
    tweet_data = dataingestion.load_tweets()
    spy = pd.read_csv(config.spy)
    for ticker in spy["Ticker"]:
        dataingestion.load_stock_data(ticker)
    # spx = dataingestion.load_spx_data()
    

    # 1. Get path names for all files ending in .csv inside the folder
    # csv_files = glob.glob(f"{config.stock_data_path}/*.csv")

    # 2. Read each file into a list of DataFrames
    # df_list = [pd.read_csv(str(config.stock_data_path) +
    #                         "/" + filename.split("stocks\\")[1]) for filename in csv_files]

    # for stock in df_list:
    #     if stock.empty:
    #         print("Empty DataFrame, skipping...")
    #         continue

    #     engineer = FeatureEngineer(config)
    #     features_lin, labels_lin = engineer.fit_transform(stock, alg="linear")
    #     features_knn, labels_knn = engineer.fit_transform(stock, alg="knn")

    #     lin_trainer = ModelTrainer(config, model="linear")
    #     linear_metrics = lin_trainer.train_and_evaluate(features_lin, labels_lin)
    #     knn_trainer = ModelTrainer(config, model="knn")
    #     knn_metrics = knn_trainer.train_and_evaluate(features_knn, labels_knn)

    # logger.info("Model metrics: %s", metrics)

    # strategy = SignalGenerator(config)
    # signals = strategy.generate_signals(features)

    # backtester = Backtester(config)
    # backtest_report = backtester.run(signals)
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
