from fastapi import FastAPI
import joblib
from contextlib import asynccontextmanager
from utils import build_features
from schemas import FraudPredictionRequest


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = joblib.load("../../models/catboost_fraud.pkl")
    app.state.tfidf = joblib.load("../../models/catboost_fraud_tfidf.pkl")
    yield
    del app.state.model
    del app.state.tfidf
    
app = FastAPI(lifespan=lifespan,
              title="Fraud Detection API",
              description="API for detecting fraudulent transactions using a CatBoost model trained on the IEEE-CIS Fraud Detection dataset.",
              version="1.0.0")

@app.get("/")
async def root():
    try:
        if not hasattr(app.state, "model") or not hasattr(app.state, "tfidf"):
            raise Exception("Model or TF-IDF vectorizer not loaded.")
        return {"status":"ok"}
    except Exception as e:
        return {"status":"error", "message": str(e)}
    
@app.post("/predict")
async def predict(transaction: FraudPredictionRequest):
    try:
        if not hasattr(app.state, "model") or not hasattr(app.state, "tfidf"):
            raise Exception("Model or TF-IDF vectorizer not loaded.")
        X = build_features(transaction, app.state.tfidf)
        prediction = app.state.model.predict(X)
        return {"prediction": int(prediction[0])}
    except Exception as e:
        return {"status":"error", "message": str(e)}