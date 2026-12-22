
import pandas as pd

from sklearn.cluster import KMeans
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder


def perform_clustering(data, n_clusters=3, random_state=42):
    """
    Perform K-Means clustering using age, gender, and
    immediate family history of PDD.

    The ASD screening outcome is deliberately excluded
    from the clustering features.
    """
    required_columns = ["age", "gender", "austim"]

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    if n_clusters < 2:
        raise ValueError("n_clusters must be at least 2.")

    features = data[required_columns].copy()

    if features.isna().any().any():
        raise ValueError("Clustering features contain missing values.")

    numeric_features = ["age"]
    categorical_features = ["gender", "austim"]

    preprocessor = ColumnTransformer(
        transformers=[
            ("numeric", StandardScaler(), numeric_features),
            (
                "categorical",
                OneHotEncoder(
                    drop="if_binary",
                    handle_unknown="ignore"
                ),
                categorical_features
            )
        ]
    )

    transformed_features = preprocessor.fit_transform(features)

    model = KMeans(
        n_clusters=n_clusters,
        random_state=random_state,
        n_init=10
    )

    cluster_labels = model.fit_predict(transformed_features)

    clustered_data = data.copy()
    clustered_data["Cluster"] = cluster_labels

    return clustered_data, model, preprocessor
