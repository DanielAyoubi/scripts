import numpy as np
import matplotlib.pyplot as plt

# --- Stokes-Einstein constants ---
kB = 1.380649e-23  # J/K
T = 298.15  # K
r = 7.0e-10  # [Ru(phen)3]2+ hydrodynamic radius ~7 Å

# --- Sucrose viscosity digitized from Fig. 9b (orange parametrization) ---
RH = np.array([25, 30, 40, 50, 60, 70, 80, 90, 95, 100])
log_eta = np.array([10.0, 8.5, 6.0, 4.2, 2.8, 1.6, 0.4, -1.2, -2.0, -3.0])
eta = 10.0**log_eta  # Pa s
D = kB * T / (6 * np.pi * eta * r)  # m^2/s

# --- Particle radii (center -> surface distance) ---
radii = np.array([50e-9, 500e-9, 5e-6, 50e-6])  # diameters 100 nm ... 100 µm
labels = ["100 nm", "1 µm", "10 µm", "100 µm"]

# characteristic 3D diffusion time
tau = radii[:, None] ** 2 / (6 * D[None, :])  # shape (n_radii, n_RH)


# --- pretty printing ---
def human(t):
    if t < 1e-3:
        return f"{t * 1e3:.2f} ms"
    if t < 60:
        return f"{t:.2f} s"
    if t < 3600:
        return f"{t / 60:.2f} min"
    if t < 86400:
        return f"{t / 3600:.2f} h"
    if t < 86400 * 365:
        return f"{t / 86400:.2f} d"
    return f"{t / (86400 * 365):.2e} yr"


print(f"{'RH%':>4} " + " ".join(f"{l:>14}" for l in labels))
for j, rh in enumerate(RH):
    row = " ".join(f"{human(tau[i, j]):>14}" for i in range(len(radii)))
    print(f"{rh:4d} {row}")

# --- plot ---
fig, ax = plt.subplots(figsize=(8, 5.5))
colors = plt.cm.viridis(np.linspace(0.1, 0.85, len(radii)))
for i, lab in enumerate(labels):
    ax.semilogy(RH, tau[i], "o-", color=colors[i], lw=2, label=f"particle {lab}")

for y, txt in [
    (1, "1 s"),
    (60, "1 min"),
    (3600, "1 h"),
    (86400, "1 day"),
    (86400 * 365, "1 yr"),
]:
    ax.axhline(y, color="gray", ls=":", lw=0.7)
    ax.text(100.5, y, txt, fontsize=8, va="center", color="gray")

ax.set_xlabel("Relative Humidity / %")
ax.set_ylabel(r"Center-to-surface diffusion time $\tau = R^2/(6D)$ / s")
ax.set_title(r"[Ru(phen)$_3$]$^{2+}$ diffusion in sucrose particles")
ax.grid(alpha=0.3, which="both")
ax.legend(loc="upper right")
ax.set_xlim(20, 102)
plt.tight_layout()
plt.savefig("sucrose_particle_diffusion.png", dpi=150)
plt.show()
