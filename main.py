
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

model_A_bundle = joblib.load(ARTIFACTS_DIR / "model_A.joblib")
model_C_bundle = joblib.load(ARTIFACTS_DIR / "model_C.joblib")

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

# Local development only.
# We can restrict origins when deploying.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# 4. MODEL INFERENCE FUNCTION
# --------------------------------------------------

def predict_risk(bundle, applicant):

    features = bundle["features"]

    X = applicant.reindex(columns=features).copy()

    # Restore the categorical definitions used during training
    for col in bundle["categorical_features"]:

        categories = bundle["categorical_categories"][col]

        X[col] = pd.Categorical(
            X[col],
            categories=categories
        )

    probabilities = bundle["model"].predict_proba(X)[:, 1]

    return float(probabilities[0])


# --------------------------------------------------
# 5. HEALTH CHECK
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
# 6. LIST DEMO APPLICANTS
# --------------------------------------------------

@app.get("/api/applicants")
def get_applicants():

    applicants = []

    # Use one-row DataFrames to preserve original column dtypes
    for index in demo_applicants.index:

        applicant = demo_applicants.loc[[index]].drop(
            columns=["DEMO_ID"]
        )

        demo_id = str(demo_applicants.at[index, "DEMO_ID"])

        risk_A = predict_risk(
            model_A_bundle,
            applicant
        )

        risk_C = predict_risk(
            model_C_bundle,
            applicant
        )

        applicants.append({
            "demo_id": demo_id,
            "model_A_risk": round(risk_A * 100, 4),
            "model_C_risk": round(risk_C * 100, 4)
        })

    return {
        "count": len(applicants),
        "applicants": applicants
    }




# --------------------------------------------------
# 7. PREDICT AN INDIVIDUAL DEMO APPLICANT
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

    applicant = matches.drop(columns=["DEMO_ID"])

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
