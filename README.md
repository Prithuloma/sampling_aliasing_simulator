# Sampling and Aliasing Visualizer

This project is an interactive web application designed to demonstrate the Nyquist-Shannon Sampling Theorem and the effects of sampling on different types of signals. It allows users to visualize how continuous signals are sampled and reconstructed under varying conditions.

---

## Overview

The application provides a graphical interface where users can configure signal parameters such as frequency, sampling rate, noise level, and signal type.

Based on these inputs, the system generates visualizations of:
- The original continuous signal  
- The sampled discrete points  
- The reconstructed signal  

It also evaluates whether the Nyquist criterion is satisfied and indicates the presence of aliasing.

---

## Features

- Interactive parameter control for:
  - Signal frequency  
  - Sampling rate  
  - Noise level  
  - Signal type (Sine, Square, Triangle)  

- Visualization of:
  - Original signal  
  - Sampled points  
  - Reconstructed signal  

- Support for multiple signal types:
  - Sine wave  
  - Square wave  
  - Triangle wave  

- Reconstruction techniques:
  - Cubic spline interpolation for smooth signals  
  - Linear interpolation for piecewise signals  
  - Step reconstruction for square signals  

- Real-time Nyquist condition check  

---

## Concepts Demonstrated

This project helps in understanding key concepts in Digital Signal Processing:

- Sampling of continuous-time signals  
- Nyquist-Shannon Sampling Theorem  
- Aliasing due to undersampling  
- Signal reconstruction from discrete samples  
- Effect of noise on signal quality  

---

## Technology Stack

- Backend: Python (Flask)  
- Numerical Computation: NumPy, SciPy  
- Visualization: Matplotlib  
- Frontend: HTML, CSS, JavaScript  

---

## Project Structure

```
signal_visualizer/
│
├── signal_app/
│   ├── static/
│   │   └── signal_plot.png
│   ├── templates/
│   │   └── index.html
│   ├── app.py
│   └── __pycache__/
│
├── requirements.txt
└── README.md
```

---

## Installation and Setup

1. Clone the repository:
```bash
git clone https://github.com/Prithuloma/sampling_aliasing_simulator.git
cd sampling_aliasing_simulator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open in browser:
```
http://127.0.0.1:5000
```

---

## Usage

- Adjust the signal frequency and sampling rate using the sliders  
- Select the signal type (sine, square, or triangle)  
- Modify the noise level to observe distortion effects  
- Click on **"Generate Visualization"** to update the graphs  
- Observe whether the Nyquist criterion is satisfied and how it affects reconstruction  

---

## Key Improvements

- Added support for multiple signal types  
- Improved reconstruction accuracy using appropriate interpolation methods  
- Enhanced noise handling for better visualization of distortion  
- Improved UI for better interaction and clarity  

---

## Future Enhancements

- Frequency domain (FFT) visualization  
- Real-time animation of sampling  
- Option to export generated plots  
- Additional signal types and filters  

---

## License

This project is developed for educational purposes and can be freely used for learning and academic demonstration.
