"""
Routes pour les recommandations et alertes
"""
from fastapi import APIRouter, Depends
from typing import List

from schemas.recommendation import (
    RecommendationResponse, 
    AlertResponse,
    RecommendationSummary
)
from services import DecisionService
from repositories import RecommendationRepository, AlertRepository
from api.dependencies import (
    get_decision_service,
    get_recommendation_repository,
    get_alert_repository
)

router = APIRouter(prefix="/decisions", tags=["decisions"])

@router.get("/recommendations", response_model=List[RecommendationResponse])
def get_recommendations(
    recommendation_repo: RecommendationRepository = Depends(get_recommendation_repository)
):
    """
    Récupère toutes les recommandations
    """
    return recommendation_repo.get_all()


@router.get("/recommendations/summary", response_model=RecommendationSummary)
def get_recommendations_summary(
    decision_service: DecisionService = Depends(get_decision_service)
):
    """
    Récupère un résumé des recommandations
    """
    return decision_service.get_recommendations_summary()


@router.get("/alerts", response_model=List[AlertResponse])
def get_alerts(
    active_only: bool = True,
    alert_repo: AlertRepository = Depends(get_alert_repository)
):
    """
    Récupère les alertes
    """
    return alert_repo.get_all(active_only=active_only)


@router.post("/alerts/{alert_id}/resolve")
def resolve_alert(
    alert_id: int,
    alert_repo: AlertRepository = Depends(get_alert_repository)
):
    """
    Marquer une alerte comme résolue
    """
    alert = alert_repo.resolve_alert(alert_id)
    if not alert:
        return {"message": "Alert not found"}
    
    return {"message": "Alert resolved successfully"}