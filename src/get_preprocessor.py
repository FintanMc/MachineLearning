from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder

def get_preprocessor(prune_irrelevant_features=False):

    transformers = [
        (
            "onehot_encoder",
            OneHotEncoder(sparse_output=False, handle_unknown="ignore"),
            ['gender', 'platform_usage']
        ),
        (
            "ordinal_encoder",
            OrdinalEncoder(),
            ['social_interaction_level'],
        ),
    ]

    if prune_irrelevant_features:
        transformers.append(
            (
                "keep",
                "passthrough",
                ["daily_social_media_hours", "stress_level", "anxiety_level", "sleep_hours"]
            )
        )

    return ColumnTransformer(
        transformers=transformers,
        remainder = prune_irrelevant_features and "drop" or "passthrough"
    )