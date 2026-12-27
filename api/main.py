
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
from typing import Dict
import sys
import os

# Add the src directory to Python's import path
PROJECT_DIR = r"C:\Users\amir osmani\credit-card-fraud-detection"

SRC_DIR = os.path.join(PROJECT_DIR, "src")
sys.path.append(SRC_DIR)

# Import prediction function
from predict import predict_transaction

# Create FastAPI application
app = FastAPI(
    title="Credit Card Fraud Detection API",
    description="API for detecting fraudulent credit card transactions",
    version="1.0.0"
)

# Define the expected input structure
class TransactionInput(BaseModel):

    model_config = ConfigDict(extra="forbid")

    features: Dict[str, float]


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Credit Card Fraud Detection API is running!"
    }


# Prediction endpoint
@app.post("/predict")
def predict(input_data: TransactionInput):

    try:
        features = input_data.features

        # Check required feature names
        expected_features = [
            "Time",
            *[f"V{i}" for i in range(1, 29)],
            "Amount"
        ]

        missing_features = set(expected_features) - set(features.keys())
        extra_features = set(features.keys()) - set(expected_features)

        if missing_features or extra_features:
            raise HTTPException(
                status_code=422,
                detail={
                    "missing_features": sorted(missing_features),
                    "extra_features": sorted(extra_features)
                }
            )

        # Arrange features in training order
        transaction = {
            feature: features[feature]
            for feature in expected_features
        }

        # Make prediction
        result = predict_transaction(transaction)

        return result

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
