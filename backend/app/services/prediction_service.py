from __future__ import annotations

from typing import Dict, List

import numpy as np

from app.schemas.prediction_schema import PredictionResponse, TopPrediction
from app.utils.class_mapping import slug_to_display_name


class PredictionService:
    def __init__(self, top_k: int) -> None:
        self.top_k = top_k

    def predict(
        self,
        image_array: np.ndarray,
        model,
        index_to_class: Dict[int, str],
    ) -> PredictionResponse:
        batched_image = np.expand_dims(image_array, axis=0)
        probabilities = model.predict(batched_image, verbose=0)[0]

        predicted_index = int(np.argmax(probabilities))
        predicted_class = index_to_class[predicted_index]
        confidence = float(probabilities[predicted_index])

        top_indices = np.argsort(probabilities)[::-1][: self.top_k]
        top_predictions: List[TopPrediction] = [
            TopPrediction(
                team=slug_to_display_name(index_to_class[int(index)]),
                confidence=float(probabilities[int(index)]),
            )
            for index in top_indices
        ]

        return PredictionResponse(
            predicted_class=predicted_class,
            team_name=slug_to_display_name(predicted_class),
            confidence=confidence,
            confidence_percentage=f"{confidence * 100:.2f}%",
            top_predictions=top_predictions,
        )
