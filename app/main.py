from contextlib import asynccontextmanager
import joblib
import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from app.schemas import HouseFeatures, PredictionResponse

model = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    global model
    try:
        model = joblib.load("model.joblib")
        print("Model loaded successfully.")
    except Exception as e:
        print(f"Error loading model: {e}")
    yield

app = FastAPI(title="California House Price Predictor", lifespan=lifespan)

# Mount static directory for the HTML frontend
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
def read_root():
    return FileResponse("app/static/index.html")

@app.get("/health")
def health_check():
    return {
        "status": "healthy" if model is not None else "unhealthy",
        "model_loaded": model is not None
    }

@app.post("/predict", response_model=PredictionResponse)
def predict(features: HouseFeatures):
    if model is None:
        raise HTTPException(status_code=503, detail="Model is not loaded")

    input_array = np.array([[
        features.med_inc,
        features.house_age,
        features.ave_rooms,
        features.ave_bedrms,
        features.population,
        features.ave_occup,
        features.latitude,
        features.longitude
    ]])

    # Target in California Housing dataset is in $100,000s
    prediction = model.predict(input_array)[0]
    price_usd = round(float(prediction * 100000), 2)

    return PredictionResponse(predicted_house_price_usd=price_usd)

