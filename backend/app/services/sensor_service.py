"""
Service pour la gestion des données des capteurs
"""
from typing import Dict, Any, Optional
from datetime import datetime
from models.sensor import SensorData
from repositories import SensorRepository

class SensorService:
    def __init__(self, sensor_repo: SensorRepository):
        self.sensor_repo = sensor_repo
    
    def process_sensor_data(self, data: Dict[str, float]) -> SensorData:
        """
        Traite et enregistre les données des capteurs
        """
        sensor_data = SensorData(
            soil_moisture=data["soil_moisture"],
            temperature=data["temperature"],
            humidity=data["humidity"]
        )
        
        return self.sensor_repo.create(sensor_data)
    
    def get_current_conditions(self) -> Optional[Dict[str, Any]]:
        """
        Récupère les conditions actuelles
        """
        latest = self.sensor_repo.get_latest()
        if not latest:
            return None
        
        return {
            "temperature": latest.temperature,
            "humidity": latest.humidity,
            "soil_moisture": latest.soil_moisture,
            "timestamp": latest.timestamp.isoformat()
        }
    
    def get_historical_data(self, hours: int = 24) -> Dict[str, Any]:
        """
        Récupère les données historiques
        """
        data = self.sensor_repo.get_last_hours(hours)
        
        # Calculer les moyennes
        if data:
            avg_temp = sum(d.temperature for d in data) / len(data)
            avg_humidity = sum(d.humidity for d in data) / len(data)
            avg_soil = sum(d.soil_moisture for d in data) / len(data)
        else:
            avg_temp = avg_humidity = avg_soil = 0
        
        return {
            "count": len(data),
            "avg_temperature": round(avg_temp, 2),
            "avg_humidity": round(avg_humidity, 2),
            "avg_soil_moisture": round(avg_soil, 2),
            "data_points": [
                {
                    "timestamp": d.timestamp.isoformat(),
                    "temperature": d.temperature,
                    "humidity": d.humidity,
                    "soil_moisture": d.soil_moisture
                }
                for d in data
            ]
        }