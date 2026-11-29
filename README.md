# Kedro Spaceflights Project - Feature Engineering Extension

## Overview and Changes
For this part of the project, I extended the standard Kedro Spaceflights tutorial by creating a separate feature_engineering pipeline, tagged  as fe. In the previous setup, the cleaned data from model_input_table went straight into the training. To organize the workflow better and prepare the data properly before training, I introduced two new processing steps :

1. select_features_node: This node takes model_input_table, removes any rows with missing values and filters the table, so we only keep the flight-related numerical and categorical features we actually plan to use.
2. scale_features_node: This node applies Scikit-Learn’s StandardScaler to all the numeric features. Scaling helps normalize variables with different value ranges so no single column dominates the model, without changing the column price and keeping completely untouched.

I also add the two datasets selected_features_df and scaled_features_df inside conf/base/catalog.yml, placing them under the 02_intermediate and 03_primary layers. Finally, I updated the split_data_node inside the existing pipeline to read scaled_features_df instead of the raw input table. This ties everything together into one continuous, working workflow.
