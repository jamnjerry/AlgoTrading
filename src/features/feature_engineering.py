from dataclasses import dataclass
from typing import Tuple
import pandas as pd
from sklearn.preprocessing import StandardScaler, MultiLabelBinarizer
import datetime
import numpy as np
import ast

from config import config




@dataclass
class FeatureEngineer:
    config: config
    scaler: StandardScaler = StandardScaler()
    mlb: MultiLabelBinarizer = MultiLabelBinarizer()

    def fit_transform(self, df: pd.DataFrame, alg) -> Tuple[pd.DataFrame, pd.Series]:

        print([type(x) for x in df['sentiment'].head(20)])
        sentiment_expanded = pd.DataFrame(
                        df["sentiment"].to_list(),
                        columns=["sentiment"],
                        index=df.index,
                    )
        print("Sentiment Expanded:", sentiment_expanded.head(20))

        if alg == "linear":
            df['triggers'] = df['triggers'].apply(lambda x: x if isinstance(x, list) else ['no_trigger'])
            
            trigger_encoded = pd.DataFrame(
                        self.mlb.fit_transform(df["triggers"]),
                        columns=self.mlb.classes_,
                        index=df.index,
                    )
            df["Target"] = df["sector"]
    
            X_scaled = pd.concat([trigger_encoded, sentiment_expanded], axis=1)

        
        if alg == "knn":
            df["Target"] = df["Close"].shift(-2)
            df['triggers'] = df['triggers'].apply(lambda x: len(",".join([l for l in x if isinstance(l, str)])) 
                                                  if isinstance(x, list) else 0)

            X_scaled = pd.concat([df['triggers'], sentiment_expanded], axis=1)

        if "Target" not in df.columns:
                    raise ValueError("Dataset must include a 'target' column")
                                    
        y = df["Target"]
            # print("X", X)


        # df = df.dropna().reset_index(drop=True)
        # print(df)
        

        
        return X_scaled, y

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        X = df.drop(columns=["Target"], errors="ignore")
        return pd.DataFrame(
            self.mlb.transform(X),
            columns=X.columns,
            index=X.index,
        )
