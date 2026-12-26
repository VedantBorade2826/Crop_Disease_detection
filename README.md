# LeafGuard AI — Crop Leaf Disease Diagnostic Studio

A full-stack plant pathology diagnostic web application powered by a 10-class Keras 3 Convolutional Neural Network (CNN), a **FastAPI** inference backend, and a **React** frontend.

## Supported Crops & Classes (10)
- **Apple:** Apple Scab (`Apple___Apple_scab`), Black Rot (`Apple___Black_rot`), Cedar Apple Rust (`Apple___Cedar_apple_rust`), Healthy (`Apple___healthy`)
- **Potato:** Early Blight (`Potato___Early_blight`), Late Blight (`Potato___Late_blight`), Healthy (`Potato___healthy`)
- **Tomato:** Early Blight (`Tomato___Early_blight`), Late Blight (`Tomato___Late_blight`), Healthy (`Tomato___healthy`)

## Project Structure
```text
cropprotection/
├── backend/
│   ├── main.py              # FastAPI server & Keras inference endpoints
│   ├── disease_info.py      # Agronomy guidance, symptoms, treatments & prevention
│   ├── requirements.txt     # Python dependencies
│   └── model/
│       ├── crop_disease_10_cnn.keras
│       └── class_names_10.json
└── frontend/
    ├── index.html
    ├── package.json
    ├── vite.config.js       # Proxies /api requests to FastAPI on port 8000
    └── src/
        ├── App.jsx
        ├── index.css
        └── components/
            ├── DiagnosisPanel.jsx
            ├── DiseaseGuide.jsx
            └── ModelArchitecture.jsx
```

## Running the App

### 1. Start the FastAPI Backend
```bash
cd backend
.venv/bin/uvicorn main:app --host 127.0.0.1 --port 8000
```

### 2. Start the React Frontend
```bash
cd frontend
npm run dev
```

Open **http://localhost:5173** in your browser.

