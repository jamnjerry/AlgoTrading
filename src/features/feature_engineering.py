from dataclasses import dataclass, field
from typing import Tuple
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, MultiLabelBinarizer, OneHotEncoder
from config import config


@dataclass
class FeatureEngineer:
    config: config
    scaler: StandardScaler = field(default_factory=StandardScaler)
    mlb: MultiLabelBinarizer = field(default_factory=MultiLabelBinarizer)
    ohe: OneHotEncoder = field(default_factory=lambda: OneHotEncoder(sparse_output=False, handle_unknown='ignore'))

    def flatten_dicts(self, dict_list):
        if not dict_list or not isinstance(dict_list, list):
            dict_list = [{'negative': 0.0, 'neutral': 1.0, 'positive': 0.0}]
        row = {}
        for i, d in enumerate(dict_list):
            for k, v in d.items():
                row[f"{k}_{i}"] = v
        return row

    def flatten_triggers(self, trigger_list):
        if isinstance(trigger_list, list):
            trigger_list = [['no_trigger'] if isinstance(x, float) or len(x) == 0 else x for x in trigger_list]
            return [item for sublist in trigger_list for item in sublist]
        return ['no_triggers']

    def _process_features(self, df: pd.DataFrame, is_fit: bool = True) -> pd.DataFrame:
        # 1. Process sentiment dictionaries into a DataFrame
        tickers = df["ticker"] if "ticker" in df.columns else ["FIS"] * len(df)
        sentiment_dicts = df["sentiment"].apply(self.flatten_dicts)
        sentiment_df = pd.DataFrame(sentiment_dicts.tolist(), index=df.index)

        # 2. Process triggers using MultiLabelBinarizer
        triggers_list = df["triggers"].apply(self.flatten_triggers)
        if is_fit:
            triggers_array = self.mlb.fit_transform(triggers_list)
        else:
            triggers_array = self.mlb.transform(triggers_list)
            
        triggers_df = pd.DataFrame(
            triggers_array, 
            columns=[f"trigger_{c}" for c in self.mlb.classes_], 
            index=df.index
        )

        # 3. Process sector using OneHotEncoder
        if is_fit:
            sector_array = self.ohe.fit_transform(df[["sector"]])
        else:
            sector_array = self.ohe.transform(df[["sector"]])
            
        sector_df = pd.DataFrame(
            sector_array, 
            columns=self.ohe.get_feature_names_out(["sector"]), 
            index=df.index
        )

        ticker_df = pd.DataFrame(tickers, columns=["ticker"], index=df.index)

        # Combine all processed features into a single feature matrix
        return pd.concat([ticker_df,sentiment_df, triggers_df, sector_df], axis=1)

    def fit_transform(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
        df = df.copy()
        stock_ticker = df["ticker"].iloc[0] if "ticker" in df.columns else "Unknown"

        # Generate engineered feature matrix
        X = self._process_features(df, is_fit=True)

        # Create Target (get the percentage change in Close price over 2 days)
        df["Target"] = df["Close"].pct_change(periods=2)
        if "Target" not in df.columns or df["Target"].isnull().all():
            raise ValueError("Dataset must include a valid 'Target' column after shifting.")

        y = df["Target"]

        # Align X and y by dropping rows where Target is NaN due to shifting
        valid_idx = y.notna()
        X = X.loc[valid_idx]
        y = y.loc[valid_idx]


        df_pred = pd.concat([X, y], axis=1)

        pd.to_pickle(df_pred, self.config.stock_trans_path / f"{stock_ticker}.pkl")

        return X, y

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        return self._process_features(df, is_fit=False)