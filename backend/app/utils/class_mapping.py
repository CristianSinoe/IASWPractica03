from __future__ import annotations

import json
from pathlib import Path
from typing import Dict


def slug_to_display_name(slug: str) -> str:
    return slug.replace("-", " ").title()


def build_index_to_class(class_indices: Dict[str, int]) -> Dict[int, str]:
    return {index: class_name for class_name, index in class_indices.items()}


def save_class_indices(class_indices: Dict[str, int], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(class_indices, file, indent=2, sort_keys=True)


def load_class_indices(input_path: Path) -> Dict[str, int]:
    with input_path.open("r", encoding="utf-8") as file:
        return json.load(file)
