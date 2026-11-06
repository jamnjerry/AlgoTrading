from dataclasses import dataclass
from typing import Dict, Any, Tuple
import joblib
import pandas as pd
from sklearn.svm import SVC
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, mean_squared_error, r2_score, classification_report
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
from sklearn.pipeline import Pipeline

from config import config


@dataclass
class ModelTrainer:
    config: config
    model: str

    def __post_init__(self) -> None:
        if self.model == "linear":
            self.model = LogisticRegression(multi_class="multinomial", solver="lbfgs", max_iter=1000)
        elif self.model == "histgb":
            self.model = HistGradientBoostingRegressor()

    def train_and_evaluate(self, X: pd.DataFrame, y: pd.Series) -> Dict[str, Any]:
        ticker = X["ticker"].iloc[0] if "ticker" in X.columns else "Unknown"
        X = X.drop(columns=["ticker"], errors="ignore")  # Drop ticker column if it exists
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=self.config.test_size, random_state=self.config.random_state, shuffle=False
        )

        results = {}
        print(f"Training {self.model.__class__.__name__} model...", self.model)
        self.model.fit(X_train, y_train)
        y_pred = self.model.predict(X_test)
        
        print("X TEST", X_test)
        print("Y TEST", y_test)
        print("Y PRED", y_pred)

        results[self.model.__class__.__name__] = self._evaluate(self.model, X_test, y_test, y_pred)
        self._save_model(self.model, ticker)

        return results

    def _evaluate(self, model: Any, X_test: pd.DataFrame, y_test: pd.Series, y_pred: pd.Series) -> Dict[str, Any]:
        report = {"model": model.__class__.__name__}
        if hasattr(model, "predict_proba") or hasattr(model, "decision_function"):
            report["accuracy"] = accuracy_score(y_test, y_pred)
            report["classification_report"] = classification_report(y_test, y_pred, output_dict=True)
        else:
            mse = mean_squared_error(y_test, y_pred)
            report["rmse"] = float(mse ** 0.5)
            report["r2"] = r2_score(y_test, y_pred)
        return report

    def _save_model(self, model: Any, name: str) -> None:
        path = self.config.model_output_path
        path.mkdir(parents=True, exist_ok=True)
        file_path = path / f"{name}.joblib"
        joblib.dump(model, file_path)
