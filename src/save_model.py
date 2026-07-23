import joblib
import os


def save_model(model, path):

    os.makedirs(
        "models",
        exist_ok=True
    )

    joblib.dump(
        model,
        path
    )

    print(
        f"Model saved at {path}"
    )