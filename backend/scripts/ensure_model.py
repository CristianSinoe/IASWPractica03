from __future__ import annotations

from app.core.config import settings
from entrenamiento.training.train import main as train_model


def main() -> None:
    model_exists = settings.model_path.exists()
    mapping_exists = settings.class_indices_path.exists()

    if model_exists and mapping_exists:
        print(f"Using existing model artifacts from {settings.model_dir}")
        return

    print("Model artifacts not found. Starting one-time training...")
    train_model()


if __name__ == "__main__":
    main()
