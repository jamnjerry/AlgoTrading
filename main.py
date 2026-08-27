from pathlib import Path
import sys
from dataclasses import dataclass

ROOT_DIR = Path(__file__).resolve().parent
sys.path.append(str(ROOT_DIR / "src"))

from src.config.config import load_config
from src.data.tweetparsing import TweetIngestion
from src.data.spxparsing import SPXIngestion
from src.data.stockparsing import StockIngestion
# from src.features.feature_engineering import FeatureEngineer
# from src.ml.model_trainer import ModelTrainer
# from src.strategies.signal_generator import SignalGenerator
# from src.backtesting.backtester import Backtester
# from src.execution.executor import ExecutionEngine
# from src.risk.risk_manager import RiskManager
# from src.utils.logger import configure_logger


def main() -> None:
    config = load_config(ROOT_DIR / ".env", classification="backtest")

    tweetingestion = TweetIngestion(config)
    tweets = tweetingestion.load_tweets()

    spxingestion = SPXIngestion(config)
    spx_ema= spxingestion.load_spx_data()

    stockingestion = StockIngestion(config)
    betas = stockingestion.load_stock_data()

    # logger = configure_logger(config)
    # logger.info("Starting MemeCoinTrading application")

    # ingestion = DataIngestion(config)
    # data = ingestion.load_dataset("pepe")

    # engineer = FeatureEngineer(config)
    # features, labels = engineer.fit_transform(data)

    # trainer = ModelTrainer(config)
    # metrics = trainer.train_and_evaluate(features, labels)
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
