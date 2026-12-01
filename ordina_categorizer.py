import os
import shutil
from pathlib import Path
from typing import Iterable, Mapping, Optional

import cv2
import numpy as np
import rawpy
import tensorflow as tf


CATEGORIES = {
    "Animals": ["cat", "dog", "bird", "turtle", "fish", "horse", "cow", "sheep", "pig"],
    "Vehicles": ["car", "truck", "bus", "motorcycle", "bicycle", "train", "airplane", "boat"],
    "Flower": ["flower", "rose", "tulip", "daisy", "sunflower", "orchid", "lily"],
    "Architecture": ["building", "church", "castle", "skyscraper", "bridge", "monument"],
}

INPUT_FOLDER = "images"
OUTPUT_FOLDER = "categorized"

class OrdinaCategorizer:
    RAW_EXTENSIONS = (
        ".3fr",
        ".ari",
        ".arw",
        ".bay",
        ".cap",
        ".cr2",
        ".cr3",
        ".crw",
        ".dcs",
        ".dcr",
        ".dng",
        ".drf",
        ".eip",
        ".erf",
        ".fff",
        ".gpr",
        ".iiq",
        ".k25",
        ".kdc",
        ".mdc",
        ".mef",
        ".mos",
        ".mrw",
        ".nef",
        ".nrw",
        ".obm",
        ".orf",
        ".pef",
        ".ptx",
        ".pxn",
        ".r3d",
        ".raf",
        ".raw",
        ".rwl",
        ".rw2",
        ".rwz",
        ".sr2",
        ".srf",
        ".srw",
        ".x3f",
    )
    IMAGE_EXTENSIONS = (
        ".jpg",
        ".jpeg",
        ".png",
        ".bmp",
        ".webp",
        ".tiff",
        ".gif",
    ) + RAW_EXTENSIONS

    def __init__(
        self,
        input_folder: os.PathLike | str,
        output_folder: os.PathLike | str,
        categories: Optional[Mapping[str, Iterable[str]]] = None,
    ):
        self.CATEGORIES = self._normalize_categories(categories or CATEGORIES)
        self.INPUT_FOLDER = os.fspath(input_folder)
        self.OUTPUT_FOLDER = os.fspath(output_folder)
        self.model = None

    @staticmethod
    def _normalize_categories(
        categories: Mapping[str, Iterable[str]],
    ) -> dict[str, list[str]]:
        normalized = {}
        for category, keywords in categories.items():
            if not isinstance(category, str) or not category.strip():
                continue

            cleaned_keywords = [
                str(keyword).strip().lower()
                for keyword in keywords
                if keyword is not None and str(keyword).strip()
            ]
            if cleaned_keywords:
                normalized[category.strip()] = cleaned_keywords
        return normalized

    def _load_model(self):
        if self.model is None:
            self.model = tf.keras.applications.MobileNetV2(
                weights="imagenet",
                include_top=True,
            )
        return self.model

    def analyze_image(self, image_path):
        image_path = os.fsdecode(os.fspath(image_path))
        if Path(image_path).suffix.lower() in self.RAW_EXTENSIONS:
            try:
                with rawpy.imread(image_path) as raw_image:
                    image = raw_image.postprocess()
            except rawpy.LibRawError:
                return None
        else:
            image = cv2.imread(image_path)
            if image is None:
                return None
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        image = cv2.resize(image, (224, 224))
        image = np.expand_dims(image, axis=0)
        image = tf.keras.applications.mobilenet_v2.preprocess_input(
            image.astype(np.float32)
        )

        predictions = self._load_model().predict(image, verbose=0)

        decoded = tf.keras.applications.mobilenet_v2.decode_predictions(
            predictions, top=5
        )

        return [
            (name.replace("_", " "), float(score))
            for _, name, score in decoded[0]
        ]

    def determine_category(self, predictions):
        if not predictions:
            return "Uncategorized", "Unknown", 0.0

        for label, confidence in predictions:
            normalized_label = label.lower()
            for category, keywords in self.CATEGORIES.items():
                if any(keyword in normalized_label for keyword in keywords):
                    return category, label, confidence

        return "Uncategorized", predictions[0][0], predictions[0][1]

    def _iter_image_results(self, input_path):
        for path in sorted(input_path.iterdir(), key=lambda item: item.name.lower()):
            if not path.is_file() or not path.name.lower().endswith(
                self.IMAGE_EXTENSIONS
            ):
                continue

            predictions = self.analyze_image(path)

            if predictions is None:
                print(f"{path.name} -> Skipped (could not read image)")
                continue

            category, label, confidence = self.determine_category(predictions)
            yield path, (path.name, category, label, confidence)

    def analyze_images(self):
        input_path = Path(self.INPUT_FOLDER)
        if not input_path.is_dir():
            raise NotADirectoryError(
                f"Input folder does not exist or is not a directory: {input_path}"
            )

        return [
            result for _, result in self._iter_image_results(input_path)
        ]

    def categorize_images(self):
        input_path = Path(self.INPUT_FOLDER)
        output_path = Path(self.OUTPUT_FOLDER)
        if not input_path.is_dir():
            raise NotADirectoryError(
                f"Input folder does not exist or is not a directory: {input_path}"
            )

        output_path.mkdir(parents=True, exist_ok=True)
        results = []

        for path, result in self._iter_image_results(input_path):
            _, category, label, confidence = result
            destination = output_path / category
            destination.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, destination / path.name)
            results.append(result)

            print(
                f"{path.name} -> {category} "
                f"({label}, {confidence:.2%})"
            )

        return results


_categorizer = None


def _get_default_categorizer():
    global _categorizer
    if _categorizer is None:
        _categorizer = OrdinaCategorizer(
            INPUT_FOLDER,
            OUTPUT_FOLDER,
            CATEGORIES,
        )
    return _categorizer


def analyze_image(image_path):
    return _get_default_categorizer().analyze_image(image_path)


def determine_category(predictions):
    return _get_default_categorizer().determine_category(predictions)


def categorize_images():
    return _get_default_categorizer().categorize_images()