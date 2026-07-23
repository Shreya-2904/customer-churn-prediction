from sklearn.model_selection import train_test_split

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import (
    RandomForestClassifier,
    GradientBoostingClassifier
)

from xgboost import XGBClassifier


def split_data(df):

    X = df.drop("Churn", axis=1)

    y = df["Churn"].map(
        {
            "Yes": 1,
            "No": 0
        }
    )


    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    return X_train, X_test, y_train, y_test



def get_models():

    models = {

        "Logistic Regression":
            LogisticRegression(
                max_iter=1000
            ),


        "Decision Tree":
            DecisionTreeClassifier(
                random_state=42
            ),


        "Random Forest":
            RandomForestClassifier(
                n_estimators=200,
                random_state=42
            ),


        "Gradient Boosting":
            GradientBoostingClassifier(
                random_state=42
            ),


        "XGBoost":
            XGBClassifier(
                random_state=42,
                eval_metric="logloss"
            )

    }


    return models