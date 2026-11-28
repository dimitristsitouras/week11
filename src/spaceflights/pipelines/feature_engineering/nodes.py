import pandas as pd
from sklearn.preprocessing import StandardScaler


def select_features(data: pd.DataFrame) -> pd.DataFrame:
    """Select relevant numerical and categorical features.

    Args:
        data: Preprocessed data containing all spaceflight attributes.

    Returns:
        DataFrame containing only selected features and target variable.
    """
    features = [
        "engines",
        "passenger_capacity",
        "crew",
        "d_check_complete",
        "moon_clearance_complete",
        "iata_approved",
        "company_rating",
        "review_scores_rating",
        "price"
    ]
    # Filter to only keep columns present in the input dataset
    available_cols = [c for c in features if c in data.columns]
    return data[available_cols].dropna()


def scale_features(data: pd.DataFrame) -> pd.DataFrame:
    """Normalize features using StandardScaler.

    Args:
        data: DataFrame with selected features.

    Returns:
        DataFrame with scaled numeric features and preserved target price.
    """
    scaler = StandardScaler()
    
    feature_cols = [c for c in data.columns if c != "price"]
    
    scaled_values = scaler.fit_transform(data[feature_cols])
    scaled_df = pd.DataFrame(scaled_values, columns=feature_cols, index=data.index)
    
    if "price" in data.columns:
        scaled_df["price"] = data["price"]
        
    return scaled_df