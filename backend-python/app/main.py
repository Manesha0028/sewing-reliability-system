from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Sewing Machine Predictive Maintenance API",
    description="ML and IoT service for sewing machine reliability",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "python-ml-api"}

# Placeholder endpoints
@app.get("/api/machines")
async def get_machines():
    return {"message": "Machines endpoint", "data": []}

@app.post("/api/predictions/rul")
async def predict_rul(machine_id: str, component_type: str):
    return {
        "machine_id": machine_id,
        "component_type": component_type,
        "rul_days": 30,
        "confidence": 0.85
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
