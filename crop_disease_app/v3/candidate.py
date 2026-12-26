"""Prepare a separate V3 candidate in memory. No training or checkpoint writes."""
from gpu_predict import BACKEND, CropDiseasePredictor, keras, torch
from .audit import digest


def build_candidate():
    model = keras.models.load_model(BACKEND / "custom_cnn_v2_best.keras", compile=False)
    model.name = "custom_cnn_v3_candidate"
    conv = [layer for layer in model.layers if isinstance(layer, keras.layers.Conv2D)]
    if len(conv) != 8 or model.output_shape[-1] != 38:
        raise ValueError("Unexpected V2 architecture")
    for layer in model.layers:
        layer.trainable = layer in conv[-2:] or isinstance(layer, keras.layers.Dense)
    model.to("cuda")
    model.compile(optimizer=keras.optimizers.Adam(learning_rate=1e-5),
                  loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    return model


if __name__ == "__main__":
    checkpoint = BACKEND / "custom_cnn_v2_best.keras"
    before = digest(checkpoint)
    reference = CropDiseasePredictor().model
    candidate = build_candidate()
    if {p.data_ptr() for p in reference.parameters()} & {p.data_ptr() for p in candidate.parameters()}:
        raise RuntimeError("Shared weights")
    x = torch.rand(2, 224, 224, 3, device="cuda") * 255
    with torch.no_grad():
        torch.testing.assert_close(reference(x, training=False), candidate(x, training=False))
    if before != digest(checkpoint):
        raise RuntimeError("Checkpoint changed")
    print("Independent weights, matching outputs, unchanged checkpoint")
    print([layer.name for layer in candidate.layers if layer.trainable_weights])
