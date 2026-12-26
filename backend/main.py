"""FastAPI backend for the 10-class Crop Disease Detection CNN."""

from contextlib import asynccontextmanager
from io import BytesIO
import json
import os
from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
from PIL import Image, UnidentifiedImageError

try:
    import tensorflow as tf

    keras_lib = tf.keras
    FRAMEWORK_LABEL = f"TensorFlow {tf.__version__} / Keras {tf.keras.__version__}"
except ModuleNotFoundError:
    os.environ.setdefault("KERAS_BACKEND", "torch")
    import keras
    import torch

    keras_lib = keras
    FRAMEWORK_LABEL = f"Keras {keras.__version__} (PyTorch {torch.__version__} backend)"

from disease_info import format_class_entry

BASE_DIR = Path(__file__).resolve().parent

MODEL_SPECS = {
    "custom_cnn_v2": {
        "name": "Custom CNN v2 (38 Classes)",
        "model_path": BASE_DIR / "custom_cnn_v2_best.keras",
        "classes_path": BASE_DIR / "custom_cnn_v2_class_names.json",
    },
}
DEFAULT_MODEL_ID = "custom_cnn_v2"

IMAGE_SIZE = (224, 224)
DEFAULT_THRESHOLD = 0.75

state: dict = {
    "models": {},
    "class_names": {},
}


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load the Custom CNN v2 Keras model and class names once at startup."""
    for model_id, spec in MODEL_SPECS.items():
        model_path = spec["model_path"]
        classes_path = spec["classes_path"]
        if model_path.exists() and classes_path.exists():
            with classes_path.open("r", encoding="utf-8") as f:
                state["class_names"][model_id] = json.load(f)
            state["models"][model_id] = keras_lib.models.load_model(model_path, compile=False)

    if DEFAULT_MODEL_ID not in state["models"]:
        raise RuntimeError(f"Primary model '{DEFAULT_MODEL_ID}' could not be loaded.")

    yield
    state["models"].clear()
    state["class_names"].clear()


app = FastAPI(
    title="LeafGuard Crop Disease API",
    description="10-class CNN inference API for Apple, Potato, and Tomato leaf diseases.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:4173",
        "http://127.0.0.1:4173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def run_inference(image_bytes: bytes, threshold: float, model_id: str = DEFAULT_MODEL_ID) -> dict:
    """Preprocess an image and predict across the 38 crop disease classes."""
    model = state["models"].get(model_id)
    class_names = state["class_names"].get(model_id, [])
    if model is None or not class_names:
        raise HTTPException(status_code=404, detail=f"Model '{model_id}' is not loaded.")

    try:
        with Image.open(BytesIO(image_bytes)) as raw_img:
            width, height = raw_img.size
            img = raw_img.convert("RGB").resize(IMAGE_SIZE)
    except UnidentifiedImageError as exc:
        raise HTTPException(
            status_code=400,
            detail="Unsupported or corrupted image file. Please upload a PNG, JPG, or WEBP leaf photo.",
        ) from exc

    batch = np.expand_dims(np.array(img, dtype=np.float32), axis=0)
    probs = np.asarray(keras_lib.ops.convert_to_numpy(model(batch, training=False)))[0]

    idx = int(np.argmax(probs))
    confidence = float(probs[idx])
    top_label = class_names[idx]

    ranked = sorted(
        (
            format_class_entry(name, float(prob))
            for name, prob in zip(class_names, probs)
        ),
        key=lambda item: item["confidence"],
        reverse=True,
    )

    top_entry = format_class_entry(top_label, confidence)
    return {
        "model_id": model_id,
        "model_name": MODEL_SPECS[model_id]["name"],
        "label": top_label,
        "confidence": confidence,
        "threshold": threshold,
        "is_confident": confidence >= threshold,
        "image_dimensions": {"width": width, "height": height},
        "prediction": top_entry,
        "predictions": ranked,
    }


@app.get("/api/health")
async def health_check():
    """Return service readiness and loaded model status."""
    default_classes = state["class_names"].get(DEFAULT_MODEL_ID, [])
    return {
        "status": "ok",
        "model_loaded": DEFAULT_MODEL_ID in state["models"],
        "active_model": DEFAULT_MODEL_ID,
        "num_classes": len(default_classes),
        "input_size": list(IMAGE_SIZE),
        "default_threshold": DEFAULT_THRESHOLD,
    }


@app.get("/api/classes")
async def list_classes(model_id: str = DEFAULT_MODEL_ID):
    """Return all supported classes with clinical metadata."""
    class_names = state["class_names"].get(model_id, [])
    if not class_names:
        raise HTTPException(status_code=404, detail=f"Model '{model_id}' not found.")
    return {
        "model_id": model_id,
        "classes": [format_class_entry(name) for name in class_names],
    }


@app.get("/api/model-info")
async def model_info():
    """Return CNN architecture and training metadata for inspection."""
    default_classes = state["class_names"].get(DEFAULT_MODEL_ID, [])
    return {
        "architecture": "Custom CNN v2",
        "framework": FRAMEWORK_LABEL,
        "input_shape": [224, 224, 3],
        "num_classes": len(default_classes),
        "default_threshold": DEFAULT_THRESHOLD,
        "layers": [
            {"name": "InputLayer", "details": "224 × 224 × 3 RGB image"},
            {"name": "Data Augmentation", "details": "Random flip, rotation, and zoom"},
            {"name": "Rescaling", "details": "Normalize pixel values by 1/255"},
            {"name": "Conv2D Blocks + BatchNorm", "details": "Multi-stage 3×3 convolutional feature extractors"},
            {"name": "GlobalAveragePooling2D", "details": "Spatial feature aggregation"},
            {"name": "Dense + Dropout", "details": "Classification head with regularization"},
            {"name": "Dense (Output)", "details": f"{len(default_classes)} classes (Softmax)"},
        ],
        "optimizer": "Adam",
        "loss": "Categorical / Sparse Categorical Crossentropy",
    }


@app.post("/api/predict")
async def predict(
    file: Annotated[UploadFile, File(...)],
    threshold: Annotated[float, Form()] = DEFAULT_THRESHOLD,
    model_id: Annotated[str, Form()] = DEFAULT_MODEL_ID,
):
    """Run disease classification on an uploaded leaf image."""
    if not 0.1 <= threshold <= 0.99:
        raise HTTPException(
            status_code=422,
            detail="Threshold must be between 0.10 and 0.99.",
        )

    image_bytes = await file.read()
    if not image_bytes:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    return run_inference(image_bytes, threshold, model_id=model_id)

