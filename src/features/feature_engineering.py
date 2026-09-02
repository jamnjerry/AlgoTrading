from dataclasses import dataclass
from typing import Tuple
import pandas as pd
from sklearn.preprocessing import StandardScaler
import datetime
import numpy as np

from config.config import Config




@dataclass
class FeatureEngineer:
    config: Config
    scaler: StandardScaler = StandardScaler()

    def fit_transform(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:

        df["Target"] = df["Close"].shift(-2)
        df = df.dropna().reset_index(drop=True)
        if "Close" not in df.columns:
            raise ValueError("Dataset must include a 'target' column")

        X = df.drop(columns=["Target"])
        y = df["Target"]
        X_scaled = pd.DataFrame(
            self.scaler.fit_transform(X),
            columns=X.columns,
            index=X.index,
        )
        return X_scaled, y

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        X = df.drop(columns=["Target"], errors="ignore")
        return pd.DataFrame(
            self.scaler.transform(X),
            columns=X.columns,
            index=X.index,
        )
