from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from telco.core.cleaning import preprocessor

TARGET = "Churn Label"
RANDOM_STATE = 42


def train_model(
    input_path="data/out/telco.xlsx",
    output_path="data/out/telco_pipeline.pkl",
):
    """Fit the preprocessing + classifier pipeline and save it to ``output_path``.

    Quick model: stratified 80/20 split, no validation set, no hyperparameter
    tuning. Returns the fitted pipeline and the held-out test split.
    """
    np.random.seed(RANDOM_STATE)
    df = pd.read_excel(input_path)

    train_split, test_split = train_test_split(
        df, test_size=0.2, stratify=df[TARGET], random_state=RANDOM_STATE
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", RandomForestClassifier(random_state=RANDOM_STATE)),
        ]
    )
    pipeline.fit(train_split.drop(TARGET, axis=1), train_split[TARGET].copy())

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, output_path)
    return pipeline, test_split
