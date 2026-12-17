from fastapi import FastAPI
from pydantic import BaseModel, Field
from predictor import recommend_crop, predict_rainfall, CROPS

app = FastAPI(
    title="Smart Crop Advisor",
    description="AI-based Crop Recommendation and Rainfall Prediction"
)

class CropInput(BaseModel):
    N: float = Field(90, ge=0, le=140)
    P: float = Field(42, ge=5, le=145)
    K: float = Field(43, ge=5, le=205)
    temperature: float = Field(21, ge=8, le=44)
    humidity: float = Field(82, ge=14, le=100)
    ph: float = Field(6.5, ge=3.5, le=10)
    rainfall: float = Field(203, ge=20, le=300)

class RainInput(BaseModel):
    crop: str = "rice"
    N: float = 90
    P: float = 42
    K: float = 43
    temperature: float = 21
    humidity: float = 82
    ph: float = 6.5

@app.get("/")
def home():
    return {"message": "Smart Crop Advisor API is running!"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/recommend-crop")
def recommend(x: CropInput):
    return recommend_crop(**x.model_dump())

@app.post("/predict-rainfall")
def rainfall(x: RainInput):
    if x.crop not in CROPS:
        return {"error": "Invalid crop name"}

    return {
        "estimated_rainfall_mm": round(
            predict_rainfall(**x.model_dump()), 1
        )
    }
