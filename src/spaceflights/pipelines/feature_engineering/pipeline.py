from kedro.pipeline import Pipeline, node, pipeline
from .nodes import select_features, scale_features


def create_pipeline(**kwargs) -> Pipeline:
    """Creates the feature engineering pipeline.

    Returns:
        A Pipeline object containing feature selection and scaling nodes.
    """
    return pipeline(
        [
            node(
                func=select_features,
                inputs="model_input_table",
                outputs="selected_features_df",
                name="select_features_node",
            ),
            node(
                func=scale_features,
                inputs="selected_features_df",
                outputs="scaled_features_df",
                name="scale_features_node",
            ),
        ],
        tags="fe" 
    )