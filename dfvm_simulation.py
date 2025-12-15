import numpy as np
import matplotlib.pyplot as plt

# ============================================================
# 1. Physical parameters
# ============================================================

lambda0 = 632.8e-9      # Laser wavelength (m)
e = 1e-3               # Thickness of the medium (m)
n0 = 1.5               # Initial refractive index
dn = 1e-5              # Amplitude of refractive index variation (photoelastic effect)

# ============================================================
# 2. Time parameters
# ============================================================

t = np.linspace(0, 1, 1000)   # Time interval (s)

# ============================================================
# 3. Simulation 1: Dynamic Fringe Displacement (v = 2 Hz)
# ============================================================

v0 = 2  # Dynamic speed (Hz)

# Time-dependent refractive index
n_t = n0 + dn * np.sin(2 * np.pi * v0 * t)

# Fringe order variation (remove constant offset for clarity)
m_t = (2 * (n_t - n0) * e) / lambda0

# Fringe velocity (DFVM)
dm_dt = np.gradient(m_t, t)

# ------------------------------------------------------------
# Plot 1: Dynamic Fringe Displacement
# ------------------------------------------------------------

plt.figure(figsize=(10, 4))
plt.plot(t, m_t)
plt.xlabel("Time (s)")
plt.ylabel("Fringe order variation Δm(t)")
plt.title("Dynamic Fringe Displacement")
plt.grid(True)
plt.show()

# ------------------------------------------------------------
# Plot 2: Dynamic Fringe Velocity (DFVM)
# ------------------------------------------------------------

plt.figure(figsize=(10, 4))
plt.plot(t, dm_dt)
plt.xlabel("Time (s)")
plt.ylabel("Fringe velocity dm/dt")
plt.title("Dynamic Fringe Velocity (DFVM)")
plt.grid(True)
plt.show()

# ============================================================
# 4. Simulation 2: Effect of dynamic speed on fringe velocity
# ============================================================

velocities = [1, 2, 4]   # Different dynamic speeds (Hz)

plt.figure(figsize=(10, 6))

for v in velocities:

    n_t = n0 + dn * np.sin(2 * np.pi * v * t)
    m_t = (2 * (n_t - n0) * e) / lambda0
    dm_dt = np.gradient(m_t, t)

    plt.plot(t, dm_dt, label=f"v = {v} Hz")

plt.xlabel("Time (s)")
plt.ylabel("Fringe velocity dm/dt")
plt.title("Effect of Dynamic Speed on Fringe Velocity Amplitude")
plt.legend()
plt.grid(True)
plt.show()
