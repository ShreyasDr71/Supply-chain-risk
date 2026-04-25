import json
import os

notebook_content = {
    "cells": [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Supply Chain Risk Management Training\n",
                "Upload `global_supply_chain_risk_2026.csv` in Colab files."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import pandas as pd\n",
                "import numpy as np\n",
                "from sklearn.model_selection import train_test_split\n",
                "from sklearn.pipeline import Pipeline\n",
                "from sklearn.compose import ColumnTransformer\n",
                "from sklearn.preprocessing import StandardScaler, OneHotEncoder\n",
                "from sklearn.ensemble import RandomForestClassifier\n",
                "from sklearn.metrics import classification_report, roc_auc_score\n",
                "import joblib"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Load local data (make sure data is uploaded)\n",
                "df = pd.read_csv('global_supply_chain_risk_2026.csv')\n",
                "df.head()"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Prepare Features and Labels\n",
                "# Target: Disruption_Occurred\n",
                "# Features to ignore for now: Shipment_ID, Date (unless we want to do temporal features)\n",
                "drop_cols = ['Shipment_ID', 'Date', 'Disruption_Occurred']\n",
                "X = df.drop(columns=drop_cols)\n",
                "y = df['Disruption_Occurred']\n",
                "\n",
                "# Identify categorical vs numeric columns\n",
                "num_features = X.select_dtypes(include=['int64', 'float64']).columns.tolist()\n",
                "cat_features = X.select_dtypes(include=['object']).columns.tolist()\n",
                "\n",
                "print(\"Numeric features:\", num_features)\n",
                "print(\"Categorical features:\", cat_features)"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Build Preprocessing Pipeline\n",
                "preprocessor = ColumnTransformer(\n",
                "    transformers=[\n",
                "        ('num', StandardScaler(), num_features),\n",
                "        ('cat', OneHotEncoder(handle_unknown='ignore'), cat_features)\n",
                "    ])\n",
                "\n",
                "# Build Model Pipeline\n",
                "model_pipeline = Pipeline(steps=[\n",
                "    ('preprocessor', preprocessor),\n",
                "    ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))\n",
                "])\n",
                "\n",
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n",
                "model_pipeline.fit(X_train, y_train)"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Evaluate Model\n",
                "y_pred = model_pipeline.predict(X_test)\n",
                "y_proba = model_pipeline.predict_proba(X_test)[:, 1]\n",
                "\n",
                "print(\"Classification Report: \\n\", classification_report(y_test, y_pred))\n",
                "print(\"AUC-ROC:\", roc_auc_score(y_test, y_proba))"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Save pipeline for use in Flask App\n",
                "joblib.dump(model_pipeline, 'model.joblib')\n",
                "print(\"Saved model pipeline to model.joblib. Please download this and place it in the app directory.\")"
            ]
        }
    ],
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.10.12"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 4
}

with open("c:/Users/LENOVO/Documents/Supply chain project/notebook.ipynb", "w", encoding="utf-8") as f:
    json.dump(notebook_content, f, indent=2)

print("notebook.ipynb written successfully!")
