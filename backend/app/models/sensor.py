"""
Modèles de capteurs
"""
from sqlalchemy import Column, Integer, Float, DateTime
from sqlalchemy.sql import func
from datetime import datetime
from models import Base

class SensorData(Base):
    __tablename__ = "sensor_data"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    soil_moisture = Column(Float)
    temperature = Column(Float)
    humidity = Column(Float)
    
    def __repr__(self):
        return f"<SensorData(id={self.id}, temp={self.temperature}°C)>"