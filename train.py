from src.config import RAW_DATA_PATH
from src.data_loader import load_data
from src.preprocessing import validate_data, clean_data
from src.eda import run_eda
from src.logger import logger
from src.feature_importance import generate_feature_importance
from src.feature_engineering import create_preprocessor
from src.model_training import split_data, get_models
from src.evaluation import evaluate_model
from src.save_model import save_model

from sklearn.pipeline import Pipeline


def main():

    logger.info("Training pipeline started.")


    # Load data
    df = load_data(RAW_DATA_PATH)


    # Validate
    validate_data(df)


    # Clean
    df = clean_data(df)


    # Split data
    X_train, X_test, y_train, y_test = split_data(df)


    # Preprocessing
    preprocessor = create_preprocessor()


    # Models
    models = get_models()


    best_model = None
    best_auc = 0
    best_model_name = ""


    for name, model in models.items():

        pipeline = Pipeline(
            steps=[
                (
                    "preprocessor",
                    preprocessor
                ),

                (
                    "model",
                    model
                )
            ]
        )


        pipeline.fit(
            X_train,
            y_train
        )


        results = evaluate_model(
            pipeline,
            X_test,
            y_test
        )


        print("\n", name)
        print(results)


        if results["ROC-AUC"] > best_auc:

            best_auc = results["ROC-AUC"]

            best_model = pipeline

            best_model_name = name



    print("\n==============================")
    print("BEST MODEL")
    print("==============================")

    print(best_model_name)
    print("ROC-AUC:", best_auc)


    # Save final best model
    save_model(
        best_model,
        "models/churn_model.pkl"
    )
    generate_feature_importance(
    best_model,
    X_test,
    y_test
    )

    # EDA
    run_eda(df)


    logger.info("EDA completed successfully.")


    print("\nPipeline completed successfully!")

    print("\nCleaned Shape:", df.shape)



if __name__ == "__main__":
    main()