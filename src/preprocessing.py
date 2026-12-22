
from pathlib import Path

import pandas as pd


def load_dataset(file_path):
    """
    Load the cleaned AutismAI dataset.

    Parameters
    ----------
    file_path : str or Path
        Path to the cleaned CSV dataset.

    Returns
    -------
    pandas.DataFrame
        Loaded dataset.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    data = pd.read_csv(file_path)

    return data


def prepare_adult_dataset(data):
    """
    Filter the dataset to eligible adults aged 18–100
    and encode the ASD screening outcome.
    """
    required_columns = ["Class/ASD", "age", "gender", "austim"]

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    data = data.copy()

    data["age"] = pd.to_numeric(data["age"], errors="coerce")

    data = data[
        data["age"].between(18, 100, inclusive="both")
    ].copy()

    data["ASD_positive"] = (
        data["Class/ASD"]
        .astype(str)
        .str.strip()
        .str.upper()
        .map({"NO": 0, "YES": 1})
    )

    if data["ASD_positive"].isna().any():
        raise ValueError("Unexpected or missing ASD outcome values.")

    return data


def select_predictors(data):
    """
    Select the predictors used in the statistical
    and machine-learning analyses.
    """
    predictor_columns = ["age", "gender", "austim"]

    missing_columns = [
        column for column in predictor_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing predictor columns: {missing_columns}")

    return data[predictor_columns].copy()
