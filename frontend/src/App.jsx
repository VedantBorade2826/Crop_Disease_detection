import { useEffect, useRef, useState } from "react";
import {
  ArrowDown,
  Contrast,
  Eye,
  Grid3x3,
  Leaf,
  Loader2,
  Upload,
} from "lucide-react";
import DiagnosisPanel from "./components/DiagnosisPanel.jsx";
import DiseaseGuide from "./components/DiseaseGuide.jsx";
import ModelArchitecture from "./components/ModelArchitecture.jsx";

function computeLeafColorProfile(imageSrc) {
  return new Promise((resolve) => {
    const img = new Image();
    img.onload = () => {
      const size = 224;
      const canvas = document.createElement("canvas");
      canvas.width = size;
      canvas.height = size;
      const ctx = canvas.getContext("2d");
      if (!ctx) {
        resolve(null);
        return;
      }

      ctx.drawImage(img, 0, 0, size, size);
      const { data } = ctx.getImageData(0, 0, size, size);

      let green = 0;
      let brown = 0;
      let neutral = 0;
      const total = size * size;

      for (let i = 0; i < data.length; i += 4) {
        const r = data[i];
        const g = data[i + 1];
        const b = data[i + 2];

        if (g > r + 10 && g > b + 8) {
          green += 1;
        } else if (r > b + 14 && r >= g - 8 && r < 225) {
          brown += 1;
        } else {
          neutral += 1;
        }
      }

      resolve({
        greenPct: Math.round((green / total) * 100),
        brownPct: Math.round((brown / total) * 100),
        neutralPct: Math.max(
          0,
          100 - Math.round((green / total) * 100) - Math.round((brown / total) * 100)
        ),
      });
    };
    img.onerror = () => resolve(null);
    img.src = imageSrc;
  });
}

export default function App() {
  const [activeView, setActiveView] = useState("diagnose");
  const [guideCrop, setGuideCrop] = useState("All");
  const [health, setHealth] = useState({ status: "checking" });
  const [classes, setClasses] = useState([]);
  const [modelInfo, setModelInfo] = useState(null);

  const [selectedFile, setSelectedFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState(null);
  const [lensMode, setLensMode] = useState("natural");
  const [colorProfile, setColorProfile] = useState(null);
  const [isDragging, setIsDragging] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);

  const fileInputRef = useRef(null);
  const studioRef = useRef(null);

  useEffect(() => {
    let cancelled = false;

    async function loadBackendMeta() {
      try {
        const [healthRes, classesRes, modelRes] = await Promise.all([
          fetch("/api/health"),
          fetch("/api/classes"),
          fetch("/api/model-info"),
        ]);

        if (!healthRes.ok) {
          throw new Error("API unreachable");
        }

        const [healthData, classesData, modelData] = await Promise.all([
          healthRes.json(),
          classesRes.json(),
          modelRes.json(),
        ]);

        if (!cancelled) {
          setHealth(healthData);
          setClasses(classesData.classes ?? []);
          setModelInfo(modelData);
        }
      } catch {
        if (!cancelled) {
          setHealth({ status: "offline", model_loaded: false });
        }
      }
    }

    loadBackendMeta();
    return () => {
      cancelled = true;
    };
  }, []);

  async function handleFileSelection(file) {
    if (!file) return;
    if (!file.type.startsWith("image/")) {
      setError("Please select an image file (JPG, PNG, or WEBP).");
      return;
    }

    const objectUrl = URL.createObjectURL(file);
    setSelectedFile(file);
    setPreviewUrl(objectUrl);
    setLensMode("natural");
    setResult(null);
    setError("");
    const profile = await computeLeafColorProfile(objectUrl);
    setColorProfile(profile);
  }

  async function runPrediction(fileToAnalyze, currentPreviewUrl) {
    setIsLoading(true);
    setError("");

    try {
      const formData = new FormData();
      formData.append("file", fileToAnalyze);

      const response = await fetch("/api/predict", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || "Prediction failed.");
      }

      setResult(data);
      setHistory((prev) => [
        {
          id: `${Date.now()}-${fileToAnalyze.name}`,
          filename: fileToAnalyze.name,
          previewUrl: currentPreviewUrl,
          colorProfile,
          data,
          timestamp: new Date().toLocaleTimeString([], {
            hour: "2-digit",
            minute: "2-digit",
          }),
        },
        ...prev.slice(0, 5),
      ]);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Could not connect to the inference server."
      );
    } finally {
      setIsLoading(false);
    }
  }

  function handleDrop(event) {
    event.preventDefault();
    setIsDragging(false);
    const file = event.dataTransfer.files?.[0];
    handleFileSelection(file);
  }

  function handleClear() {
    setSelectedFile(null);
    setPreviewUrl(null);
    setColorProfile(null);
    setLensMode("natural");
    setResult(null);
    setError("");
    if (fileInputRef.current) {
      fileInputRef.current.value = "";
    }
  }

  function restoreHistoryItem(entry) {
    setPreviewUrl(entry.previewUrl);
    setSelectedFile(null);
    setColorProfile(entry.colorProfile ?? null);
    setResult(entry.data);
    setError("");
    setActiveView("diagnose");
  }

  function openCropGuide(cropName) {
    setGuideCrop(cropName);
    setActiveView("guide");
  }

  const isApiReady = health.status === "ok" && health.model_loaded;

  return (
    <div className="app-shell">
      <section
        className={`hero-showcase ${activeView !== "diagnose" ? "subpage" : ""}`}
        style={{ backgroundImage: "url('/images/hero-canopy.jpg')" }}
      >
        <div className="hero-scrim" />

        <header className="floating-nav-wrap">
          <div className="container">
            <div className="floating-nav">
              <div className="glass-brand">
                <span className="glass-logo-circle">
                  <Leaf size={17} />
                </span>
                <span>LeafGuard</span>
              </div>

              <nav className="glass-tabs" aria-label="Primary Navigation">
                <button
                  type="button"
                  className={`glass-tab ${activeView === "diagnose" ? "active" : ""}`}
                  onClick={() => setActiveView("diagnose")}
                >
                  Diagnostics
                </button>
                <button
                  type="button"
                  className={`glass-tab ${activeView === "guide" ? "active" : ""}`}
                  onClick={() => {
                    setGuideCrop("All");
                    setActiveView("guide");
                  }}
                >
                  Disease Guide
                </button>
                <button
                  type="button"
                  className={`glass-tab ${activeView === "model" ? "active" : ""}`}
                  onClick={() => setActiveView("model")}
                >
                  Architecture
                </button>
              </nav>

              <div
                className={`glass-status-pill ${
                  isApiReady ? "ready" : health.status === "offline" ? "error" : ""
                }`}
              >
                <span className="status-dot" />
                <span>
                  {isApiReady
                    ? `Model Ready · ${health.num_classes} Classes`
                    : health.status === "offline"
                      ? "Backend Offline"
                      : "Connecting..."}
                </span>
              </div>
            </div>
          </div>
        </header>

        {activeView === "diagnose" && (
          <div className="container hero-split-grid">
            <div className="hero-left">
              <h1 className="hero-headline">
                Protect Harvests,
                <br />
                Diagnose Leaves Early
              </h1>
              <p className="hero-subcopy">
                Screen 14 crop species across 38 pathology classes with optical lesion
                lenses, live color spectrum telemetry, and a Custom CNN v2 deep learning
                inference engine.
              </p>

              <div className="hero-cta-row">
                <button
                  type="button"
                  className="btn-hero"
                  onClick={() =>
                    studioRef.current?.scrollIntoView({ behavior: "smooth" })
                  }
                >
                  Explore Pathology Atlas
                  <ArrowDown size={16} />
                </button>
                <button
                  type="button"
                  className="btn-hero-ghost"
                  onClick={() => {
                    setGuideCrop("All");
                    setActiveView("guide");
                  }}
                >
                  Browse {health.num_classes || 38} Pathologies
                </button>
              </div>

              <div className="hero-meta-strip">
                <div className="hero-glass-stat">
                  <div className="stat-num">14 Crops</div>
                  <div className="stat-cap">Apple · Tomato · Corn +11</div>
                </div>
                <div className="hero-glass-stat">
                  <div className="stat-num">{health.num_classes || 38} Classes</div>
                  <div className="stat-cap">224×224 RGB CNN</div>
                </div>
              </div>
            </div>

            <div className="hero-right">
              <section className="card hero-specimen-card">
                <div className="card-top">
                  <h2 className="card-heading">Optical Specimen Stage</h2>
                  <span className="soft-chip mono">224 × 224</span>
                </div>

                {previewUrl && (
                  <div className="lens-switcher" role="group" aria-label="Optical Lens Mode">
                    <button
                      type="button"
                      className={`lens-btn ${lensMode === "natural" ? "active" : ""}`}
                      onClick={() => setLensMode("natural")}
                    >
                      <Eye size={13} />
                      Natural
                    </button>
                    <button
                      type="button"
                      className={`lens-btn ${lensMode === "contrast" ? "active" : ""}`}
                      onClick={() => setLensMode("contrast")}
                    >
                      <Contrast size={13} />
                      Lesion Contrast
                    </button>
                    <button
                      type="button"
                      className={`lens-btn ${lensMode === "grid" ? "active" : ""}`}
                      onClick={() => setLensMode("grid")}
                    >
                      <Grid3x3 size={13} />
                      Tensor Grid
                    </button>
                  </div>
                )}

                <input
                  ref={fileInputRef}
                  type="file"
                  accept="image/*"
                  hidden
                  onChange={(e) => handleFileSelection(e.target.files?.[0])}
                />

                <div
                  role="button"
                  tabIndex={0}
                  className={`specimen-drop ${isDragging ? "dragging" : ""} ${
                    previewUrl ? "has-image" : ""
                  }`}
                  onClick={() => fileInputRef.current?.click()}
                  onKeyDown={(e) => {
                    if (e.key === "Enter" || e.key === " ") {
                      fileInputRef.current?.click();
                    }
                  }}
                  onDragOver={(e) => {
                    e.preventDefault();
                    setIsDragging(true);
                  }}
                  onDragLeave={() => setIsDragging(false)}
                  onDrop={handleDrop}
                >
                  {previewUrl ? (
                    <div className="specimen-stage">
                      <img
                        src={previewUrl}
                        alt="Uploaded leaf specimen"
                        className={`specimen-preview ${
                          lensMode === "contrast" ? "lens-contrast" : ""
                        }`}
                      />
                      {lensMode === "grid" && (
                        <>
                          <div className="grid-overlay" />
                          <span className="grid-badge mono">224×224 Tensor View</span>
                        </>
                      )}
                      {isLoading && <div className="scan-beam" />}
                    </div>
                  ) : (
                    <>
                      <div className="upload-circle">
                        <Upload size={20} />
                      </div>
                      <div className="upload-title">
                        Drop a leaf image here or click to browse
                      </div>
                      <p className="upload-desc">
                        Supports JPG, PNG, and WEBP leaf photographs
                      </p>
                    </>
                  )}
                </div>

                {previewUrl && (
                  <div className="file-meta-bar">
                    <span
                      style={{
                        fontWeight: 600,
                        color: "var(--espresso)",
                        overflow: "hidden",
                        textOverflow: "ellipsis",
                        whiteSpace: "nowrap",
                      }}
                    >
                      {selectedFile ? selectedFile.name : "Restored from session log"}
                    </span>
                    <span className="mono">
                      {selectedFile
                        ? `${(selectedFile.size / 1024).toFixed(0)} KB`
                        : "Cached"}
                    </span>
                  </div>
                )}

                {colorProfile && (
                  <div className="color-profile-box">
                    <div className="color-profile-head">
                      <span>224×224 Foliage Color Spectrum</span>
                      <span className="mono" style={{ color: "var(--umber)" }}>
                        Pixel analysis
                      </span>
                    </div>
                    <div className="spectrum-bar">
                      <div
                        className="spectrum-seg green"
                        style={{ width: `${colorProfile.greenPct}%` }}
                      />
                      <div
                        className="spectrum-seg brown"
                        style={{ width: `${colorProfile.brownPct}%` }}
                      />
                      <div
                        className="spectrum-seg neutral"
                        style={{ width: `${colorProfile.neutralPct}%` }}
                      />
                    </div>
                    <div className="spectrum-legend tabular">
                      <span className="legend-item">
                        <span
                          className="legend-swatch"
                          style={{ background: "var(--leaf)" }}
                        />
                        Green {colorProfile.greenPct}%
                      </span>
                      <span className="legend-item">
                        <span
                          className="legend-swatch"
                          style={{ background: "#9b5b2a" }}
                        />
                        Brown / Amber {colorProfile.brownPct}%
                      </span>
                      <span className="legend-item">
                        <span
                          className="legend-swatch"
                          style={{ background: "#cfc2ae" }}
                        />
                        Neutral {colorProfile.neutralPct}%
                      </span>
                    </div>
                  </div>
                )}

                <div className="actions-bar">
                  <button
                    type="button"
                    className="btn btn-primary"
                    disabled={!selectedFile || isLoading || !isApiReady}
                    onClick={() => runPrediction(selectedFile, previewUrl)}
                  >
                    {isLoading ? (
                      <>
                        <Loader2 size={16} className="spin" />
                        Analyzing...
                      </>
                    ) : (
                      "Analyze Leaf"
                    )}
                  </button>

                  {previewUrl && (
                    <button
                      type="button"
                      className="btn btn-outline"
                      onClick={handleClear}
                      disabled={isLoading}
                    >
                      Clear
                    </button>
                  )}
                </div>

                {error && (
                  <div className="error-note" role="alert">
                    {error}
                  </div>
                )}
              </section>
            </div>
          </div>
        )}

        {activeView === "guide" && (
          <div className="container hero-content subpage-hero">
            <div>
              <h1 className="hero-headline subpage-title">
                Crop Pathology Index
              </h1>
              <p className="hero-subcopy">
                Clinical field monographs for all 10 Apple, Potato, and Tomato foliage
                conditions — click any class to inspect full symptoms, treatment, and
                prevention.
              </p>
            </div>
            <div className="hero-meta-strip">
              <div className="hero-glass-stat">
                <div className="stat-num">7 Diseases</div>
                <div className="stat-cap">Fungal & Oomycete</div>
              </div>
              <div className="hero-glass-stat">
                <div className="stat-num">3 Healthy</div>
                <div className="stat-cap">Baseline Foliage</div>
              </div>
            </div>
          </div>
        )}

        {activeView === "model" && (
          <div className="container hero-content subpage-hero">
            <div>
              <h1 className="hero-headline subpage-title">
                CNN Architecture & Pipeline
              </h1>
              <p className="hero-subcopy">
                Interactive visual breakdown of the trained Keras 3 Sequential
                Convolutional Neural Network — click any stage to inspect its tensor
                shape and layer parameters.
              </p>
            </div>
            <div className="hero-meta-strip">
              <div className="hero-glass-stat">
                <div className="stat-num">8 Stages</div>
                <div className="stat-cap">Sequential CNN</div>
              </div>
              <div className="hero-glass-stat">
                <div className="stat-num">100,352</div>
                <div className="stat-cap">Flattened Features</div>
              </div>
              <div className="hero-glass-stat">
                <div className="stat-num">10 Outputs</div>
                <div className="stat-cap">Softmax Classifier</div>
              </div>
            </div>
          </div>
        )}
      </section>

      <main style={{ flex: 1 }}>
        {activeView === "diagnose" && (
          <section className="studio-deck" ref={studioRef}>
            <div className="container">
              <div className="atlas-full-wrap">
                <DiagnosisPanel
                  result={result}
                  isLoading={isLoading}
                  onSelectCropGuide={openCropGuide}
                  numClasses={health.num_classes || 38}
                />
              </div>

              {history.length > 0 && (
                <section className="history-wrap">
                  <h2 style={{ fontSize: "1.18rem", color: "var(--espresso)" }}>
                    Recent Session Scans
                  </h2>

                  <div className="history-grid">
                    {history.map((item) => (
                      <button
                        key={item.id}
                        type="button"
                        className="history-btn"
                        onClick={() => restoreHistoryItem(item)}
                      >
                        <img
                          src={item.previewUrl}
                          alt={item.filename}
                          className="history-thumb"
                        />
                        <div style={{ minWidth: 0, flex: 1 }}>
                          <div
                            style={{
                              fontSize: "0.84rem",
                              fontWeight: 600,
                              color: "var(--espresso)",
                              overflow: "hidden",
                              textOverflow: "ellipsis",
                              whiteSpace: "nowrap",
                            }}
                          >
                            {item.data.prediction.crop} — {item.data.prediction.condition}
                          </div>
                          <div
                            className="tabular"
                            style={{ fontSize: "0.75rem", color: "var(--umber)" }}
                          >
                            {(item.data.confidence * 100).toFixed(1)}% · {item.timestamp}
                          </div>
                        </div>
                      </button>
                    ))}
                  </div>
                </section>
              )}
            </div>
          </section>
        )}

        {activeView === "guide" && (
          <DiseaseGuide key={guideCrop} classes={classes} initialCrop={guideCrop} />
        )}
        {activeView === "model" && <ModelArchitecture modelInfo={modelInfo} />}
      </main>

      <footer className="site-footer">
        <div className="container footer-row">
          <span>LeafGuard — Crop Leaf Disease Diagnostics</span>
          <span className="mono">Keras 3 CNN (224×224 RGB) · FastAPI + React</span>
        </div>
      </footer>
    </div>
  );
}
