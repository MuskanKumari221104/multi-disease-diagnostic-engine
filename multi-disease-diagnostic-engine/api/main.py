from pathlib import Path
import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from api.schemas import DiabetesInput, HeartInput, BreastCancerInput
from src.services.registry import ModelRegistry

registry = ModelRegistry(Path(os.getenv("MODEL_DIR", "artifacts")))

@asynccontextmanager
async def lifespan(app: FastAPI):
    registry.load()
    yield

app = FastAPI(title="Multi-Disease Diagnostic Engine API", version="1.0.0",
              description="Educational synthetic-data demo. Not for clinical use.",
              lifespan=lifespan)
app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse("frontend/index.html")

@app.get("/health")
def health():
    return {"status": "ok", "models_loaded": registry.loaded, "mode": "educational_demo"}

def _predict(name, payload):
    try:
        return registry.predict(name, payload.model_dump())
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))

@app.post("/api/v1/predict/diabetes")
def predict_diabetes(payload: DiabetesInput):
    return _predict("diabetes", payload)

@app.post("/api/v1/predict/heart")
def predict_heart(payload: HeartInput):
    return _predict("heart", payload)

@app.post("/api/v1/predict/breast-cancer")
def predict_breast_cancer(payload: BreastCancerInput):
    return _predict("breast_cancer", payload)
