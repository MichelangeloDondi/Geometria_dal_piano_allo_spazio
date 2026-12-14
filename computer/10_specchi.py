"""Incontro 10 - specchio parabolico e specchio sferico, raggio per raggio.

Raggi paralleli all'asse colpiscono uno specchio e si riflettono con la legge
di Erone (angolo di incidenza = angolo di riflessione, rispetto alla normale).
Per la parabola y = x^2/(4f) tutti i raggi riflessi passano per il fuoco (0, f).
Per la circonferenza di raggio 2f (stessa curvatura al centro) no: i raggi
lontani dall'asse tagliano l'asse più in basso. È l'aberrazione sferica, e
la curva disegnata dai raggi riflessi (la caustica) si vede nella tazza del caffè.
"""
import numpy as np
import matplotlib.pyplot as plt

f = 1.0

def riflesso(punto, normale):
    d = np.array([0.0, -1.0])                                # i raggi scendono dall'alto
    n = normale / np.linalg.norm(normale)
    return punto, d - 2 * (d @ n) * n

def specchio(tipo, x):
    if tipo == "parabola":
        return np.array([x, x * x / (4 * f)]), np.array([-x / (2 * f), 1.0])
    R = 2 * f                                                 # circonferenza di centro (0, R)
    y = R - np.sqrt(R * R - x * x)
    return np.array([x, y]), np.array([0.0, R]) - np.array([x, y])

fig, ax = plt.subplots(1, 2, figsize=(11, 5))
for k, tipo in enumerate(("parabola", "circonferenza")):
    print(tipo)
    for x in np.linspace(-1.8, 1.8, 19):
        if abs(x) < 1e-9:
            continue
        P, r = riflesso(*specchio(tipo, x))
        t = -P[0] / r[0]                                     # dove il raggio riflesso taglia l'asse x = 0
        if x > 0 and round(x * 5) % 2 == 0:
            print(f"  raggio a distanza {x:.1f} dall'asse: taglia l'asse a quota {P[1] + t * r[1]:.4f}")
        ax[k].plot([x, x, P[0] + 3 * r[0]], [3, P[1], P[1] + 3 * r[1]], lw=0.8)
    xs = np.linspace(-1.9, 1.9, 200)
    ax[k].plot(xs, [specchio(tipo, x)[0][1] for x in xs], "k", lw=2)
    ax[k].plot(0, f, "ro"); ax[k].set_xlim(-2, 2); ax[k].set_ylim(-0.2, 3); ax[k].set_aspect("equal")
    ax[k].set_title(tipo)
plt.savefig("10_specchi.png", dpi=120); plt.show()
