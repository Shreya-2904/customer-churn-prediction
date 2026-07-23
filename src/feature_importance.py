import matplotlib.pyplot as plt
import pandas as pd
import os

from sklearn.inspection import permutation_importance


def generate_feature_importance(model, X_test, y_test):

    os.makedirs("reports/feature_importance", exist_ok=True)

    result = permutation_importance(
        model,
        X_test,
        y_test,
        n_repeats=10,
        random_state=42,
        scoring="roc_auc"
    )

    feature_names = X_test.columns

    importance_df = pd.DataFrame({
        "Feature": feature_names,
        "Importance": result.importances_mean
    })

    importance_df = importance_df.sort_values(
        by="Importance",
        ascending=False
    )

    importance_df.to_csv(
        "reports/feature_importance/feature_importance.csv",
        index=False
    )

    plt.figure(figsize=(10, 6))

    plt.barh(
        importance_df["Feature"][:10],
        importance_df["Importance"][:10]
    )

    plt.xlabel("Importance")
    plt.title("Top 10 Important Features")

    plt.gca().invert_yaxis()

    plt.tight_layout()

    plt.savefig(
        "reports/feature_importance/feature_importance.png"
    )

    plt.close()

    print("Feature importance generated.")