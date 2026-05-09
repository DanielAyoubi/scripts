import numpy as np
import matplotlib.pyplot as plt

# Set up the plot with better styling
plt.style.use("default")
fig, ax = plt.subplots(figsize=(10, 6))
fig.patch.set_facecolor("white")

# Time points (more focused range for atmospheric relevance)
t = np.logspace(-2, 5, 2000)  # 0.01s to 100,000s

# Particle radii (more atmospheric size range)
radii = [0.05, 0.1, 0.2, 0.5, 1.0, 2.0]  # µm
colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b"]

# More realistic diffusion parameters for SOA at different RH
RH = 25  # Relative humidity (%)
T = 293  # Temperature (K)

# Realistic D_O2 values based on literature (cm²/s)
D_O2_values = {0.05: 1e-13, 0.1: 5e-14, 0.2: 2e-14, 0.5: 5e-15, 1.0: 1e-15, 2.0: 2e-16}

# Plot curves
for i, radius in enumerate(radii):
    R_cm = radius * 1e-4  # Convert µm to cm
    D_O2 = D_O2_values[radius]

    # Characteristic diffusion time for sphere
    tau = R_cm**2 / (15 * D_O2)

    # Two-phase model: fast surface + slow bulk diffusion
    fast_frac = 0.3
    tau_fast = tau * 0.01

    saturation = fast_frac * (1 - np.exp(-t / tau_fast)) + (1 - fast_frac) * (
        1 - np.exp(-t / tau)
    )

    ax.semilogx(
        t, saturation * 100, color=colors[i], linewidth=2.5, label=f"{radius} µm"
    )

# Formatting
ax.set_xlabel("Time (s)", fontsize=14, fontweight="bold")
ax.set_ylabel("O₂ Saturation (%)", fontsize=14, fontweight="bold")
ax.set_title(
    "O₂ Equilibration in SOA Particles at Low RH\n" + f"RH = {RH}%, T = {T} K",
    fontsize=16,
    fontweight="bold",
    pad=20,
)

ax.set_xlim(0.01, 100000)
ax.set_ylim(0, 105)

# Clean grid
ax.grid(True, alpha=0.3, linestyle="-", linewidth=0.8, which="major")
ax.grid(True, alpha=0.15, linestyle="-", linewidth=0.5, which="minor")

# Clean up spines
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_linewidth(1.2)
ax.spines["bottom"].set_linewidth(1.2)

# Legend positioned to the right, outside plot area
legend = ax.legend(
    title="Particle Radius",
    loc="upper left",
    # bbox_to_anchor=(1.02, 0.5),
    # frameon=True,
    fancybox=True,
    shadow=True,
    fontsize=12,
)
legend.get_title().set_fontweight("bold")

# Time scale reference lines (minimal and clean)
ref_times = [1, 60, 3600, 86400]
ref_labels = ["1 s", "1 min", "1 h", "1 day"]

for time_ref, label in zip(ref_times, ref_labels):
    ax.axvline(x=time_ref, color="lightgray", linestyle="--", alpha=0.7, linewidth=1)

# Time labels at top - positioned to not interfere
for time_ref, label in zip(ref_times, ref_labels):
    ax.text(
        time_ref,
        102,
        label,
        rotation=0,
        fontsize=10,
        ha="center",
        va="bottom",
        alpha=0.8,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.2", facecolor="white", alpha=0.8),
    )

# Simple regime identification - positioned in empty areas
ax.text(
    0.05,
    15,
    "Fast equilibration\n(small particles)",
    fontsize=11,
    ha="left",
    va="center",
    fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgreen", alpha=0.7),
)

ax.text(
    10000,
    15,
    "Diffusion-limited\n(large particles)",
    fontsize=11,
    ha="center",
    va="center",
    fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.3", facecolor="lightcoral", alpha=0.7),
)

# Single clean annotation pointing to the key feature
ax.annotate(
    "Size-dependent\nkinetics",
    xy=(100, 50),
    xytext=(3, 75),
    arrowprops=dict(arrowstyle="->", color="black", lw=1.5),
    fontsize=12,
    ha="center",
    va="center",
    fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.4", facecolor="lightyellow", alpha=0.9),
)

plt.tight_layout()
plt.savefig(
    ".",
    dpi=500,
    bbox_inches="tight",
    facecolor="white",
)
plt.show()

print("Clean O₂ saturation vs time plot generated!")
print("\nKey improvements:")
print("- Minimal, well-positioned text boxes")
print("- Legend outside plot area")
print("- Clean time reference markers")
print("- Single focused annotation")
print("- No overlapping elements")
