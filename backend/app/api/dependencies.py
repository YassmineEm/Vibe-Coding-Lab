"""
Dépendances FastAPI
"""
from fastapi import Depends
from sqlalchemy.orm import Session
from typing import Generator

from models import SessionLocal
from repositories import (
    SensorRepository, 
    RecommendationRepository, 
    AlertRepository
)
from services import SensorService, DecisionService

def get_db() -> Generator[Session, None, None]:
    """Dépendance pour obtenir une session DB"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_sensor_repository(db: Session = Depends(get_db)) -> SensorRepository:
    """Dépendance pour le repository des capteurs"""
    return SensorRepository(db)

def get_recommendation_repository(db: Session = Depends(get_db)) -> RecommendationRepository:
    """Dépendance pour le repository des recommandations"""
    return RecommendationRepository(db)

def get_alert_repository(db: Session = Depends(get_db)) -> AlertRepository:
    """Dépendance pour le repository des alertes"""
    return AlertRepository(db)

def get_sensor_service(
    sensor_repo: SensorRepository = Depends(get_sensor_repository)
) -> SensorService:
    """Dépendance pour le service des capteurs"""
    return SensorService(sensor_repo)

def get_decision_service(
    recommendation_repo: RecommendationRepository = Depends(get_recommendation_repository),
    alert_repo: AlertRepository = Depends(get_alert_repository)
) -> DecisionService:
    """Dépendance pour le service de décision"""
    return DecisionService(recommendation_repo, alert_repo)