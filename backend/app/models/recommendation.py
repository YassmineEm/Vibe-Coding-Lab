"""
Modèles de recommandations et alertes
"""
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from models import Base

class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(Integer, primary_key=True, index=True)
    type = Column(String(50), nullable=False)
    message = Column(String(500), nullable=False)
    confidence = Column(Float, default=0.0)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())


class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    level = Column(String(20), nullable=False)  # info/warning/critical
    message = Column(String(500), nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    is_active = Column(Integer, default=1)  # 1=active, 0=resolved
    
    def __repr__(self):
        return f"<Alert(level={self.level}, message={self.message})>"