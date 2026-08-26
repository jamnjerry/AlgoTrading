from dataclasses import dataclass
from pathlib import Path
import os
from dotenv import load_dotenv


@dataclass
class Config:
    data_path: Path
    model_output_path: Path
    log_level: str
    test_size: float
    random_state: int
    backtest_start_capital: float
    backtest_risk_per_trade: float


def load_config(env_path: Path = Path(".env")) -> Config:
    if env_path.exists():
        load_dotenv(dotenv_path=env_path)
    else:
        raise FileNotFoundError(f"Environment file not found: {env_path}")

    return Config(
        data_path=Path(os.getenv("DATA_PATH", "data/raw")),
        model_output_path=Path(os.getenv("MODEL_OUTPUT_PATH", "models/trained")),
        log_level=os.getenv("LOG_LEVEL", "INFO"),
        test_size=float(os.getenv("TEST_SIZE", "0.2")),
        random_state=int(os.getenv("RANDOM_STATE", "42")),
        backtest_start_capital=float(os.getenv("BACKTEST_START_CAPITAL", "1000")),
        backtest_risk_per_trade=float(os.getenv("BACKTEST_RISK_PER_TRADE", "0.01")),
    )
