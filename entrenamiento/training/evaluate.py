from __future__ import annotations

from app.core.config import settings
from app.services.model_service import load_model_artifacts
from entrenamiento.training.dataset_loader import create_dataset_splits


def main() -> None:
    artifacts = load_model_artifacts(
        str(settings.model_path),
        str(settings.class_indices_path),
    )
    dataset_splits = create_dataset_splits(
        dataset_dir=settings.dataset_dir,
        image_size=settings.image_size,
        batch_size=settings.batch_size,
        validation_split=settings.validation_split,
        random_seed=settings.random_seed,
    )

    loss, accuracy = artifacts.model.evaluate(
        dataset_splits.validation_dataset,
        verbose=1,
    )
    print(f"Validation loss: {loss:.4f}")
    print(f"Validation accuracy: {accuracy:.4f}")
    print("Class-level reports can be added here in the future.")


if __name__ == "__main__":
    main()
