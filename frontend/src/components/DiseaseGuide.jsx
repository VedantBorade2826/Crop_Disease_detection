import { useEffect, useState } from "react";
import {
  CheckCircle2,
  Leaf,
  Search,
  ShieldAlert,
  ShieldCheck,
  Stethoscope,
} from "lucide-react";

const CROPS = ["All", "Apple", "Potato", "Tomato"];

const CROP_IMAGES = {
  Apple: "/images/sample-apple-scab.jpg",
  Potato: "/images/sample-potato-healthy.jpg",
  Tomato: "/images/sample-tomato-blight.jpg",
};

export default function DiseaseGuide({ classes, initialCrop = "All" }) {
  const [selectedCrop, setSelectedCrop] = useState(initialCrop);
  const [query, setQuery] = useState("");
  const [activeLabel, setActiveLabel] = useState(null);

  const normalizedQuery = query.trim().toLowerCase();
  const filtered = classes.filter((item) => {
    const matchesCrop = selectedCrop === "All" || item.crop === selectedCrop;
    if (!matchesCrop) return false;
    if (!normalizedQuery) return true;
    return (
      item.condition.toLowerCase().includes(normalizedQuery) ||
      item.crop.toLowerCase().includes(normalizedQuery) ||
      item.pathogen.toLowerCase().includes(normalizedQuery) ||
      item.summary.toLowerCase().includes(normalizedQuery)
    );
  });

  useEffect(() => {
    if (filtered.length > 0 && !filtered.some((c) => c.label === activeLabel)) {
      setActiveLabel(filtered[0].label);
    }
  }, [filtered, activeLabel]);

  const activeEntry =
    filtered.find((item) => item.label === activeLabel) ?? filtered[0] ?? null;

  function severityClass(item) {
    if (item.is_healthy) return "healthy";
    const s = item.severity.toLowerCase();
    if (s.includes("critical") || s.includes("high")) return "severe";
    return "moderate";
  }

  return (
    <section className="studio-deck">
      <div className="container">
        <div className="index-controls">
          <div className="crop-tabs">
            {CROPS.map((crop) => (
              <button
                key={crop}
                type="button"
                className={`crop-tab ${selectedCrop === crop ? "active" : ""}`}
                onClick={() => setSelectedCrop(crop)}
              >
                {crop === "All" ? `All Classes (${classes.length})` : crop}
              </button>
            ))}
          </div>

          <div className="search-field">
            <Search
              size={15}
              style={{
                position: "absolute",
                left: 13,
                top: "50%",
                transform: "translateY(-50%)",
                color: "var(--umber)",
              }}
            />
            <input
              type="search"
              className="search-input"
              placeholder="Search disease or pathogen..."
              value={query}
              onChange={(e) => setQuery(e.target.value)}
            />
          </div>
        </div>

        <div className="guide-split">
          <div>
            {filtered.length === 0 ? (
              <div className="card" style={{ textAlign: "center", padding: "36px 24px" }}>
                <p style={{ color: "var(--walnut)" }}>
                  No classes match &ldquo;{query}&rdquo;. Try clearing your search filter.
                </p>
              </div>
            ) : (
              <div className="guide-card-grid">
                {filtered.map((item) => {
                  const tone = severityClass(item);
                  const isSelected = activeEntry?.label === item.label;
                  return (
                    <button
                      key={item.label}
                      type="button"
                      className={`guide-item-card ${isSelected ? "selected" : ""}`}
                      onClick={() => setActiveLabel(item.label)}
                    >
                      <div className="guide-item-top">
                        <div className="guide-crop-mini">
                          <img
                            src={CROP_IMAGES[item.crop] ?? "/images/hero-botanical.jpg"}
                            alt={item.crop}
                            className="guide-crop-thumb"
                          />
                          <span className="guide-crop-name">{item.crop}</span>
                        </div>

                        <span className={`sev-pill ${tone}`}>
                          {item.is_healthy ? "Healthy" : item.severity}
                        </span>
                      </div>

                      <h2 className="guide-item-title">{item.condition}</h2>
                      <p className="guide-item-desc">{item.summary}</p>

                      <div className="guide-item-foot">
                        <span style={{ fontStyle: "italic" }}>{item.pathogen}</span>
                        <span style={{ color: "var(--leaf-deep)", fontWeight: 600 }}>
                          {isSelected ? "Viewing" : "Inspect →"}
                        </span>
                      </div>
                    </button>
                  );
                })}
              </div>
            )}
          </div>

          {activeEntry && (
            <aside className="card monograph-sticky">
              <img
                src={CROP_IMAGES[activeEntry.crop] ?? "/images/hero-botanical.jpg"}
                alt={`${activeEntry.crop} reference`}
                className="monograph-hero-img"
              />

              <div
                style={{
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "space-between",
                  gap: 10,
                }}
              >
                <span style={{ fontSize: "0.8rem", fontWeight: 600, color: "var(--leaf-deep)" }}>
                  {activeEntry.crop} Monograph
                </span>
                <span className={`sev-pill ${severityClass(activeEntry)}`}>
                  {activeEntry.is_healthy ? "Healthy Foliage" : `Severity: ${activeEntry.severity}`}
                </span>
              </div>

              <h2 style={{ fontSize: "1.55rem", color: "var(--espresso)", marginTop: 4 }}>
                {activeEntry.condition}
              </h2>

              <p style={{ fontSize: "0.82rem", color: "var(--umber)", marginTop: 4 }}>
                Pathogen: <em>{activeEntry.pathogen}</em> ·{" "}
                <span className="mono">{activeEntry.label}</span>
              </p>

              <p style={{ fontSize: "0.88rem", color: "var(--walnut)", marginTop: 12 }}>
                {activeEntry.summary}
              </p>

              {activeEntry.symptoms?.length > 0 && (
                <div className="monograph-section-box">
                  <div className="monograph-section-title">
                    {activeEntry.is_healthy ? (
                      <CheckCircle2 size={15} style={{ color: "var(--leaf)" }} />
                    ) : (
                      <ShieldAlert size={15} style={{ color: "var(--rust)" }} />
                    )}
                    Diagnostic Symptoms
                  </div>
                  <ul className="clinical-bullets" style={{ fontSize: "0.83rem", marginTop: 4 }}>
                    {activeEntry.symptoms.map((sym) => (
                      <li key={sym}>{sym}</li>
                    ))}
                  </ul>
                </div>
              )}

              {activeEntry.treatment?.length > 0 && (
                <div className="monograph-section-box">
                  <div className="monograph-section-title">
                    <Stethoscope size={15} style={{ color: "var(--leaf-deep)" }} />
                    Recommended Action
                  </div>
                  <ul className="clinical-bullets" style={{ fontSize: "0.83rem", marginTop: 4 }}>
                    {activeEntry.treatment.map((item) => (
                      <li key={item}>{item}</li>
                    ))}
                  </ul>
                </div>
              )}

              {activeEntry.prevention?.length > 0 && (
                <div className="monograph-section-box">
                  <div className="monograph-section-title">
                    {activeEntry.is_healthy ? (
                      <Leaf size={15} style={{ color: "var(--leaf)" }} />
                    ) : (
                      <ShieldCheck size={15} style={{ color: "var(--walnut)" }} />
                    )}
                    Prevention Protocol
                  </div>
                  <ul className="clinical-bullets" style={{ fontSize: "0.83rem", marginTop: 4 }}>
                    {activeEntry.prevention.map((item) => (
                      <li key={item}>{item}</li>
                    ))}
                  </ul>
                </div>
              )}
            </aside>
          )}
        </div>
      </div>
    </section>
  );
}
