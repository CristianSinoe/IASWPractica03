from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import cv2
import numpy as np


ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
ALLOWED_CONTENT_TYPES = {
    "image/jpeg",
    "image/jpg",
    "image/png",
    "image/bmp",
    "image/webp",
}


class ImagePreprocessingError(ValueError):
    """Raised when an image cannot be validated or preprocessed."""


@dataclass(frozen=True)
class ImagePreprocessor:
    image_size: int

    def validate_upload(self, filename: str | None, content_type: str | None, payload: bytes) -> None:
        if not payload:
            raise ImagePreprocessingError("The uploaded file is empty.")

        if content_type and content_type.lower() not in ALLOWED_CONTENT_TYPES:
            raise ImagePreprocessingError("Unsupported content type. Please upload an image.")

        if filename:
            extension = Path(filename).suffix.lower()
            if extension and extension not in ALLOWED_EXTENSIONS:
                raise ImagePreprocessingError("Unsupported image extension.")

    def preprocess_bytes(self, payload: bytes) -> np.ndarray:
        if not payload:
            raise ImagePreprocessingError("Empty image payload.")

        image_array = np.frombuffer(payload, dtype=np.uint8)
        image = cv2.imdecode(image_array, cv2.IMREAD_UNCHANGED)
        if image is None:
            raise ImagePreprocessingError("The uploaded file is not a valid image or is corrupted.")

        return self._prepare_image(image)

    def preprocess_file(self, image_path: Path) -> np.ndarray:
        if image_path.name.startswith("."):
            raise ImagePreprocessingError(f"Hidden files are not supported: {image_path.name}")

        if image_path.suffix.lower() not in ALLOWED_EXTENSIONS:
            raise ImagePreprocessingError(f"Unsupported file extension: {image_path.suffix}")

        image = cv2.imread(str(image_path), cv2.IMREAD_UNCHANGED)
        if image is None:
            raise ImagePreprocessingError(f"Could not read image: {image_path}")

        return self._prepare_image(image)

    def _prepare_image(self, image: np.ndarray) -> np.ndarray:
        if image.ndim == 2:
            image = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
        elif image.ndim == 3 and image.shape[2] == 4:
            image = cv2.cvtColor(image, cv2.COLOR_BGRA2RGB)
        elif image.ndim == 3 and image.shape[2] == 3:
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        else:
            raise ImagePreprocessingError("Unsupported image format.")

        image = cv2.resize(
            image,
            (self.image_size, self.image_size),
            interpolation=cv2.INTER_AREA,
        )
        image = image.astype(np.float32) / 255.0
        return image
