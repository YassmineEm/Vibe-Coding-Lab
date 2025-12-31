"""
Répertoire pour les recommandations et alertes
"""
from sqlalchemy.orm import Session
from typing import List, Optional
from models.recommendation import Recommendation, Alert

class RecommendationRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, recommendation: Recommendation) -> Recommendation:
        self.db.add(recommendation)
        self.db.commit()
        self.db.refresh(recommendation)
        return recommendation
    
    def get_all(self, limit: int = 100) -> List[Recommendation]:
        return self.db.query(Recommendation)\
            .order_by(Recommendation.timestamp.desc())\
            .limit(limit)\
            .all()
    
    def get_by_type(self, type: str) -> List[Recommendation]:
        return self.db.query(Recommendation)\
            .filter(Recommendation.type == type)\
            .order_by(Recommendation.timestamp.desc())\
            .all()


class AlertRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, alert: Alert) -> Alert:
        self.db.add(alert)
        self.db.commit()
        self.db.refresh(alert)
        return alert
    
    def get_all(self, active_only: bool = True) -> List[Alert]:
        query = self.db.query(Alert)
        if active_only:
            query = query.filter(Alert.is_active == 1)
        return query.order_by(Alert.timestamp.desc()).all()
    
    def get_by_level(self, level: str) -> List[Alert]:
        return self.db.query(Alert)\
            .filter(Alert.level == level, Alert.is_active == 1)\
            .order_by(Alert.timestamp.desc())\
            .all()
    
    def resolve_alert(self, alert_id: int) -> Optional[Alert]:
        alert = self.db.query(Alert).filter(Alert.id == alert_id).first()
        if alert:
            alert.is_active = 0
            self.db.commit()
            self.db.refresh(alert)
        return alert