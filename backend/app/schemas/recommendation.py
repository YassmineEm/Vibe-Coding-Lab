"""
Schémas Pydantic pour les recommandations et alertes
"""
from pydantic import BaseModel
from datetime import datetime
from typing import Dict, Any, List, Optional

class RecommendationBase(BaseModel):
    type: str
    message: str
    confidence: float = Field(..., ge=0, le=1)

class RecommendationResponse(RecommendationBase):
    id: int
    timestamp: datetime
    
    class Config:
        from_attributes = True

class AlertBase(BaseModel):
    level: str
    message: str

class AlertResponse(AlertBase):
    id: int
    timestamp: datetime
    is_active: bool
    
    class Config:
        from_attributes = True

class RecommendationTypeSummary(BaseModel):
    type: str
    count: int
    latest_message: Optional[str]
    avg_confidence: float

class RecommendationSummary(BaseModel):
    total: int
    by_type: Dict[str, List[Dict[str, Any]]]
    latest: Optional[RecommendationResponse]