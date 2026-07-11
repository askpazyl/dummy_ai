import time
import os
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Industrial Edge Inference Service")

class InferenceRequest(BaseModel):
    image_id: str
    camera_stream: str

@app.get("/health")
def health_check():
    # Production requirement: Check if GPU/Runtime environment variable is present
    cuda_visible = os.environ.get("NVIDIA_VISIBLE_DEVICES", "Not Set")
    return {
        "status": "healthy", 
        "hardware": "Jetson Orin Nano Super (SSD Boot)",
        "gpu_access": cuda_visible
    }

@app.post("/predict")
def predict(payload: InferenceRequest):
    start_time = time.time()
    
    # Simulating deep learning model inference latency
    time.sleep(0.015) 
    
    return {
        "image_id": payload.image_id,
        "engine": "TensorRT_Ampere_Core",
        "latency_ms": round((time.time() - start_time) * 1000, 2),
        "predictions": [{"class": "defect", "confidence": 0.98}]
    }