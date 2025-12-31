"""
Schémas Pydantic pour les capteurs
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class SensorDataBase(BaseModel):
    soil_moisture: float = Field(..., ge=0, le=100, description="Humidité du sol (%)")
    temperature: float = Field(..., ge=-20, le=60, description="Température (°C)")
    humidity: float = Field(..., ge=0, le=100, description="Humidité de l'air (%)")

class SensorDataCreate(SensorDataBase):
    pass

class SensorDataResponse(SensorDataBase):
    id: int
    timestamp: datetime
    
    class Config:
        from_attributes = True

class HistoricalDataPoint(BaseModel):
    timestamp: datetime
    temperature: float
    humidity: float
    soil_moisture: float

class HistoricalDataResponse(BaseModel):
    count: int
    avg_temperature: float
    avg_humidity: float
    avg_soil_moisture: float
    data_points: list[HistoricalDataPoint]