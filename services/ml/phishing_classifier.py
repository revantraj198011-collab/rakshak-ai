from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

MODEL_PATH = Path(__file__).with_name("phishing_model.joblib")


@dataclass(frozen=True)
class Prediction:
    is_scam: bool
    probability: float


def build_pipeline() -> Pipeline:
    return Pipeline(
        steps=[
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1, max_features=5000)),
            ("classifier", LogisticRegression(max_iter=500)),
        ]
    )


def train(dataset_path: Path, model_path: Path = MODEL_PATH) -> Path:
    frame = pd.read_csv(dataset_path)
    pipeline = build_pipeline()
    pipeline.fit(frame["message"], frame["label"])
    joblib.dump(pipeline, model_path)
    return model_path


def load_model(model_path: Path = MODEL_PATH) -> Pipeline:
    if model_path.exists():
        return joblib.load(model_path)
    sample_path = Path(__file__).parents[2] / "data" / "samples" / "scam_messages.csv"
    train(sample_path, model_path)
    return joblib.load(model_path)


def predict(message: str, model_path: Path = MODEL_PATH) -> Prediction:
    model = load_model(model_path)
    probability = float(model.predict_proba([message])[0][1])
    return Prediction(is_scam=probability >= 0.5, probability=probability)


if __name__ == "__main__":
    train(Path("data/samples/scam_messages.csv"))
