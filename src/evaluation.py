
import numpy as np
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    brier_score_loss,
    confusion_matrix
)


def evaluate_classification(y_true, y_probability, threshold=0.5):
    """
    Evaluate binary classification predictions.

    Parameters
    ----------
    y_true : array-like
        Actual binary outcomes (0 or 1).

    y_probability : array-like
        Predicted probabilities for the positive class.

    threshold : float
        Probability threshold for classification.

    Returns
    -------
    dict
        Classification performance metrics.
    """
    y_true = np.asarray(y_true)
    y_probability = np.asarray(y_probability)

    if len(y_true) != len(y_probability):
        raise ValueError("Actual and predicted values must have equal lengths.")

    if not np.isfinite(y_probability).all():
        raise ValueError("Predicted probabilities contain invalid values.")

    if ((y_probability < 0) | (y_probability > 1)).any():
        raise ValueError("Predicted probabilities must be between 0 and 1.")

    y_predicted = (y_probability >= threshold).astype(int)

    tn, fp, fn, tp = confusion_matrix(
        y_true, y_predicted, labels=[0, 1]
    ).ravel()

    return {
        "ROC-AUC": roc_auc_score(y_true, y_probability),
        "Accuracy": accuracy_score(y_true, y_predicted),
        "Precision": precision_score(
            y_true, y_predicted, zero_division=0
        ),
        "Recall": recall_score(
            y_true, y_predicted, zero_division=0
        ),
        "F1-score": f1_score(
            y_true, y_predicted, zero_division=0
        ),
        "Brier score": brier_score_loss(y_true, y_probability),
        "True negatives": tn,
        "False positives": fp,
        "False negatives": fn,
        "True positives": tp
    }


def compare_models(results):
    """
    Convert model evaluation results into a DataFrame.

    Parameters
    ----------
    results : dict
        Dictionary containing model names and their metrics.

    Returns
    -------
    pandas.DataFrame
        Comparative model performance table.
    """
    comparison = pd.DataFrame(results).T

    return comparison
