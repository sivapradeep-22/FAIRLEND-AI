from pathlib import Path

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

ARTIFACTS_DIR = BASE_DIR / "fairlend_artifacts"
DATA_DIR = BASE_DIR / "FAIRLEND_DEMO_DATA"


# --------------------------------------------------
# 2. LOAD SAVED MODELS AND DEMO DATA
# --------------------------------------------------

model_A_bundle = joblib.load(
    ARTIFACTS_DIR / "model_A.joblib"
)

model_C_bundle = joblib.load(
    ARTIFACTS_DIR / "model_C.joblib"
)

demo_applicants = joblib.load(
    DATA_DIR / "demo_applicants.joblib"
)


# --------------------------------------------------
# 3. FASTAPI APPLICATION
# --------------------------------------------------

app = FastAPI(
    title="FAIRLEND AI API",
    description="Explainable and fairness-aware credit risk framework",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# 4. SINGLE APPLICANT INFERENCE
# --------------------------------------------------

def predict_risk(bundle, applicant):

    features = bundle["features"]

    X = applicant.reindex(
        columns=features
    ).copy()

    for col in bundle["categorical_features"]:

        categories = bundle["categorical_categories"][col]

        X[col] = pd.Categorical(
            X[col],
            categories=categories
        )

    probabilities = bundle["model"].predict_proba(X)[:, 1]

    return float(probabilities[0])


# --------------------------------------------------
# 5. BATCH INFERENCE
# --------------------------------------------------

def predict_risks(bundle, applicants):

    features = bundle["features"]

    X = applicants.reindex(
        columns=features
    ).copy()

    for col in bundle["categorical_features"]:

        categories = bundle["categorical_categories"][col]

        X[col] = pd.Categorical(
            X[col],
            categories=categories
        )

    probabilities = bundle["model"].predict_proba(X)[:, 1]

    return probabilities


# --------------------------------------------------
# 6. HEALTH CHECK
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "project": "FAIRLEND AI",
        "status": "running",
        "message": "FAIRLEND backend is operational"
    }


@app.get("/api/health")
def health():

    return {
        "status": "healthy",
        "model_A_loaded": True,
        "model_C_loaded": True,
        "demo_applicants": len(demo_applicants)
    }


# --------------------------------------------------
# 7. LIST ALL DEMO APPLICANTS
# --------------------------------------------------

@app.get("/api/applicants")
def get_applicants():

    applicant_features = demo_applicants.drop(
        columns=["DEMO_ID"]
    )

    # Batch prediction using Model A
    risks_A = predict_risks(
        model_A_bundle,
        applicant_features
    )

    # Batch prediction using Model C
    risks_C = predict_risks(
        model_C_bundle,
        applicant_features
    )

    applicants = []

    for index, demo_id in enumerate(demo_applicants["DEMO_ID"]):

        applicants.append({

            "demo_id": str(demo_id),

            "model_A_risk": round(
                float(risks_A[index]) * 100,
                4
            ),

            "model_C_risk": round(
                float(risks_C[index]) * 100,
                4
            )
        })

    return {
        "count": len(applicants),
        "applicants": applicants
    }


# --------------------------------------------------
# 8. PREDICT AN INDIVIDUAL DEMO APPLICANT
# --------------------------------------------------

@app.get("/api/predict/{demo_id}")
def predict_applicant(demo_id: str):

    matches = demo_applicants[
        demo_applicants["DEMO_ID"] == demo_id
    ]

    if matches.empty:

        raise HTTPException(
            status_code=404,
            detail="Applicant not found"
        )

    applicant = matches.drop(
        columns=["DEMO_ID"]
    )

    risk_A = predict_risk(
        model_A_bundle,
        applicant
    )

    risk_C = predict_risk(
        model_C_bundle,
        applicant
    )

    return {

        "demo_id": demo_id,

        "model_A": {
            "risk_probability": round(risk_A, 6),
            "risk_percentage": round(risk_A * 100, 4)
        },

        "model_C": {
            "risk_probability": round(risk_C, 6),
            "risk_percentage": round(risk_C * 100, 4)
        },

        "decision_note": (
            "Risk predictions are not automatic loan approval decisions."
        )
    }