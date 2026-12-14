"""Incontro 11 - Pascal controllato a caso, e una prospettiva disegnata dal computer.

Parte 1. Sei punti a caso su un'ellisse, presi in un ordine qualsiasi: i tre
punti d'incontro dei lati opposti dell'esagono sono allineati (teorema di
Pascal). Si controllano 1000 esagoni: il determinante dei tre punti, in
coordinate omogenee, è zero a meno degli arrotondamenti.

Parte 2. Una fotocamera "a foro" (la camera oscura dell'incontro 3) proietta
il punto (x, y, z) nel punto (x/z, y/z) dello schermo. Il pavimento a
quadretti diventa una griglia in cui le rette parallele si incontrano nei
punti di fuga, tutti su una retta: l'orizzonte.
"""
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(11)
retta = lambda P, Q: np.cross(np.append(P, 1), np.append(Q, 1))      # retta per due punti
peggiore = 0.0
for _ in range(1000):
    t = rng.uniform(0, 2 * np.pi, 6)
    X = np.column_stack([3 * np.cos(t), 2 * np.sin(t)])               # ellisse x^2/9 + y^2/4 = 1
    L = [retta(X[i], X[(i + 1) % 6]) for i in range(6)]               # i sei lati
    Z = [np.cross(L[i], L[i + 3]) for i in range(3)]                  # lati opposti
    Z = [z / np.linalg.norm(z) for z in Z]
    peggiore = max(peggiore, abs(np.linalg.det(np.array(Z))))
print(f"Pascal su 1000 esagoni a caso: |det| massimo = {peggiore:.1e}")

fig, ax = plt.subplots(figsize=(7, 5))
h = 1.6                                                              # altezza dell'occhio
def foto(x, z):                                                       # punto del pavimento (x, -h, z)
    return x / z, -h / z
for x in range(-6, 7):                                               # rette che si allontanano
    P = np.array([foto(x, z) for z in np.linspace(1, 60, 100)]); ax.plot(*P.T, "C0", lw=0.8)
for z in range(1, 30):                                               # rette trasversali
    P = np.array([foto(x, z) for x in np.linspace(-6, 6, 2)]); ax.plot(*P.T, "C0", lw=0.8)
for x in range(-6, 7):                                               # diagonali: altri punti di fuga
    P = np.array([foto(x + s, 1 + s) for s in np.linspace(0, 40, 50)]); ax.plot(*P.T, "C3", lw=0.5)
ax.axhline(0, color="k", lw=1); ax.text(-1.4, 0.03, "orizzonte")
ax.set_xlim(-1.5, 1.5); ax.set_ylim(-1.7, 0.4); ax.set_aspect("equal")
plt.savefig("11_prospettiva.png", dpi=120); plt.show()
