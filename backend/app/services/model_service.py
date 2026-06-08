from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict

from app.utils.class_mapping import build_index_to_class, load_class_indices


class ModelNotAvailableError(FileNotFoundError):
    """Raised when the trained model artifacts are not available."""


@dataclass(frozen=True)
class LoadedModelArtifacts:
    model: Any
    class_indices: Dict[str, int]
    index_to_class: Dict[int, str]


def _validate_artifact_paths(model_path: Path, class_indices_path: Path) -> None:
    missing_paths = [
        str(path)
        for path in (model_path, class_indices_path)
        if not path.exists()
    ]
    if missing_paths:
        missing_text = ", ".join(missing_paths)
        raise ModelNotAvailableError(
            f"Model artifacts not found: {missing_text}. Train the model before predicting."
        )


@lru_cache(maxsize=1)
def load_model_artifacts(model_path: str, class_indices_path: str) -> LoadedModelArtifacts:
    import tensorflow as tf

    model_file = Path(model_path)
    mapping_file = Path(class_indices_path)
    _validate_artifact_paths(model_file, mapping_file)

    model = tf.keras.models.load_model(model_file)
    class_indices = load_class_indices(mapping_file)
    index_to_class = build_index_to_class(class_indices)
    return LoadedModelArtifacts(
        model=model,
        class_indices=class_indices,
        index_to_class=index_to_class,
    )


def clear_model_cache() -> None:
    load_model_artifacts.cache_clear()
