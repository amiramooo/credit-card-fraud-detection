{
 "cells": [],
 "metadata": {},
 "nbformat": 4,
 "nbformat_minor": 5
}
import os
import joblib
import pandas as pd

# Project paths
PROJECT_DIR = r"C:\Users\amir osmani\credit-card-fraud-detection"
MODEL_DIR = os.path.join(PROJECT_DIR, "models")

# Load trained model and threshold
model = joblib.load(os.path.join(MODEL_DIR, "random_forest.pkl"))
threshold = joblib.load(os.path.join(MODEL_DIR, "threshold.pkl"))


def predict_transaction(transaction):

    # Convert transaction into DataFrame
    transaction_df = pd.DataFrame([transaction])

    # Generate fraud probability
    fraud_probability = model.predict_proba(transaction_df)[0][1]

    # Apply selected threshold
    prediction = 1 if fraud_probability >= threshold else 0

    # Return prediction details
    result = {
        "fraud_probability": round(float(fraud_probability), 4),
        "prediction": "Fraudulent" if prediction == 1 else "Legitimate"
    }


    
    return result