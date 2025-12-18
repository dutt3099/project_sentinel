import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler


def load_sequences(
    csv_path: str,
    entity_col: str,
    time_col: str,
    window: int = 50
):
    """
    Load time-series sensor data and convert it into fixed-shape
    sliding-window sequences suitable for LSTM models.

    This implementation is robust to:
    - string/categorical columns
    - NaNs
    - zero-variance sensors
    - mixed datasets (FD001, FD002, etc.)
    - inconsistent sensor availability across units
    """

    # -----------------------------
    # Load data
    # -----------------------------
    df = pd.read_csv(csv_path)

    if entity_col not in df.columns:
        raise ValueError(f"Missing entity column: {entity_col}")

    if time_col not in df.columns:
        raise ValueError(f"Missing time column: {time_col}")

    # -----------------------------
    # Determine COMMON numeric sensors
    # (critical for homogeneous tensors)
    # -----------------------------
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    numeric_cols = [c for c in numeric_cols if c not in [entity_col, time_col]]

    common_features = []
    for col in numeric_cols:
        # Column must exist with at least one non-NaN value for ALL units
        if df.groupby(entity_col)[col].apply(lambda x: x.notna().any()).all():
            common_features.append(col)

    if not common_features:
        raise ValueError(
            "No common numeric sensor columns found across all units."
        )

    # -----------------------------
    # Build sliding-window sequences
    # -----------------------------
    sequences = []

    for _, unit_df in df.groupby(entity_col):
        unit_df = unit_df.sort_values(time_col)

        # Use ONLY the common feature set
        feature_df = unit_df[common_features]

        # Skip units too short for a window
        if len(feature_df) <= window:
            continue

        # Scale per unit
        scaler = MinMaxScaler()
        data = scaler.fit_transform(feature_df.values)

        # Skip units that still produce NaNs
        if np.isnan(data).any():
            continue

        # Create sliding windows
        for i in range(len(data) - window):
            sequences.append(data[i : i + window])

    # -----------------------------
    # Final validation
    # -----------------------------
    if len(sequences) == 0:
        raise ValueError(
            "No valid sequences created. "
            "All units were filtered due to data quality issues."
        )

    return np.asarray(sequences, dtype=np.float32)
