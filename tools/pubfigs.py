"""Illustrations for the Publications page (stress-detection papers).
Synthetic signals drawn to show each paper's method; they are not results from the papers.
Run with: python pubfigs.py OUTDIR"""
import sys, numpy as np, pywt, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

out = sys.argv[1]
rng = np.random.default_rng(7)
fs = 64
t = np.arange(0, 8, 1 / fs)

def ppg(t, hr=72, stress=0.0):
    f = hr / 60 * (1 + 0.35 * stress)
    ph = 2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.25 * t)
    beat = np.maximum(0, np.sin(ph)) ** 1.6 + 0.35 * np.maximum(0, np.sin(2 * ph - 1.1)) ** 2
    return beat + 0.15 * np.sin(2 * np.pi * 0.25 * t) + 0.03 * rng.standard_normal(t.size)

def scalogram(x, cmap, ax):
    scales = np.geomspace(2, 96, 90)
    c, _ = pywt.cwt(x - x.mean(), scales, "morl")
    ax.imshow(np.abs(c), aspect="auto", cmap=cmap, origin="upper")
    ax.set_axis_off()

def fig(w=6.4, h=4.0):
    f = plt.figure(figsize=(w, h), dpi=120)
    f.patch.set_facecolor("white")
    return f

def save(f, name):
    f.savefig(f"{out}/{name}.png", facecolor=f.get_facecolor())
    plt.close(f)

def label(f, txt, y=0.04, c="#2b3a4f"):
    f.text(0.5, y, txt, ha="center", va="bottom", fontsize=11, color=c, family="DejaVu Sans")

def nn_blocks(ax, x0, y0, colors, widths, heights, gap=0.03):
    x = x0
    for c, w, h in zip(colors, widths, heights):
        ax.add_patch(FancyBboxPatch((x, y0 - h / 2), w, h, boxstyle="round,pad=0.004,rounding_size=0.01",
                                    fc=c, ec="white", lw=1.2))
        x += w + gap
    return x

# 1. Multimodal fusion: PPG, GSR, ACC fused into one 2D image (Springer SIVP 2025)
f = fig()
ax = f.add_axes([0.04, 0.2, 0.42, 0.72]); ax.set_axis_off()
p = ppg(t[:256]); g = 0.6 + 0.4 * np.tanh((t[:256] - 2) * 1.2) + 0.02 * rng.standard_normal(256)
a = 0.5 * np.sin(2 * np.pi * 1.7 * t[:256]) * np.exp(-((t[:256] - 2.5) ** 2)) + 0.05 * rng.standard_normal(256)
for k, (s, c, n) in enumerate([(p, "#2f7fd8", "PPG"), (g, "#2fae6a", "GSR"), (a, "#e0a100", "ACC")]):
    s = (s - s.min()) / (np.ptp(s) + 1e-9)
    ax.plot(np.arange(256), s * 0.8 + (2 - k) * 1.1, color=c, lw=1.8)
    ax.text(-8, (2 - k) * 1.1 + 0.4, n, ha="right", va="center", fontsize=11, color=c, weight="bold")
ax.set_xlim(-40, 260)
ax2 = f.add_axes([0.56, 0.2, 0.4, 0.72]); ax2.set_axis_off()
rows = []
for s in (p, g, a):
    s = (s - s.min()) / (np.ptp(s) + 1e-9)
    rows.append(s.reshape(16, 16))
img = np.stack([rows[0], rows[1], rows[2]], axis=-1)
img = np.kron(img, np.ones((8, 8, 1)))
ax2.imshow(0.15 + 0.85 * img, interpolation="nearest")
f.text(0.505, 0.56, "→", fontsize=28, ha="center", va="center", color="#2b3a4f")
label(f, "1D signals fused into one 2D image for a CNN")
save(f, "pub_fusion")

# 2. Real-time on a microcontroller (IEEE ICEE 2024)
f = fig()
ax = f.add_axes([0.05, 0.22, 0.55, 0.7]); scalogram(ppg(t, stress=0.6), "inferno", ax)
ax2 = f.add_axes([0.63, 0.22, 0.34, 0.7]); ax2.set_axis_off(); ax2.set_xlim(0, 1); ax2.set_ylim(0, 1)
ax2.add_patch(FancyBboxPatch((0.12, 0.18), 0.76, 0.64, boxstyle="round,pad=0.01,rounding_size=0.06", fc="#1d2736", ec="#0d1520"))
for i in range(6):
    for side in (0.08, 0.88):
        ax2.add_patch(Rectangle((side, 0.25 + i * 0.09), 0.04, 0.04, fc="#c9ced3"))
ax2.text(0.5, 0.56, "CNN", ha="center", va="center", color="white", fontsize=16, weight="bold")
ax2.text(0.5, 0.36, "MCU", ha="center", va="center", color="#9fb3c8", fontsize=11)
label(f, "Wavelet scalogram classified on a small microcontroller")
save(f, "pub_mcu")

# 3. CWT + VGG16 (ICCIA 2023)
f = fig()
ax = f.add_axes([0.04, 0.22, 0.42, 0.7]); scalogram(ppg(t, stress=0.3), "viridis", ax)
ax2 = f.add_axes([0.5, 0.22, 0.48, 0.7]); ax2.set_axis_off(); ax2.set_xlim(0, 1); ax2.set_ylim(0, 1)
cols = ["#3b6fb6"] * 2 + ["#4a86c8"] * 2 + ["#5b9bd5"] * 3 + ["#7fb2e0"] * 3 + ["#a9cbee"] * 3 + ["#f0a33a"] * 3
hts = [0.8] * 2 + [0.68] * 2 + [0.56] * 3 + [0.44] * 3 + [0.32] * 3 + [0.2, 0.14, 0.08]
nn_blocks(ax2, 0.02, 0.5, cols, [0.04] * 16, hts, gap=0.019)
label(f, "Scalogram into a VGG16 network")
save(f, "pub_vgg")

# 4. Wavelet-based analysis with CNNs (RSI ICRoM 2023): calm vs stress scalograms
f = fig()
ax = f.add_axes([0.04, 0.24, 0.44, 0.66]); scalogram(ppg(t, stress=0.0), "magma", ax)
ax2 = f.add_axes([0.52, 0.24, 0.44, 0.66]); scalogram(ppg(t, stress=1.0), "magma", ax2)
f.text(0.26, 0.92, "calm", ha="center", fontsize=11, color="#2b3a4f")
f.text(0.74, 0.92, "stress", ha="center", fontsize=11, color="#c0392b")
label(f, "Wavelet maps of PPG for a CNN classifier")
save(f, "pub_wavelet")

# 5. CNN-MLP network (ICBME 2022)
f = fig()
ax = f.add_axes([0.03, 0.2, 0.94, 0.72]); ax.set_axis_off(); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
x = np.linspace(0.02, 0.3, 300); s = ppg(np.linspace(0, 4, 300))
ax.plot(x, 0.5 + 0.28 * (s - s.mean()) / s.std() / 2.5, color="#2f7fd8", lw=2)
end = nn_blocks(ax, 0.36, 0.5, ["#2f6fb6", "#3f84cc", "#5a9bdc", "#7db3e8"], [0.05] * 4, [0.8, 0.62, 0.46, 0.32], gap=0.03)
for i, n in enumerate([6, 4, 2]):
    xx = end + 0.05 + i * 0.1
    for j in range(n):
        ax.add_patch(plt.Circle((xx, 0.5 + (j - (n - 1) / 2) * 0.1), 0.025, fc="#f0a33a" if i == 2 else "#9fc2e8", ec="white"))
label(f, "PPG into a combined CNN + MLP network")
save(f, "pub_cnnmlp")

# 6. CNN on raw PPG (RSI ICRoM 2022): normal vs stressful segment
f = fig()
ax = f.add_axes([0.04, 0.22, 0.92, 0.68]); ax.set_axis_off()
tt = np.linspace(0, 10, 900); s = np.where(tt < 5, ppg(tt, stress=0), ppg(tt, stress=1.0))
ax.axvspan(0, 5, color="#e3f1e8"); ax.axvspan(5, 10, color="#fbe3df")
ax.plot(tt, s, color="#1d4f91", lw=1.6)
ax.text(2.5, s.max() * 1.05, "normal", ha="center", color="#2f8a57", fontsize=12)
ax.text(7.5, s.max() * 1.05, "stress", ha="center", color="#c0392b", fontsize=12)
ax.set_xlim(0, 10)
label(f, "Raw PPG segments labelled normal or stress")
save(f, "pub_rawppg")

# 7. Respiratory events from PPG (ICBME 2022)
f = fig()
ax = f.add_axes([0.04, 0.22, 0.92, 0.68]); ax.set_axis_off()
tt = np.linspace(0, 16, 1600)
resp = np.sin(2 * np.pi * 0.22 * tt)
s = ppg(tt) * (1 + 0.25 * resp) + 0.35 * resp
from scipy.signal import find_peaks
pk, _ = find_peaks(s, distance=60)
ax.plot(tt, s, color="#1d4f91", lw=1.3)
ax.plot(tt[pk], s[pk], "o", color="#f0a33a", ms=5)
env = np.interp(tt, tt[pk], s[pk])
ax.plot(tt, env + 0.15, color="#2fae6a", lw=2.4)
rp, _ = find_peaks(env, distance=300)
for r in rp:
    ax.axvline(tt[r], color="#2fae6a", ls=":", lw=1.2)
label(f, "Pulse peaks trace the breathing rhythm")
save(f, "pub_resp")
print("ok")
