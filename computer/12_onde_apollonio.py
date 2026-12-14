"""Incontro 12 - interferenza e problema di Apollonio.

Parte 1. Due sorgenti di onde in fase (due altoparlanti, due fenditure): in un
punto P le onde si sommano. Il massimo si ha dove la differenza dei cammini
PS1 - PS2 è un multiplo della lunghezza d'onda: rami di iperbole con fuochi
nelle sorgenti. Il computer disegna l'intensità e le iperbole.

Parte 2. Problema di Apollonio: le circonferenze tangenti a tre circonferenze
date. Si scrivono le tre condizioni di tangenza come equazioni e si risolvono
numericamente (scipy.optimize.fsolve) partendo da molti punti a caso; si
tengono le soluzioni distinte. Per tre cerchi esterni l'uno all'altro sono 8.
Il computer le trova tutte, ma non dice perché sono 8: per questo serve la
geometria (inversione e centri di similitudine, incontro 12).
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve

lam, S1, S2 = 1.0, np.array([-2.0, 0.0]), np.array([2.0, 0.0])
x, y = np.meshgrid(np.linspace(-8, 8, 600), np.linspace(-6, 6, 450))
r1, r2 = np.hypot(x - S1[0], y - S1[1]), np.hypot(x - S2[0], y - S2[1])
intensita = np.cos(np.pi * (r1 - r2) / lam) ** 2                     # somma di due onde uguali

cerchi = np.array([[0.0, 0.0, 1.0], [5.0, 1.0, 1.5], [2.0, 5.0, 0.8]])    # centro x, y, raggio
soluzioni = []
rng = np.random.default_rng(12)
for _ in range(400):
    segni = rng.choice([-1, 1], 3)
    def eq(v):
        cx, cy, r = v
        return [np.hypot(cx - a, cy - b) - abs(r + s * q) for (a, b, q), s in zip(cerchi, segni)]
    v, info, ok, _ = fsolve(eq, rng.uniform([-5, -5, 0.1], [10, 10, 8]), full_output=True)
    if ok == 1 and v[2] > 0 and max(abs(np.array(eq(v)))) < 1e-9:
        if all(np.linalg.norm(v - w) > 1e-6 for w in soluzioni):
            soluzioni.append(v)
print("Apollonio: circonferenze tangenti trovate =", len(soluzioni))
for v in sorted(soluzioni, key=lambda v: v[2]):
    print(f"  centro ({v[0]:7.3f}, {v[1]:7.3f})   raggio {v[2]:.3f}")

fig, ax = plt.subplots(1, 2, figsize=(12, 5))
ax[0].imshow(intensita, extent=(-8, 8, -6, 6), origin="lower", cmap="gray")
ax[0].plot(*np.array([S1, S2]).T, "ro"); ax[0].set_title("interferenza: le frange sono iperboli")
t = np.linspace(0, 2 * np.pi, 200)
for (a, b, q) in cerchi:
    ax[1].plot(a + q * np.cos(t), b + q * np.sin(t), "k", lw=2)
for (a, b, q) in soluzioni:
    ax[1].plot(a + q * np.cos(t), b + q * np.sin(t), lw=0.8)
ax[1].set_aspect("equal"); ax[1].set_title(f"Apollonio: {len(soluzioni)} soluzioni")
plt.savefig("12_onde_apollonio.png", dpi=120); plt.show()
