"""
Phase 9: FastAPI Backend
REST API for flight telemetry data access
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Optional
import pandas as pd
import joblib
import json
from pathlib import Path
from datetime import datetime

app = FastAPI(
    title="Aircraft Flight Telemetry Analytics API",
    description="REST API for NASA DASHlink Flight Data Analytics",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load data
DATA_DIR = Path(__file__).parent.parent / "data" / "processed"
MODELS_DIR = Path(__file__).parent.parent / "models"
REPORTS_DIR = Path(__file__).parent.parent / "reports"

df = pd.read_parquet(DATA_DIR / "processed_flight_data.parquet")
model = joblib.load(MODELS_DIR / "gradient_boosting.pkl")

# Models
class FlightResponse(BaseModel):
    flight_id: int
    label: int
    parameters: dict

class StatsResponse(BaseModel):
    total_flights: int
    nominal_flights: int
    anomalous_flights: int
    anomaly_rate: float

class PredictionRequest(BaseModel):
    features: List[float]

class PredictionResponse(BaseModel):
    prediction: int
    anomaly_probability: float

# Endpoints
@app.get("/")
def root():
    """API root endpoint"""
    return {
        "message": "Aircraft Flight Telemetry Analytics API",
        "version": "1.0.0",
        "endpoints": [
            "/flights",
            "/flights/{flight_id}",
            "/statistics",
            "/anomalies",
            "/predict",
            "/report"
        ]
    }

@app.get("/flights", response_model=List[FlightResponse])
def get_flights(
    limit: int = Query(100, le=1000),
    offset: int = Query(0, ge=0),
    label: Optional[int] = Query(None, ge=0, le=3)
):
    """Get flight records with pagination"""
    filtered_df = df if label is None else df[df['label'] == label]
    
    flights = []
    for idx, row in filtered_df[offset:offset+limit].iterrows():
        flights.append({
            "flight_id": int(row['flight_id']),
            "label": int(row['label']),
            "parameters": {
                f"p{i}_mean": float(row[f'p{i}_mean']) 
                for i in range(5)
            }
        })
    
    return flights

@app.get("/flights/{flight_id}")
def get_flight(flight_id: int):
    """Get specific flight by ID"""
    flight = df[df['flight_id'] == flight_id]
    
    if flight.empty:
        raise HTTPException(status_code=404, detail="Flight not found")
    
    row = flight.iloc[0]
    return {
        "flight_id": int(row['flight_id']),
        "label": int(row['label']),
        "parameters": {col: float(row[col]) for col in df.columns if col not in ['flight_id', 'label']}
    }

@app.get("/statistics", response_model=StatsResponse)
def get_statistics():
    """Get overall statistics"""
    total = len(df)
    nominal = int((df['label'] == 0).sum())
    anomalous = int((df['label'] != 0).sum())
    
    return {
        "total_flights": total,
        "nominal_flights": nominal,
        "anomalous_flights": anomalous,
        "anomaly_rate": round((anomalous / total) * 100, 2)
    }

@app.get("/anomalies")
def get_anomalies(limit: int = Query(100, le=1000)):
    """Get anomalous flights"""
    anomalies = df[df['label'] != 0].head(limit)
    
    result = []
    for idx, row in anomalies.iterrows():
        result.append({
            "flight_id": int(row['flight_id']),
            "label": int(row['label']),
            "anomaly_type": f"Type {int(row['label'])}",
            "risk_level": "High" if row['label'] >= 2 else "Medium"
        })
    
    return result

@app.post("/predict", response_model=PredictionResponse)
def predict_anomaly(request: PredictionRequest):
    """Predict if flight is anomalous"""
    if len(request.features) != 80:
        raise HTTPException(status_code=400, detail="Expected 80 features")
    
    import numpy as np
    features = np.array(request.features).reshape(1, -1)
    
    prediction = int(model.predict(features)[0])
    proba = float(model.predict_proba(features)[0][1])
    
    return {
        "prediction": prediction,
        "anomaly_probability": round(proba, 4)
    }

@app.get("/report")
def download_report():
    """Download HTML report"""
    report_path = REPORTS_DIR / "Mission_Analysis_Report.html"
    
    if not report_path.exists():
        raise HTTPException(status_code=404, detail="Report not found")
    
    return FileResponse(
        path=str(report_path),
        filename="Mission_Analysis_Report.html",
        media_type="text/html"
    )

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "data_loaded": len(df) > 0,
        "model_loaded": model is not None
    }

if __name__ == "__main__":
    import uvicorn
    
    print("="*60)
    print("STARTING FASTAPI SERVER")
    print("="*60)
    print("API URL: http://127.0.0.1:8000")
    print("Docs: http://127.0.0.1:8000/docs")
    print("="*60)
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
