"""
Validateurs pour les données
"""
from typing import Any, Dict
from datetime import datetime

def validate_sensor_data(data: Dict[str, Any]) -> bool:
    """
    Valide les données des capteurs
    """
    required_fields = ["soil_moisture", "temperature", "humidity"]
    
    # Vérifier les champs requis
    for field in required_fields:
        if field not in data:
            return False
    
    # Vérifier les plages
    if not (0 <= data["soil_moisture"] <= 100):
        return False
    
    if not (-20 <= data["temperature"] <= 60):
        return False
    
    if not (0 <= data["humidity"] <= 100):
        return False
    
    return True


def validate_timestamp(timestamp_str: str) -> bool:
    """
    Valide un timestamp ISO
    """
    try:
        datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
        return True
    except (ValueError, TypeError):
        return False