import { useState } from "react";
import {
  ArrowUpRight,
  Check,
  CheckCircle2,
  Copy,
  Loader2,
  Printer,
  ShieldAlert,
} from "lucide-react";

const FEATURED_CROP = {
  crop: "Apple",
  latin: "Malus domestica · 4 classes",
  image: "/images/sample-apple-scab.jpg",
  pills: ["Apple Scab", "Black Rot", "Cedar Rust", "Healthy"],
};

const SECONDARY_CROPS = [
  {
    crop: "Potato",
    latin: "Solanum tuberosum · 3 classes",
    image: "/images/sample-potato-healthy.jpg",
    pills: ["Early Blight", "Late Blight", "Healthy"],
  },
  {
    crop: "Tomato",
    latin: "Solanum lycopersicum · 3 classes",
    image: "/images/sample-tomato-blight.jpg",
    pills: ["Early Blight", "Late Blight", "Healthy"],
  },
];

export default function DiagnosisPanel({
  result,
  isLoading,
  onSelectCropGuide,
  numClasses = 38,
}) {
  const [clinicalTab, setClinicalTab] = useState("symptoms");
  const [showAllClasses, setShowAllClasses] = useState(false);
  const [copied, setCopied] = useState(false);

  if (isLoading) {
    return (
      <div className="card">
        <div className="card-top">
          <h2 className="card-heading">Clinical Report</h2>
          <span className="soft-chip mono">Scanning</span>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 12, padding: "28px 0" }}>
          <Loader2 size={20} className="spin" style={{ color: "var(--leaf)" }} />
          <div>
            <h3 style={{ fontSize: "0.96rem", color: "var(--espresso)" }}>
              Evaluating leaf specimen...
            </h3>
            <p style={{ fontSize: "0.84rem", color: "var(--walnut)", marginTop: 3 }}>
              Normalizing to 224 × 224 RGB and computing softmax probabilities across{" "}
              {numClasses} classes.
            </p>
          </div>
        </div>
      </div>
    );
  }

  if (!result) {
    return (
      <div className="card">
        <div className="card-top">
          <h2 className="card-heading">Crop Pathology Atlas</h2>
          <span className="soft-chip">{numClasses} trained classes</span>
        </div>

        <p style={{ fontSize: "0.92rem", color: "var(--walnut)" }}>
          Upload any leaf image in the Optical Specimen Stage above to inspect its foliage
          spectrum, test optical contrast lenses, and run automated CNN disease diagnosis.
          Select a crop below to explore its clinical monographs.
        </p>

        <div className="bento-atlas">
          <button
            type="button"
            className="bento-crop-card featured"
            onClick={() => onSelectCropGuide(FEATURED_CROP.crop)}
          >
            <img
              src={FEATURED_CROP.image}
              alt="Apple leaf specimen"
              className="bento-bg"
            />
            <div className="bento-scrim" />
            <div className="bento-body">
              <div>
                <div className="bento-crop-name">{FEATURED_CROP.crop}</div>
                <div className="bento-latin">{FEATURED_CROP.latin}</div>
                <div className="bento-tags">
                  {FEATURED_CROP.pills.map((pill) => (
                    <span key={pill} className="bento-pill">
                      {pill}
                    </span>
                  ))}
                </div>
              </div>
              <span className="bento-arrow">
                <ArrowUpRight size={16} />
              </span>
            </div>
          </button>

          <div className="bento-stack">
            {SECONDARY_CROPS.map((item) => (
              <button
                key={item.crop}
                type="button"
                className="bento-crop-card"
                onClick={() => onSelectCropGuide(item.crop)}
              >
                <img src={item.image} alt={`${item.crop} leaf`} className="bento-bg" />
                <div className="bento-scrim" />
                <div className="bento-body">
                  <div>
                    <div className="bento-crop-name">{item.crop}</div>
                    <div className="bento-latin">{item.latin}</div>
                    <div className="bento-tags">
                      {item.pills.map((pill) => (
                        <span key={pill} className="bento-pill">
                          {pill}
                        </span>
                      ))}
                    </div>
                  </div>
                  <span className="bento-arrow">
                    <ArrowUpRight size={16} />
                  </span>
                </div>
              </button>
            ))}
          </div>
        </div>

        <div className="pipeline-note">
          <div>
            <strong>Optical Lens Modes</strong>
            Toggle Lesion Contrast or the 224×224 grid to inspect spots visually.
          </div>
          <div>
            <strong>Color Spectrum</strong>
            Measures chlorophyll green vs. brown/amber pixel ratios in-browser.
          </div>
          <div>
            <strong>Clinical Care</strong>
            Provides pathogen details, treatment steps, and prevention tips.
          </div>
        </div>
      </div>
    );
  }

  const { prediction, predictions, confidence, image_dimensions } = result;
  const pct = (confidence * 100).toFixed(1);

  const variant = prediction.is_healthy ? "healthy" : "disease";

  const radius = 24;
  const circumference = 2 * Math.PI * radius;
  const dashOffset = circumference * (1 - Math.min(1, Math.max(0, confidence)));

  const visibleProbs = showAllClasses ? predictions : predictions.slice(0, 5);

  async function handleCopySummary() {
    const text = [
      `LeafGuard Diagnosis: ${prediction.crop} — ${prediction.condition}`,
      `Confidence: ${pct}%`,
      `Pathogen: ${prediction.pathogen} | Severity: ${prediction.severity}`,
      `Summary: ${prediction.summary}`,
    ].join("\n");

    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
      setTimeout(() => setCopied(false), 1800);
    } catch {
      // Clipboard unavailable in restricted contexts
    }
  }

  return (
    <div className="card">
      <div className="card-top">
        <h2 className="card-heading">Clinical Report</h2>
        <div className="report-actions" style={{ display: "flex", gap: 8 }}>
          <button
            type="button"
            className="btn btn-outline"
            style={{ padding: "7px 13px", fontSize: "0.78rem" }}
            onClick={handleCopySummary}
          >
            {copied ? <Check size={14} /> : <Copy size={14} />}
            {copied ? "Copied" : "Copy"}
          </button>
          <button
            type="button"
            className="btn btn-outline"
            style={{ padding: "7px 13px", fontSize: "0.78rem" }}
            onClick={() => window.print()}
          >
            <Printer size={14} />
            Print
          </button>
        </div>
      </div>

      <div className={`verdict-strip ${variant}`}>
        <div style={{ display: "flex", alignItems: "center", gap: 9, fontWeight: 600 }}>
          {variant === "healthy" ? <CheckCircle2 size={17} /> : <ShieldAlert size={17} />}
          <span>
            {variant === "healthy"
              ? "Healthy foliage confirmed"
              : `Pathology detected — ${prediction.condition}`}
          </span>
        </div>
        <span style={{ fontSize: "0.78rem", fontWeight: 600 }}>
          Severity: {prediction.severity}
        </span>
      </div>

      <div className="monograph-header">
        <div>
          <div className="monograph-crop">{prediction.crop} specimen</div>
          <h2 className="monograph-title">{prediction.condition}</h2>
          <p className="monograph-pathogen">
            Pathogen: <em>{prediction.pathogen}</em> ·{" "}
            <span className="mono" style={{ fontSize: "0.77rem" }}>
              {result.label}
            </span>
          </p>
        </div>

        <div className="ring-card">
          <svg className="ring-svg" viewBox="0 0 60 60" aria-hidden="true">
            <circle className="ring-bg" cx="30" cy="30" r={radius} />
            <circle
              className={`ring-fill ${variant}`}
              cx="30"
              cy="30"
              r={radius}
              strokeDasharray={circumference}
              strokeDashoffset={dashOffset}
            />
          </svg>
          <div>
            <div className="score-figure tabular" style={{ textAlign: "left" }}>
              {pct}%
            </div>
            <div className="score-caption" style={{ textAlign: "left" }}>
              Model confidence · {image_dimensions.width}×{image_dimensions.height}
            </div>
          </div>
        </div>
      </div>

      <div className="tab-list" role="tablist" aria-label="Clinical Guidance">
        <button
          type="button"
          className={`tab-btn ${clinicalTab === "symptoms" ? "active" : ""}`}
          onClick={() => setClinicalTab("symptoms")}
        >
          Symptoms
        </button>
        <button
          type="button"
          className={`tab-btn ${clinicalTab === "treatment" ? "active" : ""}`}
          onClick={() => setClinicalTab("treatment")}
        >
          Treatment
        </button>
        <button
          type="button"
          className={`tab-btn ${clinicalTab === "prevention" ? "active" : ""}`}
          onClick={() => setClinicalTab("prevention")}
        >
          Prevention
        </button>
      </div>

      <div className="tab-body">
        <p>{prediction.summary}</p>
        {clinicalTab === "symptoms" && (
          <ul className="clinical-bullets">
            {prediction.symptoms.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        )}
        {clinicalTab === "treatment" && (
          <ul className="clinical-bullets">
            {prediction.treatment.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        )}
        {clinicalTab === "prevention" && (
          <ul className="clinical-bullets">
            {prediction.prevention.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        )}
      </div>

      <div className="dist-section">
        <div className="dist-head">
          <h3>Softmax Probability Distribution</h3>
          <button
            type="button"
            className="text-link"
            onClick={() => setShowAllClasses((prev) => !prev)}
          >
            {showAllClasses ? "Show top 5" : `Show all ${predictions.length} classes`}
          </button>
        </div>

        <div className="dist-list">
          {visibleProbs.map((item, idx) => (
            <div key={item.label} className={`dist-row ${idx === 0 ? "top" : ""}`}>
              <span className="dist-label" title={item.label}>
                {item.crop} — {item.condition}
              </span>
              <div className="dist-track">
                <div
                  className="dist-fill"
                  style={{ width: `${Math.max(1.5, item.confidence * 100)}%` }}
                />
              </div>
              <span className="dist-val tabular">
                {(item.confidence * 100).toFixed(1)}%
              </span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
