import matplotlib.pyplot as plt
import seaborn as sns

from src.config import FIGURES_PATH
from src.logger import logger

def create_figure_directory():
    FIGURES_PATH.mkdir(parents=True, exist_ok=True)

def churn_distribution(df):

    plt.figure(figsize=(6,4))

    sns.countplot(data=df, x="Churn")

    plt.title("Customer Churn Distribution")

    plt.tight_layout()

    plt.savefig(FIGURES_PATH / "churn_distribution.png")

    plt.close()

    logger.info("Saved churn distribution plot.")

def contract_vs_churn(df):

    plt.figure(figsize=(8,5))

    sns.countplot(data=df,
                  x="Contract",
                  hue="Churn")

    plt.title("Contract Type vs Churn")

    plt.xticks(rotation=15)

    plt.tight_layout()

    plt.savefig(FIGURES_PATH / "contract_vs_churn.png")

    plt.close()

def internet_vs_churn(df):

    plt.figure(figsize=(7,5))

    sns.countplot(
        data=df,
        x="InternetService",
        hue="Churn"
    )

    plt.tight_layout()

    plt.savefig(FIGURES_PATH / "internet_vs_churn.png")

    plt.close()

def monthly_charge_distribution(df):

    plt.figure(figsize=(8,5))

    sns.histplot(
        data=df,
        x="MonthlyCharges",
        bins=30
    )

    plt.tight_layout()

    plt.savefig(FIGURES_PATH / "monthly_charges_distribution.png")

    plt.close()

def tenure_distribution(df):

    plt.figure(figsize=(8,5))

    sns.histplot(
        data=df,
        x="tenure",
        bins=30
    )

    plt.tight_layout()

    plt.savefig(FIGURES_PATH / "tenure_distribution.png")

    plt.close()

def run_eda(df):

    create_figure_directory()

    churn_distribution(df)

    contract_vs_churn(df)

    internet_vs_churn(df)

    monthly_charge_distribution(df)

    tenure_distribution(df)

    logger.info("EDA completed.")