"""Incontro 4 - la lezione di Feynman al computer.

Si integra il moto di un pianeta (forza verso il Sole proporzionale a 1/r^2)
con il metodo di Verlet: piccoli passi di tempo, come i colpi di Newton.
Si disegnano l'orbita e il diagramma delle velocità (l'odografo), e si misura
quanto l'odografo è lontano da una circonferenza (adattata ai minimi quadrati).
Poi si rifà tutto con una forza 1/r^3: l'odografo non è più un cerchio.
"""
import numpy as np
import matplotlib.pyplot as plt

def moto(esponente, r0=(1.0, 0.0), v0=(0.0, 1.2), dt=1e-3, passi=60000):
    r, v = np.array(r0), np.array(v0)
    acc = lambda r: -r / np.linalg.norm(r)**(esponente + 1)        # GM = 1
    R, Vel = [], []
    for _ in range(passi):                                         # velocity Verlet
        v_mezzo = v + 0.5 * dt * acc(r)
        r = r + dt * v_mezzo
        v = v_mezzo + 0.5 * dt * acc(r)
        R.append(r); Vel.append(v)
    return np.array(R), np.array(Vel)

def cerchio(P):                                   # cerchio ai minimi quadrati
    M = np.column_stack([2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))])
    (cx, cy, k), *_ = np.linalg.lstsq(M, (P**2).sum(axis=1), rcond=None)
    rad = np.sqrt(k + cx**2 + cy**2)
    return (cx, cy), rad, np.abs(np.hypot(P[:, 0] - cx, P[:, 1] - cy) - rad).max()

fig, ax = plt.subplots(2, 2, figsize=(9, 9))
for riga, esp in enumerate((2, 3)):
    R, Vel = moto(esp, passi=60000 if esp == 2 else 6000)
    centro, rad, scarto = cerchio(Vel)
    print(f"forza 1/r^{esp}: odografo, centro {np.round(centro, 4)}, raggio {rad:.4f}, "
          f"scarto massimo dal cerchio {scarto:.1e}")
    if esp == 2:
        r = np.linalg.norm(R, axis=1); e_orbita = (r.max() - r.min()) / (r.max() + r.min())
        print(f"   eccentricità dell'orbita {e_orbita:.4f};  O'C / raggio = {np.hypot(*centro) / rad:.4f}")
    ax[riga, 0].plot(R[:, 0], R[:, 1]); ax[riga, 0].plot(0, 0, "o", color="orange")
    ax[riga, 0].set_title(f"orbita, forza 1/r^{esp}"); ax[riga, 0].set_aspect("equal")
    ax[riga, 1].plot(Vel[:, 0], Vel[:, 1]); ax[riga, 1].plot(0, 0, "k+")
    ax[riga, 1].set_title("odografo (velocità da C = origine)"); ax[riga, 1].set_aspect("equal")
plt.tight_layout(); plt.savefig("04_orbita.png", dpi=120); plt.show()
