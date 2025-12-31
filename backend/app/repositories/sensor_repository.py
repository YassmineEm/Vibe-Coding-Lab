"""
Répertoire pour les opérations sur les données des capteurs
"""
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime, timedelta
from models.sensor import SensorData

class SensorRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, sensor_data: SensorData) -> SensorData:
        self.db.add(sensor_data)
        self.db.commit()
        self.db.refresh(sensor_data)
        return sensor_data
    
    def get_latest(self) -> Optional[SensorData]:
        return self.db.query(SensorData)\
            .order_by(SensorData.timestamp.desc())\
            .first()
    
    def get_by_time_range(self, 
                         start_time: datetime, 
                         end_time: datetime) -> List[SensorData]:
        return self.db.query(SensorData)\
            .filter(SensorData.timestamp.between(start_time, end_time))\
            .order_by(SensorData.timestamp.desc())\
            .all()
    
    def get_last_hours(self, hours: int = 24) -> List[SensorData]:
        end_time = datetime.utcnow()
        start_time = end_time - timedelta(hours=hours)
        return self.get_by_time_range(start_time, end_time)