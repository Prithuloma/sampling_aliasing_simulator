
# Signal Sampling & Aliasing Visualizer

An interactive Flask web app that demonstrates the **Nyquist-Shannon Sampling Theorem**
with real-time signal generation and aliasing detection.

---

## Folder Structure

```
signal_app/
│
├── app.py                  ← Flask backend (signal processing + graph)
├── requirements.txt        ← Python dependencies
├── README.md               ← This file
│
├── templates/
│   └── index.html          ← Full HTML + CSS + JS frontend
│
└── static/
    └── signal_plot.png     ← Auto-generated graph (created on first run)
```

---

## Setup & Run Instructions

### Step 1 — Make sure Python is installed
```bash
python --version   # Needs Python 3.8 or higher
```

### Step 2 — (Optional but recommended) Create a virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Run the Flask app
```bash
python app.py
```

### Step 5 — Open in your browser
```
http://127.0.0.1:5000
```

---

## How to Use

1. Drag the **Signal Frequency** slider (1–30 Hz)
2. Drag the **Sampling Rate** slider (2–100 Hz)
3. Click **Generate Visualization**
4. Three panels appear:
   - **Original Signal** — the continuous sine wave
   - **Sampled Points** — discrete samples taken at your chosen rate
   - **Reconstructed Signal** — cubic spline interpolation from samples
5. A status banner shows:
   - ✅ **Correct Sampling** when `sampling_rate ≥ 2 × frequency`
   - ❌ **Aliasing Occurring** when `sampling_rate < 2 × frequency`

---

## Theory

**The Nyquist-Shannon Theorem** states that to perfectly reconstruct a signal,
you must sample it at **at least twice** its highest frequency component.

```
f_s ≥ 2 × f_signal
```

- When this is satisfied → signal is reconstructed faithfully
- When this is violated → **aliasing** occurs (a false lower-frequency
  signal appears in the reconstruction)

---

## Tech Stack

| Layer    | Technology              |
|----------|-------------------------|
| Backend  | Python 3, Flask         |
| Graphing | Matplotlib, NumPy, SciPy|
| Frontend | HTML5, CSS3, Vanilla JS |
=======
# sampling_aliasing_simulator
A Python GUI project demonstrating sampling and aliasing using signal visualization.
>>>>>>> c27690f86083eb5462d8024d6ab7ac912ef5ece2
