# LeafGuard AI — Crop Leaf Disease Diagnostic Studio

A full-stack plant disease diagnosis app powered by a **38-class Keras 3 CNN**, a **FastAPI** inference backend, and a **React** frontend.

## Supported Crops and Classes (38)

- **Apple (4):** Apple scab, black rot, cedar apple rust, healthy
- **Blueberry (1):** healthy
- **Cherry (2):** powdery mildew, healthy
- **Corn / maize (4):** Cercospora leaf spot / gray leaf spot, common rust, northern leaf blight, healthy
- **Grape (4):** black rot, Esca (black measles), leaf blight (Isariopsis leaf spot), healthy
- **Orange (1):** Huanglongbing (citrus greening)
- **Peach (2):** bacterial spot, healthy
- **Bell pepper (2):** bacterial spot, healthy
- **Potato (3):** early blight, late blight, healthy
- **Raspberry (1):** healthy
- **Soybean (1):** healthy
- **Squash (1):** powdery mildew
- **Strawberry (2):** leaf scorch, healthy
- **Tomato (10):** bacterial spot, early blight, late blight, leaf mold, Septoria leaf spot, spider mites, target spot, yellow leaf curl virus, mosaic virus, healthy

The class labels used by the model are stored in `backend/custom_cnn_v2_class_names.json`.

## Project Structure

```text
backend/
├── main.py                         # FastAPI server and inference endpoints
├── disease_info.py                 # Disease descriptions and guidance
├── requirements.txt                # Python dependencies
├── custom_cnn_v2_best.keras        # 38-class model
└── custom_cnn_v2_class_names.json  # Model output labels
frontend/
├── index.html
├── package.json
├── vite.config.js                  # Development proxy for /api to port 8000
└── src/
```

## Running the App

### 1. Start the FastAPI backend

From the repository root, install the backend dependencies and start the API:

```bash
cd backend
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

### 2. Start the React frontend

In a second terminal, from the repository root:

```bash
cd frontend
npm install
npm run dev
```

Open **http://localhost:5173** in your browser. Vite proxies `/api` requests to the backend on port 8000.
