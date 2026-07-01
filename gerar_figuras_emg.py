# -*- coding: utf-8 -*-
"""Gera as figuras (PNG) usadas nos slides do eletromiografo."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from scipy import signal

BASE = r"C:\Users\Administrador\Documents\FACULDADE\PRINCÍPIOS DE INSTRUMENTOS BIOMÉDICOS - ELET0093"
IMG = os.path.join(BASE, "img")
os.makedirs(IMG, exist_ok=True)

DARK = "#22283a"; ACCENT = "#2f6f7a"; GRAY = "#444b54"; ORANGE = "#c9832f"; RED = "#b5424a"

def save(fig, name):
    p = os.path.join(IMG, name)
    fig.savefig(p, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("  ->", name)

# 1) Traçado de sinal EMG bruto (burst)
np.random.seed(3)
t = np.linspace(0, 3, 3000)
env = np.zeros_like(t)
for c in (0.8, 1.6, 2.3):
    env += np.exp(-((t - c) ** 2) / (2 * 0.12 ** 2))
emg = np.random.randn(len(t)) * env
fig, ax = plt.subplots(figsize=(8, 2.6))
ax.plot(t, emg, color=ACCENT, linewidth=0.7)
ax.set_xlabel("Tempo (s)", color=GRAY); ax.set_ylabel("Amplitude (mV)", color=GRAY)
ax.set_title("Sinal EMG de superfície — 3 contrações", color=DARK, fontsize=11)
ax.tick_params(labelsize=8); ax.spines[["top", "right"]].set_visible(False)
ax.axhline(0, color="#cccccc", linewidth=0.5)
save(fig, "01_sinal_emg.png")

# 2) Unidade motora (esquema simples)
fig, ax = plt.subplots(figsize=(8, 3.6)); ax.axis("off")
ax.set_xlim(0, 10); ax.set_ylim(0, 5)
# corpo do neurônio
ax.add_patch(mpatches.Circle((1, 4), 0.5, color=ACCENT))
ax.add_patch(mpatches.Circle((1, 4), 0.22, color="white"))
ax.text(1, 3.15, "Motoneurônio", fontsize=9, ha="center", color=DARK, fontweight="bold")
# axônio
ax.annotate("", xy=(5, 4), xytext=(1.5, 4), arrowprops=dict(arrowstyle="-", color=ACCENT, linewidth=2.5))
ax.text(3, 4.25, "axônio", fontsize=8, ha="center", color=GRAY)
# junção neuromuscular
ax.add_patch(mpatches.Circle((5.2, 4), 0.18, color=ORANGE))
ax.text(5.2, 3.4, "junção\nneuromuscular", fontsize=7.5, ha="center", color=GRAY, linespacing=1.2)
# fibras musculares
for i, y in enumerate([1.4, 2.2, 3.0, 3.8, 4.6]):
    ax.add_patch(mpatches.FancyBboxPatch((6, y - 0.12), 3.2, 0.24,
                 boxstyle="round,pad=0,rounding_size=0.1", facecolor="#e8a0a0", edgecolor=RED, linewidth=1))
    ax.plot([5.3, 6], [4, y], color=ORANGE, linewidth=0.8)
ax.text(7.6, 0.8, "Fibras musculares inervadas", fontsize=9, ha="center", color=DARK, fontweight="bold")
ax.text(5, 0.15, "Unidade motora = 1 motoneurônio + todas as fibras que ele controla",
        fontsize=8.5, ha="center", color=GRAY, style="italic")
save(fig, "02_unidade_motora.png")

# 3) Linha do tempo
events = [
    (1904, "Ramón y Cajal", "base do sistema nervoso"),
    (1921, "Sherrington", "1º sistema de EMG global"),
    (1925, "Liddell &\nSherrington", "conceito de\n\"unidade motora\""),
    (1928, "Adrian & Bronk", "agulha concêntrica;\nregistro em humanos"),
    (1932, "Nobel", "Adrian & Sherrington"),
    (1938, "Denny-Brown", "nasce a EMG clínica"),
    (1957, "Henneman", "\"size principle\""),
]
fig, ax = plt.subplots(figsize=(11, 3.4)); ax.axis("off")
n = len(events); ax.set_xlim(-0.5, n - 0.5); ax.set_ylim(-1.6, 1.6)
ax.axhline(0, color=ACCENT, linewidth=2)
for i, (yr, name, desc) in enumerate(events):
    yo = 1 if i % 2 == 0 else -1
    ax.plot([i, i], [0, yo * 0.22], color=ACCENT, linewidth=1.2)
    ax.scatter([i], [0], s=55, color=ACCENT, edgecolor="white", zorder=3, linewidth=1)
    va = "bottom" if yo > 0 else "top"
    ax.text(i, yo * 0.32, str(yr), fontsize=11, fontweight="bold", color=DARK, ha="center", va=va)
    ax.text(i, yo * 0.85, f"{name}\n{desc}", fontsize=7.5, color=GRAY, ha="center", va=va, linespacing=1.25)
save(fig, "03_linha_tempo.png")

# 4) Eletrodo de agulha concêntrica
fig, ax = plt.subplots(figsize=(8, 3.2)); ax.axis("off")
ax.set_xlim(0, 10); ax.set_ylim(-2, 2)
ax.add_patch(mpatches.FancyBboxPatch((1, -0.6), 7, 1.2, boxstyle="round,pad=0,rounding_size=0.05",
             linewidth=2, edgecolor="#7a828c", facecolor="#d8dde1"))
ax.add_patch(mpatches.Polygon([[8, -0.6], [8, 0.6], [9.3, 0]], closed=True, facecolor="#7a828c"))
ax.plot([1.3, 8.6], [0, 0], color=ORANGE, linewidth=3, solid_capstyle="round")
ax.scatter([8.6], [0], color=ORANGE, s=40, zorder=5)
ax.annotate("Cânula de aço\n(referência)", xy=(4, 0.6), xytext=(2.5, 1.6), fontsize=8.5, color=GRAY,
            ha="center", arrowprops=dict(arrowstyle="-", color="#9aa2ab"))
ax.annotate("Fio de cobre 36 AWG (193 μm)\n(registro)", xy=(5, 0), xytext=(2, -1.7), fontsize=8.5, color=GRAY,
            ha="center", arrowprops=dict(arrowstyle="-", color="#9aa2ab"))
ax.annotate("Ponta no músculo", xy=(8.9, 0), xytext=(8, 1.5), fontsize=8.5, color=GRAY,
            ha="center", arrowprops=dict(arrowstyle="-", color="#9aa2ab"))
save(fig, "04_agulha.png")

# 5) Diagrama de blocos (cadeia de sinal)
fig, ax = plt.subplots(figsize=(11, 2.6)); ax.axis("off")
ax.set_xlim(0, 10); ax.set_ylim(0, 2)
blocks = ["Eletrodos\nde superfície", "Pré-amp\nINA128\n(ganho 11,4)", "Passa-alta\n20 Hz\n2ª ordem",
          "Amp 2ª etapa\n(inversor)", "Passa-baixa\n500 Hz\n4ª ordem", "ADC\n2000 Hz"]
bw, gap, x0 = 1.42, 0.15, 0.1
for i, lb in enumerate(blocks):
    x = x0 + i * (bw + gap)
    ax.add_patch(mpatches.FancyBboxPatch((x, 0.5), bw, 1.0, boxstyle="round,pad=0,rounding_size=0.06",
                 linewidth=1.4, edgecolor=ACCENT, facecolor="#eef5f6"))
    ax.text(x + bw / 2, 1.0, lb, fontsize=7.5, color=DARK, ha="center", va="center", linespacing=1.3)
    if i < len(blocks) - 1:
        ax.annotate("", xy=(x + bw + gap - 0.02, 1.0), xytext=(x + bw + 0.02, 1.0),
                    arrowprops=dict(arrowstyle="->", color=ACCENT, linewidth=1.6))
ax.text(5, 0.1, "Ganho total ≈ 2900   •   sinal de entrada: 0–6 mV pico a pico",
        fontsize=8.5, ha="center", color=GRAY, style="italic")
save(fig, "05_blocos.png")

# 6) Resposta em frequência dos filtros
fs = 5000
b_hp, a_hp = signal.butter(2, 20, btype="highpass", fs=fs)
b_lp, a_lp = signal.butter(4, 500, btype="lowpass", fs=fs)
w = np.logspace(0, np.log10(2000), 2000)
_, h_hp = signal.freqz(b_hp, a_hp, worN=w, fs=fs)
_, h_lp = signal.freqz(b_lp, a_lp, worN=w, fs=fs)
mag = 20 * np.log10(np.abs(h_hp * h_lp) + 1e-12)
fig, ax = plt.subplots(figsize=(8, 3.4))
ax.semilogx(w, mag, color=ACCENT, linewidth=2)
ax.axvspan(30, 150, color="#eef5f6", alpha=0.9, zorder=0, label="banda mais útil (30–150 Hz)")
ax.axvline(20, color=ORANGE, ls="--", lw=1, label="20 Hz (passa-alta)")
ax.axvline(500, color=RED, ls="--", lw=1, label="500 Hz (passa-baixa)")
ax.set_xlim(1, 2000); ax.set_ylim(-60, 5)
ax.set_xlabel("Frequência (Hz)", color=GRAY); ax.set_ylabel("Ganho (dB)", color=GRAY)
ax.set_title("Resposta dos filtros (passa-faixa 20–500 Hz)", color=DARK, fontsize=11)
ax.tick_params(labelsize=8); ax.grid(True, which="both", lw=0.4, alpha=0.5)
ax.legend(fontsize=7.5, loc="lower center")
save(fig, "06_filtros.png")

# 7) EMG superfície vs agulha (comparação visual)
fig, axs = plt.subplots(1, 2, figsize=(9, 3.0))
# superfície
ax = axs[0]; ax.axis("off"); ax.set_xlim(0, 5); ax.set_ylim(0, 5)
ax.add_patch(mpatches.FancyBboxPatch((0.5, 1), 4, 1.2, boxstyle="round,pad=0,rounding_size=0.1",
             facecolor="#f0d9c0", edgecolor="#c9832f", linewidth=1.5))  # pele
for xx in (1.5, 3.5):
    ax.add_patch(mpatches.FancyBboxPatch((xx - 0.35, 2.2), 0.7, 0.35, boxstyle="round,pad=0,rounding_size=0.05",
                 facecolor="#9aa2ab", edgecolor=DARK))
ax.text(2.5, 3.4, "EMG de superfície", fontsize=11, ha="center", color=ACCENT, fontweight="bold")
ax.text(2.5, 0.4, "Indolor • reabilitação,\npróteses • menos específico", fontsize=8, ha="center", color=GRAY, linespacing=1.3)
# agulha
ax = axs[1]; ax.axis("off"); ax.set_xlim(0, 5); ax.set_ylim(0, 5)
ax.add_patch(mpatches.FancyBboxPatch((0.5, 1), 4, 1.2, boxstyle="round,pad=0,rounding_size=0.1",
             facecolor="#f0d9c0", edgecolor="#c9832f", linewidth=1.5))
ax.plot([2.5, 2.5], [3.2, 1.4], color="#7a828c", linewidth=3)
ax.scatter([2.5], [1.4], color=ORANGE, s=30, zorder=5)
ax.text(2.5, 3.4, "EMG de agulha", fontsize=11, ha="center", color=ACCENT, fontweight="bold")
ax.text(2.5, 0.4, "Invasivo • diagnóstico\nclínico • alta precisão", fontsize=8, ha="center", color=GRAY, linespacing=1.3)
save(fig, "07_superficie_vs_agulha.png")

# 8) Ruído: notch destrói sinal útil (ilustração)
fig, ax = plt.subplots(figsize=(8, 3.0))
f = np.linspace(0, 500, 1000)
spec = np.exp(-((f - 90) ** 2) / (2 * 45 ** 2))
ax.fill_between(f, spec, color=ACCENT, alpha=0.35, label="energia útil do EMG")
ax.plot(f, spec, color=ACCENT, lw=1.5)
ax.axvspan(48, 62, color=RED, alpha=0.25)
ax.axvline(60, color=RED, ls="--", lw=1.2, label="notch 50/60 Hz (rede)")
ax.annotate("o notch cairia\nbem no meio do\nsinal útil!", xy=(60, 0.7), xytext=(150, 0.75),
            fontsize=8.5, color=RED, arrowprops=dict(arrowstyle="->", color=RED))
ax.set_xlim(0, 500); ax.set_ylim(0, 1.1)
ax.set_xlabel("Frequência (Hz)", color=GRAY); ax.set_ylabel("Energia relativa", color=GRAY)
ax.set_title("Por que NÃO usar filtro notch no EMG", color=DARK, fontsize=11)
ax.tick_params(labelsize=8); ax.spines[["top", "right"]].set_visible(False)
ax.legend(fontsize=8, loc="upper right")
save(fig, "08_notch.png")

print("Figuras geradas em:", IMG)
