from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List

import numpy as np
import tensorflow as tf
from sklearn.model_selection import train_test_split

from app.services.image_preprocessing_service import (
    ALLOWED_EXTENSIONS,
    ImagePreprocessingError,
    ImagePreprocessor,
)
from app.utils.class_mapping import build_index_to_class


AUTOTUNE = tf.data.AUTOTUNE


@dataclass(frozen=True)
class DatasetMetadata:
    class_indices: Dict[str, int]
    index_to_class: Dict[int, str]
    total_classes: int
    total_images: int


@dataclass(frozen=True)
class DatasetSplits:
    train_dataset: tf.data.Dataset
    validation_dataset: tf.data.Dataset
    metadata: DatasetMetadata


def scan_dataset(dataset_dir: Path) -> tuple[list[Path], list[int], DatasetMetadata]:
    if not dataset_dir.exists():
        raise FileNotFoundError(f"Dataset directory not found: {dataset_dir}")

    class_directories = sorted(
        path for path in dataset_dir.iterdir() if path.is_dir() and not path.name.startswith(".")
    )
    if not class_directories:
        raise ValueError(f"No class directories found in dataset path: {dataset_dir}")

    class_indices = {directory.name: index for index, directory in enumerate(class_directories)}
    image_paths: List[Path] = []
    labels: List[int] = []

    for directory in class_directories:
        label = class_indices[directory.name]
        for image_path in sorted(directory.iterdir()):
            if image_path.name.startswith("."):
                continue
            if image_path.suffix.lower() not in ALLOWED_EXTENSIONS:
                continue
            image_paths.append(image_path)
            labels.append(label)

    metadata = DatasetMetadata(
        class_indices=class_indices,
        index_to_class=build_index_to_class(class_indices),
        total_classes=len(class_indices),
        total_images=len(image_paths),
    )
    return image_paths, labels, metadata


def _build_tf_dataset(
    image_paths: list[Path],
    labels: list[int],
    image_preprocessor: ImagePreprocessor,
    batch_size: int,
    training: bool,
) -> tf.data.Dataset:
    path_strings = [str(path) for path in image_paths]
    label_array = np.array(labels, dtype=np.int32)

    dataset = tf.data.Dataset.from_tensor_slices((path_strings, label_array))
    if training:
        dataset = dataset.shuffle(buffer_size=len(path_strings), reshuffle_each_iteration=True)

    def preprocess(path_tensor, label_tensor):
        def _load_image(path_value: bytes) -> np.ndarray:
            path = Path(path_value.decode("utf-8"))
            try:
                image = image_preprocessor.preprocess_file(path)
            except ImagePreprocessingError as error:
                raise ValueError(str(error)) from error
            return image.astype(np.float32)

        image_tensor = tf.numpy_function(_load_image, [path_tensor], tf.float32)
        image_tensor.set_shape(
            (image_preprocessor.image_size, image_preprocessor.image_size, 3)
        )
        return image_tensor, label_tensor

    dataset = dataset.map(preprocess, num_parallel_calls=AUTOTUNE)
    dataset = dataset.batch(batch_size).prefetch(AUTOTUNE)
    return dataset


def create_dataset_splits(
    dataset_dir: Path,
    image_size: int,
    batch_size: int,
    validation_split: float,
    random_seed: int,
) -> DatasetSplits:
    image_paths, labels, metadata = scan_dataset(dataset_dir)
    if not image_paths:
        raise ValueError(f"No valid image files were found in {dataset_dir}")

    train_paths, validation_paths, train_labels, validation_labels = train_test_split(
        image_paths,
        labels,
        test_size=validation_split,
        random_state=random_seed,
        stratify=labels,
    )

    image_preprocessor = ImagePreprocessor(image_size=image_size)
    train_dataset = _build_tf_dataset(
        train_paths,
        train_labels,
        image_preprocessor,
        batch_size,
        training=True,
    )
    validation_dataset = _build_tf_dataset(
        validation_paths,
        validation_labels,
        image_preprocessor,
        batch_size,
        training=False,
    )

    return DatasetSplits(
        train_dataset=train_dataset,
        validation_dataset=validation_dataset,
        metadata=metadata,
    )
