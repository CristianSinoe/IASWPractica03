from __future__ import annotations

from pathlib import Path

import tensorflow as tf

from app.core.config import settings
from app.services.model_service import clear_model_cache
from app.utils.class_mapping import save_class_indices
from entrenamiento.training.cnn_model import build_cnn_model
from entrenamiento.training.dataset_loader import create_dataset_splits


def main() -> None:
    print("Loading dataset...")
    dataset_splits = create_dataset_splits(
        dataset_dir=settings.dataset_dir,
        image_size=settings.image_size,
        batch_size=settings.batch_size,
        validation_split=settings.validation_split,
        random_seed=settings.random_seed,
    )

    metadata = dataset_splits.metadata
    print(f"Dataset directory: {settings.dataset_dir}")
    print(f"Total valid images: {metadata.total_images}")
    print(f"Total classes: {metadata.total_classes}")
    print(f"Classes: {', '.join(metadata.class_indices.keys())}")

    print("Building CNN model...")
    model = build_cnn_model(
        image_size=settings.image_size,
        num_classes=metadata.total_classes,
        learning_rate=settings.learning_rate,
    )
    model.summary()

    settings.model_dir.mkdir(parents=True, exist_ok=True)
    callbacks = [
        tf.keras.callbacks.EarlyStopping(
            monitor="val_loss",
            patience=3,
            restore_best_weights=True,
        ),
        tf.keras.callbacks.ModelCheckpoint(
            filepath=str(settings.model_path),
            monitor="val_accuracy",
            save_best_only=True,
        ),
    ]

    print("Training model...")
    history = model.fit(
        dataset_splits.train_dataset,
        validation_data=dataset_splits.validation_dataset,
        epochs=settings.epochs,
        callbacks=callbacks,
    )

    print("Saving class mapping...")
    save_class_indices(metadata.class_indices, settings.class_indices_path)

    if not settings.model_path.exists():
        print("Saving final model checkpoint...")
        model.save(settings.model_path)

    clear_model_cache()

    final_train_accuracy = history.history["accuracy"][-1]
    final_val_accuracy = history.history["val_accuracy"][-1]
    final_train_loss = history.history["loss"][-1]
    final_val_loss = history.history["val_loss"][-1]

    print(f"Final training accuracy: {final_train_accuracy:.4f}")
    print(f"Final validation accuracy: {final_val_accuracy:.4f}")
    print(f"Final training loss: {final_train_loss:.4f}")
    print(f"Final validation loss: {final_val_loss:.4f}")
    print(f"Model saved to: {settings.model_path}")
    print(f"Class mapping saved to: {settings.class_indices_path}")


if __name__ == "__main__":
    main()
