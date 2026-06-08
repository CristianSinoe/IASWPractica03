from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Tuple


def _parse_cors_origins(raw_value: str) -> Tuple[str, ...]:
    return tuple(
        origin.strip()
        for origin in raw_value.split(",")
        if origin.strip()
    )


@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "Premier League Crest Classifier")
    app_version: str = os.getenv("APP_VERSION", "1.0.0")
    api_prefix: str = os.getenv("API_PREFIX", "/api")

    base_dir: Path = Path(__file__).resolve().parents[2]
    dataset_dir: Path = Path(
        os.getenv("DATASET_DIR", str(base_dir.parent / "entrenamiento" / "dataset"))
    ).resolve()
    model_dir: Path = Path(
        os.getenv("MODEL_DIR", str(base_dir.parent / "entrenamiento" / "models"))
    ).resolve()
    model_path: Path = Path(
        os.getenv("MODEL_PATH", str(model_dir / "premier_league_cnn.keras"))
    ).resolve()
    class_indices_path: Path = Path(
        os.getenv("CLASS_INDICES_PATH", str(model_dir / "class_indices.json"))
    ).resolve()

    image_size: int = int(os.getenv("IMAGE_SIZE", "128"))
    batch_size: int = int(os.getenv("BATCH_SIZE", "32"))
    epochs: int = int(os.getenv("EPOCHS", "15"))
    validation_split: float = float(os.getenv("VALIDATION_SPLIT", "0.2"))
    random_seed: int = int(os.getenv("RANDOM_SEED", "42"))
    top_k: int = int(os.getenv("TOP_K", "3"))
    learning_rate: float = float(os.getenv("LEARNING_RATE", "0.001"))
    cors_origins: Tuple[str, ...] = _parse_cors_origins(
        os.getenv(
            "CORS_ORIGINS",
            "http://localhost:5173",
        )
    )


settings = Settings()
