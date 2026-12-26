import { useState } from "react";

const STAGE_DETAILS = [
  {
    type: "input",
    shape: "224 × 224 × 3",
    barPct: 100,
    role: "RGB Tensor Input",
    notes:
      "Uploaded leaf images are converted to 3-channel RGB and resized to 224×224 float32 pixels.",
    params: "batch_shape = [None, 224, 224, 3]",
  },
  {
    type: "input",
    shape: "224 × 224 × 3",
    barPct: 100,
    role: "Pixel Normalization",
    notes:
      "Rescales raw 0–255 RGB values into the [0, 1] range inside the model graph itself.",
    params: "scale = 1/255 (0.00392), offset = 0.0",
  },
  {
    type: "conv",
    shape: "112 × 112 × 32",
    barPct: 72,
    role: "Low-Level Edge & Color Filters",
    notes:
      "32 3×3 convolutional filters detect leaf margins, veins, and early color transitions, then 2×2 pooling halves spatial size.",
    params: "filters = 32, kernel = 3×3, padding = same, ReLU, MaxPool 2×2",
  },
  {
    type: "conv",
    shape: "56 × 56 × 64",
    barPct: 50,
    role: "Lesion & Texture Patterns",
    notes:
      "64 filters capture mid-level textures such as concentric blight rings, powdery spots, and orange rust pustules.",
    params: "filters = 64, kernel = 3×3, padding = same, ReLU, MaxPool 2×2",
  },
  {
    type: "conv",
    shape: "28 × 28 × 128",
    barPct: 32,
    role: "High-Level Pathology Signatures",
    notes:
      "128 deep filters encode crop-specific disease combinations before final spatial downsampling.",
    params: "filters = 128, kernel = 3×3, padding = same, ReLU, MaxPool 2×2",
  },
  {
    type: "dense",
    shape: "100,352",
    barPct: 82,
    role: "Spatial-to-Vector Projection",
    notes:
      "Unrolls the 28×28×128 3D feature volume into a 1D vector of 100,352 activations.",
    params: "28 × 28 × 128 = 100,352 features",
  },
  {
    type: "dense",
    shape: "128",
    barPct: 24,
    role: "Feature Classification & Regularization",
    notes:
      "Dense 128-unit ReLU layer combines extracted visual signatures; Dropout (30%) prevents overfitting during training.",
    params: "units = 128, activation = relu, dropout = 0.3",
  },
  {
    type: "output",
    shape: "10",
    barPct: 14,
    role: "10-Class Softmax Output",
    notes:
      "Produces calibrated probabilities summing to 100% across Apple (4), Potato (3), and Tomato (3) classes.",
    params: "units = 10, activation = softmax",
  },
];

const PIPELINE_SUMMARY = [
  { num: "01", title: "PIL Image Load", sub: "Convert to RGB & resize 224×224" },
  { num: "02", title: "Rescale 1/255", sub: "Normalize pixels to 0.0–1.0" },
  { num: "03", title: "3× Conv Blocks", sub: "32 → 64 → 128 ReLU filters" },
  { num: "04", title: "Dense + Dropout", sub: "128 units + 0.3 regularization" },
  { num: "05", title: "Softmax Top-1", sub: "10 crop & disease probabilities" },
];

export default function ModelArchitecture({ modelInfo }) {
  const layers = modelInfo?.layers ?? [];
  const [selectedIndex, setSelectedIndex] = useState(2);

  const selectedLayer = layers[selectedIndex];
  const selectedMeta = STAGE_DETAILS[selectedIndex] ?? STAGE_DETAILS[0];

  return (
    <section className="studio-deck">
      <div className="container">
        <div className="flow-strip">
          {PIPELINE_SUMMARY.map((step) => (
            <div key={step.num} className="flow-step">
              <span className="flow-step-num mono">{step.num}</span>
              <span className="flow-step-title">{step.title}</span>
              <span className="flow-step-sub">{step.sub}</span>
            </div>
          ))}
        </div>

        <div className="arch-split">
          <section className="card">
            <div className="card-top">
              <h2 className="card-heading">Interactive Layer Pipeline</h2>
              <span className="soft-chip">Click any stage to inspect</span>
            </div>

            <div className="layer-table">
              {layers.map((layer, index) => {
                const meta = STAGE_DETAILS[index] ?? STAGE_DETAILS[0];
                const isActive = index === selectedIndex;
                return (
                  <button
                    key={`${layer.name}-${index}`}
                    type="button"
                    className={`layer-btn ${isActive ? "active" : ""}`}
                    onClick={() => setSelectedIndex(index)}
                  >
                    <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
                      <span className={`layer-badge mono ${meta.type}`}>
                        0{index + 1}
                      </span>
                      <div>
                        <div style={{ fontWeight: 600, fontSize: "0.91rem", color: "var(--espresso)" }}>
                          {layer.name}
                        </div>
                        <div style={{ fontSize: "0.8rem", color: "var(--walnut)" }}>
                          {layer.details}
                        </div>
                      </div>
                    </div>

                    <div className="tensor-visual">
                      <div className="tensor-bar-wrap" aria-hidden="true">
                        <div
                          className="tensor-bar-fill"
                          style={{ width: `${meta.barPct}%` }}
                        />
                      </div>
                      <span className="mono" style={{ fontSize: "0.75rem", color: "var(--umber)", minWidth: 96, textAlign: "right" }}>
                        {meta.shape}
                      </span>
                    </div>
                  </button>
                );
              })}
            </div>
          </section>

          <section className="card monograph-sticky">
            <div className="card-top">
              <h2 className="card-heading">Stage Inspector</h2>
              <span className="soft-chip mono">Stage 0{selectedIndex + 1}</span>
            </div>

            <div className="inspector-box">
              <div style={{ fontSize: "0.78rem", fontWeight: 600, color: "var(--leaf-deep)" }}>
                {selectedMeta.role}
              </div>
              <h3 style={{ fontSize: "1.12rem", color: "var(--espresso)", marginTop: 4 }}>
                {selectedLayer?.name ?? "Layer"}
              </h3>
              <p style={{ fontSize: "0.84rem", color: "var(--walnut)", marginTop: 8 }}>
                {selectedMeta.notes}
              </p>
              <div
                className="mono"
                style={{
                  marginTop: 12,
                  padding: "8px 10px",
                  borderRadius: 8,
                  background: "var(--ivory)",
                  border: "1px solid var(--rule)",
                  fontSize: "0.74rem",
                  color: "var(--espresso)",
                }}
              >
                {selectedMeta.params}
              </div>
            </div>

            <h3 style={{ fontSize: "0.95rem", color: "var(--espresso)", marginBottom: 8 }}>
              Training & Runtime Specs
            </h3>

            <div>
              <div className="spec-line">
                <span style={{ color: "var(--umber)" }}>Architecture</span>
                <strong style={{ color: "var(--espresso)" }}>
                  {modelInfo?.architecture ?? "Sequential CNN"}
                </strong>
              </div>
              <div className="spec-line">
                <span style={{ color: "var(--umber)" }}>Runtime</span>
                <strong style={{ color: "var(--espresso)", textAlign: "right" }}>
                  {modelInfo?.framework ?? "Keras 3.15.1"}
                </strong>
              </div>
              <div className="spec-line">
                <span style={{ color: "var(--umber)" }}>Input Tensor</span>
                <strong className="mono" style={{ color: "var(--espresso)" }}>
                  {(modelInfo?.input_shape ?? [224, 224, 3]).join(" × ")}
                </strong>
              </div>
              <div className="spec-line">
                <span style={{ color: "var(--umber)" }}>Output Classes</span>
                <strong style={{ color: "var(--espresso)" }}>
                  {modelInfo?.num_classes ?? 10} Softmax
                </strong>
              </div>
              <div className="spec-line">
                <span style={{ color: "var(--umber)" }}>Optimizer</span>
                <strong style={{ color: "var(--espresso)" }}>
                  {modelInfo?.optimizer ?? "Adam (lr=0.001)"}
                </strong>
              </div>
              <div className="spec-line" style={{ borderBottom: 0 }}>
                <span style={{ color: "var(--umber)" }}>Loss Function</span>
                <strong style={{ color: "var(--espresso)", textAlign: "right" }}>
                  {modelInfo?.loss ?? "Sparse Categorical Crossentropy"}
                </strong>
              </div>
            </div>
          </section>
        </div>
      </div>
    </section>
  );
}
