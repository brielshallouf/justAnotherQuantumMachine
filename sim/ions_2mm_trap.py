"""Ten ions in the 2 mm blade trap: an idealized estimate, not a validated simulation.

Assumes perfect alignment, perfect vacuum, steady cooling (a simple drag) and
ions that start inside the trap. Needs numpy.  Run: python ions_2mm_trap.py
"""
import numpy as np

E = 1.602e-19          # C
AMU = 1.6605e-27       # kg
COULOMB = 2.307e-28    # e^2 / (4 pi eps0), J m
R0 = 2e-3              # m, axis to blade edge
Z_END = 5e-3           # m, center to each end electrode
KAPPA = 0.915          # field factor from a separate 3D field estimate

IONS = {               # mass (u), drive (Hz), axial frequency (Hz), drag (1/s)
    "Ca-40": (39.96, 3.0e6, 45.8e3, 3e4),
    "Ba-138": (137.9, 1.6e6, 24.7e3, 3e4),
}


def run(ion, volts, n=10, t_us=900, temp=700, spread=0.5e-3, seed=0):
    mass, f, fz, drag = IONS[ion]
    m, w = mass * AMU, 2 * np.pi * f
    q = KAPPA * 2 * E * volts / (m * R0**2 * w**2)
    wz2, k = (2 * np.pi * fz) ** 2, q * w * w / 2
    rng = np.random.default_rng(seed)
    x = rng.normal(0, spread, (n, 3))
    v = rng.normal(0, np.sqrt(1.38e-23 * temp / m), (n, 3))
    dt, alive = 1 / (f * 60), np.ones(n, bool)
    for i in range(int(t_us * 1e-6 / dt)):
        c = k * np.cos(w * i * dt)
        a = np.stack([x[:, 0] * (c + wz2 / 2), x[:, 1] * (-c + wz2 / 2), -x[:, 2] * wz2], 1) - drag * v
        d = x[:, None] - x[None]
        r2 = (d**2).sum(-1) + np.eye(n) * 1e9
        a += COULOMB / m * (d / (r2**1.5)[..., None] * alive[None, :, None]).sum(1)
        v = (v + a * dt) * alive[:, None]
        x = x + v * dt
        alive &= ~((np.hypot(x[:, 0], x[:, 1]) > R0) | (abs(x[:, 2]) > Z_END))
        if not alive.any():
            break
    z = np.sort(x[alive, 2]) * 1e6
    off = np.hypot(x[alive, 0], x[alive, 1]).max() * 1e6 if alive.any() else float("nan")
    gap = np.diff(z).min() if alive.sum() > 1 else float("nan")
    depth = KAPPA * q * volts / 8
    return q, depth, q * f / 2.828, int(alive.sum()), gap, off


if __name__ == "__main__":
    for ion in IONS:
        print(f"\n{ion} at {IONS[ion][1] / 1e6:g} MHz")
        for volts in (15, 30, 50, 75, 100):
            r = [run(ion, volts, seed=s) for s in range(3)]
            print(f"{volts:4d} V peak  q={r[0][0]:.2f}  depth={r[0][1]:.2f} eV  sideways={r[0][2] / 1e3:.0f} kHz  "
                  f"held={sum(k[3] for k in r)}/30  gap={[round(float(k[4]), 1) for k in r]} um  "
                  f"off-axis={[round(float(k[5]), 1) for k in r]} um", flush=True)
