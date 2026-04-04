import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from flask import Flask, render_template, request, jsonify
from scipy import interpolate
from scipy.signal import square, sawtooth

app = Flask(__name__)
os.makedirs("static", exist_ok=True)


def generate_graph(signal_freq: float, sampling_rate: float, noise: float = 0.0, signal_type: str = "sine") -> None:

    signal_type = signal_type.lower()

    t_continuous = np.linspace(0, 1, 3000)

    if signal_type == "sine":
        original_signal = np.sin(2 * np.pi * signal_freq * t_continuous)
    elif signal_type == "square":
        original_signal = square(2 * np.pi * signal_freq * t_continuous)
    elif signal_type == "triangle":
        original_signal = sawtooth(2 * np.pi * signal_freq * t_continuous, 0.5)
    else:
        original_signal = np.sin(2 * np.pi * signal_freq * t_continuous)

    original_signal = original_signal + noise * 4 * np.random.randn(len(original_signal))

    n_samples = int(sampling_rate)
    t_sampled = np.linspace(0, 1, n_samples, endpoint=False)

    if signal_type == "sine":
        sampled_values = np.sin(2 * np.pi * signal_freq * t_sampled)
    elif signal_type == "square":
        sampled_values = square(2 * np.pi * signal_freq * t_sampled)
    elif signal_type == "triangle":
        sampled_values = sawtooth(2 * np.pi * signal_freq * t_sampled, 0.5)
    else:
        sampled_values = np.sin(2 * np.pi * signal_freq * t_sampled)

    sampled_values = sampled_values + noise * 4 * np.random.randn(len(sampled_values))

    # ✅ ONLY FIXED THIS PART (square reconstruction)
    if signal_type == "sine":
        if n_samples >= 3:
            cubic_spline = interpolate.CubicSpline(t_sampled, sampled_values)
            reconstructed = cubic_spline(t_continuous)
        else:
            reconstructed = np.interp(t_continuous, t_sampled, sampled_values)

    elif signal_type == "square":
        if n_samples >= 2:
            reconstructed = np.zeros_like(t_continuous)
            for i in range(n_samples - 1):
                mask = (t_continuous >= t_sampled[i]) & (t_continuous < t_sampled[i + 1])
                reconstructed[mask] = sampled_values[i]
            reconstructed[t_continuous >= t_sampled[-1]] = sampled_values[-1]
        else:
            reconstructed = np.zeros_like(t_continuous)

    elif signal_type == "triangle":
        if n_samples >= 2:
            reconstructed = np.interp(t_continuous, t_sampled, sampled_values)
        else:
            reconstructed = np.zeros_like(t_continuous)

    else:
        reconstructed = np.interp(t_continuous, t_sampled, sampled_values)

    nyquist_ok = sampling_rate >= 2 * signal_freq

    BG = "#0a0e17"
    PANEL_BG = "#111827"
    GRID_CLR = "#1e2d3d"

    ORIG_CLR = "#ff4da6"
    SAMP_CLR = "#ff9f1c"
    REC_CLR  = "#9b5de5"

    TEXT_CLR = "#cbd5e1"
    AXIS_CLR = "#334155"

    fig, axes = plt.subplots(3, 1, figsize=(11, 8), dpi=110)
    fig.patch.set_facecolor(BG)
    fig.subplots_adjust(hspace=0.6)

    titles = ["Original Signal", "Sampled Points", "Reconstructed Signal"]

    for ax, title, color in zip(axes, titles, [ORIG_CLR, SAMP_CLR, REC_CLR]):
        ax.set_facecolor(PANEL_BG)
        ax.set_xlim(0, 1)
        ax.set_ylim(-1.6, 1.6)
        ax.grid(True, color=GRID_CLR, linestyle="--", alpha=0.8)
        ax.set_title(title, color=color)
        for spine in ax.spines.values():
            spine.set_color(AXIS_CLR)
        ax.tick_params(colors=TEXT_CLR)

    axes[0].plot(t_continuous, original_signal, color=ORIG_CLR, linewidth=2.5)

    axes[1].plot(t_continuous, original_signal, color=ORIG_CLR, alpha=0.2, linestyle="--")
    axes[1].scatter(t_sampled, sampled_values, color=SAMP_CLR, s=30)

    axes[2].plot(t_continuous, original_signal, color=ORIG_CLR, alpha=0.2, linestyle="--")
    axes[2].plot(t_continuous, reconstructed, color=REC_CLR, linewidth=2.5)

    status = "NYQUIST OK" if nyquist_ok else "ALIASING"
    status_color = REC_CLR if nyquist_ok else "#ff4d4d"

    fig.text(0.02, 0.95, f"f={signal_freq}Hz   fs={sampling_rate}Hz", color=TEXT_CLR)
    fig.text(0.85, 0.95, status, color=status_color)

    plt.savefig("static/signal_plot.png")
    plt.close(fig)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():

    data = request.get_json() or {}

    signal_freq = float(data.get("frequency", 5))
    sampling_rate = float(data.get("sampling_rate", 20))
    noise = float(data.get("noise", 0))
    signal_type = data.get("signal_type", "sine")

    generate_graph(signal_freq, sampling_rate, noise, signal_type)

    nyquist_ok = sampling_rate >= 2 * signal_freq

    return jsonify({
        "image_url": "/static/signal_plot.png",
        "nyquist_ok": nyquist_ok
    })


if __name__ == "__main__":
    app.run(debug=True)