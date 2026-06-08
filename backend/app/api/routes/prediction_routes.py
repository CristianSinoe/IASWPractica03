from __future__ import annotations

from fastapi import APIRouter, File, HTTPException, UploadFile, status

from app.core.config import settings
from app.schemas.prediction_schema import PredictionResponse
from app.services.image_preprocessing_service import (
    ImagePreprocessingError,
    ImagePreprocessor,
)
from app.services.model_service import ModelNotAvailableError, load_model_artifacts
from app.services.prediction_service import PredictionService


router = APIRouter(tags=["prediction"])

image_preprocessor = ImagePreprocessor(image_size=settings.image_size)
prediction_service = PredictionService(top_k=settings.top_k)


@router.post("/predict", response_model=PredictionResponse)
async def predict(file: UploadFile = File(...)) -> PredictionResponse:
    payload = await file.read()

    try:
        image_preprocessor.validate_upload(file.filename, file.content_type, payload)
        image_array = image_preprocessor.preprocess_bytes(payload)
    except ImagePreprocessingError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error

    try:
        artifacts = load_model_artifacts(
            str(settings.model_path),
            str(settings.class_indices_path),
        )
    except ModelNotAvailableError as error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(error),
        ) from error
    except OSError as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="The model could not be loaded.",
        ) from error

    return prediction_service.predict(
        image_array=image_array,
        model=artifacts.model,
        index_to_class=artifacts.index_to_class,
    )
