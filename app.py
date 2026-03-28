"""
app.py - Sampling & Aliasing Visualizer
Flask backend that generates signal plots using Matplotlib.
"""

import os
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend (no display needed)
import matplotlib.pyplot as plt
from flask import Flask, render_template, request, jsonify
from scipy import interpolate

# ── App Setup ────────────────────────────────────────────────────────────────
app = Flask(__name__)

# Ensure the static folder exists for saving graph images
os.makedirs("static", exist_ok=True)


# ── Helper: Generate and Save Graph ──────────────────────────────────────────
def generate_graph(signal_freq: float, sampling_rate: float) -> None:
    """
    Build a 3-panel Matplotlib figure:
      1. Original continuous sine wave
      2. Sampled points overlaid on the original
      3. Reconstructed signal via cubic interpolation

    Saves the figure to static/signal_plot.png.
    """

    # ── Time axis for the "continuous" signal (high-resolution) ──────────────
    t_continuous = np.linspace(0, 1, 3000)          # 1 second, 3000 points
    original_signal = np.sin(2 * np.pi * signal_freq * t_continuous)

    # ── Sampled points ────────────────────────────────────────────────────────
    n_samples = int(sampling_rate)                   # number of samples in 1 s
    t_sampled = np.linspace(0, 1, n_samples, endpoint=False)
    sampled_values = np.sin(2 * np.pi * signal_freq * t_sampled)

    # ── Reconstruct via cubic spline interpolation ────────────────────────────
    if n_samples >= 3:
        # CubicSpline needs at least 3 data points
        cubic_spline = interpolate.CubicSpline(t_sampled, sampled_values)
        reconstructed = cubic_spline(t_continuous)
    elif n_samples == 2:
        # Fall back to linear interpolation for 2 points
        reconstructed = np.interp(t_continuous, t_sampled, sampled_values)
    else:
        # Not enough points — flat line
        reconstructed = np.zeros_like(t_continuous)

    # ── Nyquist check ─────────────────────────────────────────────────────────
    nyquist_ok = sampling_rate >= 2 * signal_freq

    # ── Figure styling (dark oscilloscope theme) ──────────────────────────────
    BG       = "#0a0e17"
    PANEL_BG = "#111827"
    GRID_CLR = "#1e2d3d"
    ORIG_CLR = "#38bdf8"   # sky blue   – original signal
    SAMP_CLR = "#fb923c"   # orange     – sampled points
    REC_CLR  = "#4ade80"   # green      – reconstructed signal
    TEXT_CLR = "#cbd5e1"
    AXIS_CLR = "#334155"

    fig, axes = plt.subplots(3, 1, figsize=(11, 8), dpi=110)
    fig.patch.set_facecolor(BG)
    fig.subplots_adjust(hspace=0.62, left=0.08, right=0.97, top=0.90, bottom=0.06)

    panel_titles = [
        "[1] ORIGINAL SIGNAL  (continuous sine wave)",
        "[2] SAMPLED POINTS  (discrete samples taken)",
        "[3] RECONSTRUCTED SIGNAL  (cubic interpolation)"
    ]
    panel_colors = [ORIG_CLR, SAMP_CLR, REC_CLR]

    # Style all three axes
    for ax, title, color in zip(axes, panel_titles, panel_colors):
        ax.set_facecolor(PANEL_BG)
        ax.tick_params(colors=TEXT_CLR, labelsize=7.5)
        for spine in ax.spines.values():
            spine.set_color(AXIS_CLR)
            spine.set_linewidth(0.8)
        ax.set_ylabel("Amplitude", color=TEXT_CLR, fontsize=8, labelpad=5)
        ax.set_xlim(0, 1)
        ax.set_ylim(-1.6, 1.6)
        ax.grid(True, color=GRID_CLR, linewidth=0.7, linestyle="--", alpha=0.9)
        ax.axhline(0, color=AXIS_CLR, linewidth=0.9)
        ax.set_title(title, color=color, fontsize=8.5,
                     fontweight="bold", pad=7, loc="left",
                     fontfamily="monospace")

    # ── Panel 1: Original continuous signal ───────────────────────────────────
    axes[0].plot(t_continuous, original_signal,
                 color=ORIG_CLR, linewidth=1.8, zorder=3)
    axes[0].fill_between(t_continuous, original_signal, 0,
                         color=ORIG_CLR, alpha=0.07)

    # ── Panel 2: Sampled points on faded original ─────────────────────────────
    axes[1].plot(t_continuous, original_signal,
                 color=ORIG_CLR, linewidth=0.8, alpha=0.2, linestyle="--", zorder=2)

    # Draw vertical stem lines manually for cleaner styling
    for t_s, v_s in zip(t_sampled, sampled_values):
        axes[1].plot([t_s, t_s], [0, v_s],
                     color=SAMP_CLR, linewidth=1.0, alpha=0.6, zorder=3)

    # Draw sample dots on top
    axes[1].scatter(t_sampled, sampled_values,
                    color=SAMP_CLR, s=28, zorder=4,
                    edgecolors="#fef3c7", linewidths=0.4)

    # ── Panel 3: Reconstructed vs original ────────────────────────────────────
    axes[2].plot(t_continuous, original_signal,
                 color=ORIG_CLR, linewidth=0.8, alpha=0.25,
                 linestyle="--", label="Original (ref)", zorder=2)
    axes[2].plot(t_continuous, reconstructed,
                 color=REC_CLR, linewidth=1.8, label="Reconstructed", zorder=3)
    axes[2].fill_between(t_continuous, reconstructed, 0,
                         color=REC_CLR, alpha=0.07)

    legend = axes[2].legend(fontsize=7.5, facecolor=PANEL_BG,
                            edgecolor=AXIS_CLR, labelcolor=TEXT_CLR,
                            loc="upper right")
    legend.get_frame().set_alpha(0.85)

    # ── Super-title ────────────────────────────────────────────────────────────
    status_icon  = "✓" if nyquist_ok else "✗"
    status_label = "NYQUIST SATISFIED" if nyquist_ok else "ALIASING DETECTED"
    status_color = REC_CLR if nyquist_ok else "#f87171"

    fig.text(0.08, 0.955,
             f"  f = {signal_freq} Hz     fs = {sampling_rate} Hz"
             f"     Nyquist Min = {2*signal_freq} Hz",
             color=TEXT_CLR, fontsize=9, fontfamily="monospace", va="top")

    fig.text(0.97, 0.955,
             f"{status_icon}  {status_label}",
             color=status_color, fontsize=9.5, fontweight="bold",
             fontfamily="monospace", va="top", ha="right")

    # ── Save ──────────────────────────────────────────────────────────────────
    plt.savefig("static/signal_plot.png",
                facecolor=BG, bbox_inches="tight", dpi=110)
    plt.close(fig)


# ── Routes ────────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    """Serve the main HTML page."""
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    """
    Receive JSON {frequency, sampling_rate} from the frontend,
    generate the graph, and return the image URL + Nyquist status.
    """
    data          = request.get_json()
    signal_freq   = float(data.get("frequency", 5))
    sampling_rate = float(data.get("sampling_rate", 20))

    # Clamp values to safe ranges
    signal_freq   = max(1, min(signal_freq, 30))
    sampling_rate = max(2, min(sampling_rate, 100))

    # Generate and save the graph
    generate_graph(signal_freq, sampling_rate)

    # Nyquist criteria
    nyquist_ok = sampling_rate >= 2 * signal_freq

    return jsonify({
        "image_url"    : "/static/signal_plot.png",
        "nyquist_ok"   : nyquist_ok,
        "nyquist_freq" : 2 * signal_freq,
        "sampling_rate": sampling_rate,
        "signal_freq"  : signal_freq
    })


# ── Entry Point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
