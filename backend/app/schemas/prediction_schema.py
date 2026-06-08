from __future__ import annotations

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str = Field(examples=["ok"])
    message: str = Field(examples=["Backend funcionando correctamente"])


class TopPrediction(BaseModel):
    team: str
    confidence: float


class PredictionResponse(BaseModel):
    predicted_class: str
    team_name: str
    confidence: float
    confidence_percentage: str
    top_predictions: list[TopPrediction]
