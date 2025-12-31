"""
Routes pour les capteurs
"""
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Dict, Any

from schemas.sensor import SensorDataCreate, SensorDataResponse
from services import SensorService, DecisionService
from api.dependencies import get_sensor_service, get_decision_service

router = APIRouter(prefix="/sensors", tags=["sensors"])

@router.post(
    "/data",
    status_code=status.HTTP_201_CREATED,
    response_model=Dict[str, str]
)
def receive_sensor_data(
    payload: SensorDataCreate,
    sensor_service: SensorService = Depends(get_sensor_service),
    decision_service: DecisionService = Depends(get_decision_service)
):
    """
    Recevoir les données des capteurs
    """
    try:
        # Traiter les données
        sensor_data = sensor_service.process_sensor_data(payload.dict())
        
        # Analyser pour les décisions
        decision_service.analyze_sensor_data(sensor_data)
        
        return {"message": "Sensor data saved and analyzed successfully"}
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing sensor data: {str(e)}"
        )


@router.get(
    "/latest",
    response_model=SensorDataResponse
)
def get_latest_sensor_data(
    sensor_service: SensorService = Depends(get_sensor_service)
):
    """
    Récupère les dernières données des capteurs
    """
    latest = sensor_service.get_current_conditions()
    if not latest:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No sensor data available"
        )
    return latest


@router.get("/historical")
def get_historical_data(
    hours: int = 24,
    sensor_service: SensorService = Depends(get_sensor_service)
):
    """
    Récupère les données historiques
    """
    if hours > 720:  # Limite à 30 jours
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Maximum 720 hours (30 days) allowed"
        )
    
    return sensor_service.get_historical_data(hours)