"""
Service de prise de décision pour recommandations et alertes
"""
from typing import Optional, Tuple
from models.sensor import SensorData
from models.recommendation import Recommendation, Alert
from repositories import RecommendationRepository, AlertRepository

class DecisionService:
    def __init__(self, 
                 recommendation_repo: RecommendationRepository,
                 alert_repo: AlertRepository):
        self.recommendation_repo = recommendation_repo
        self.alert_repo = alert_repo
    
    def analyze_sensor_data(self, sensor_data: SensorData) -> Tuple[Optional[Recommendation], Optional[Alert]]:
        """
        Analyse les données des capteurs et génère des décisions
        """
        recommendation = None
        alert = None
        
        # Règles d'irrigation
        if sensor_data.soil_moisture < 20:
            recommendation = Recommendation(
                type="irrigation_critical",
                message="Irrigation urgente nécessaire : sol extrêmement sec",
                confidence=0.95
            )
            alert = Alert(
                level="critical",
                message="Niveau d'humidité du sol critique"
            )
        elif sensor_data.soil_moisture < 30:
            recommendation = Recommendation(
                type="irrigation",
                message="Irrigation recommandée : sol trop sec",
                confidence=0.8
            )
        
        # Règles de température
        if sensor_data.temperature > 40:
            alert = Alert(
                level="critical",
                message="Température extrêmement élevée détectée"
            )
        elif sensor_data.temperature > 35:
            if not alert:  # Ne pas écraser une alerte critique
                alert = Alert(
                    level="warning",
                    message="Température élevée détectée"
                )
        
        # Règles d'humidité
        if sensor_data.humidity > 90:
            recommendation = Recommendation(
                type="ventilation",
                message="Humidité élevée : ventilation recommandée",
                confidence=0.7
            )
        elif sensor_data.humidity < 20:
            recommendation = Recommendation(
                type="humidification",
                message="Air trop sec : humidification recommandée",
                confidence=0.6
            )
        
        # Enregistrer les décisions
        if recommendation:
            self.recommendation_repo.create(recommendation)
        
        if alert:
            self.alert_repo.create(alert)
        
        return recommendation, alert
    
    def get_recommendations_summary(self) -> Dict[str, Any]:
        """
        Récupère un résumé des recommandations
        """
        recommendations = self.recommendation_repo.get_all(limit=50)
        
        by_type = {}
        for rec in recommendations:
            if rec.type not in by_type:
                by_type[rec.type] = []
            by_type[rec.type].append({
                "message": rec.message,
                "confidence": rec.confidence,
                "timestamp": rec.timestamp.isoformat()
            })
        
        return {
            "total": len(recommendations),
            "by_type": by_type,
            "latest": recommendations[0] if recommendations else None
        }