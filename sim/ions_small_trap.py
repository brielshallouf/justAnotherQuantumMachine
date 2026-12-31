"""Barium-138 ions in the 0.5 mm blade trap: an idealized estimate, not a validated simulation.

Assumes perfect alignment, perfect vacuum, steady cooling (a simple drag) and ions
that start inside the trap. It does not test entangling, or stray RF along the axis.
Needs numpy.  Run: python ions_small_trap.py
"""
import numpy as np
from concurrent.futures import ProcessPoolExecutor

E, M, COULOMB = 1.602e-19, 137.9 * 1.6605e-27, 2.307e-28
F = 9e6                # Hz, RF drive
W = 2 * np.pi * F
R0, Z_END = 0.5e-3, 1.7e-3   # m, axis to blade edge; center to end electrode
KAPPA = 0.915          # sideways field factor, from a separate 3D field estimate
AXIAL = 0.10987e6      # axial field curvature per volt on both end electrodes, 1/m^2


def run(job):
    volts, n, end_volts, seed = job
    fz = (E * AXIAL * end_volts / M) ** 0.5 / (2 * np.pi)
    q = KAPPA * 2 * E * volts / (M * R0**2 * W**2)
    wz2, k, drag = (2 * np.pi * fz) ** 2, q * W * W / 2, 1e5
    rng = np.random.default_rng(seed)
    x = rng.normal(0, 1.2e-4, (n, 3))
    v = rng.normal(0, np.sqrt(1.38e-23 * 700 / M), (n, 3))
    dt, alive = 1 / (F * 40), np.ones(n, bool)
    for i in range(int(250e-6 / dt)):
        c = k * np.cos(W * i * dt)
        a = np.stack([x[:, 0] * (c + wz2 / 2), x[:, 1] * (-c + wz2 / 2), -x[:, 2] * wz2], 1) - drag * v
        d = x[:, None] - x[None]
        r2 = (d**2).sum(-1) + np.eye(n) * 1e9
        a += COULOMB / M * (d / (r2**1.5)[..., None] * alive[None, :, None]).sum(1)
        v = (v + a * dt) * alive[:, None]
        x = x + v * dt
        alive &= ~((np.hypot(x[:, 0], x[:, 1]) > R0) | (abs(x[:, 2]) > Z_END))
        if not alive.any():
            break
    z = np.sort(x[alive, 2]) * 1e6
    gap = np.diff(z).min() if alive.sum() > 1 else float("nan")
    off = np.hypot(x[alive, 0], x[alive, 1]).max() * 1e6 if alive.any() else float("nan")
    fr = max(0.0, (q * F / 2 / 2**0.5) ** 2 - fz**2 / 2) ** 0.5
    return (f"{volts:4d} V RF  {n:2d} ions  {end_volts:2d} V ends  q={q:.2f}  depth={KAPPA * q * volts / 8:.1f} eV  "
            f"sideways={fr / 1e3:.0f} kHz  along={fz / 1e3:.0f} kHz  held={alive.sum()}/{n}  "
            f"closest={gap:.1f} um  off-axis={off:.1f} um")


if __name__ == "__main__":
    jobs = [(v, 2, 60, s) for v in (50, 100, 200) for s in range(3)]
    jobs += [(v, 10, 15, s) for v in (20, 50, 100, 150, 200) for s in range(3)]
    with ProcessPoolExecutor() as pool:
        for line in pool.map(run, jobs):
            print(line, flush=True)
