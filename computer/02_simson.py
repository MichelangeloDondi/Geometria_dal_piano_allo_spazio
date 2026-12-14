"""Incontro 2 - dal controllo numerico a una formula nuova.

Retta di Simson: se P sta sulla circonferenza circoscritta ad ABC, i piedi delle
perpendicolari da P ai tre lati sono allineati. Qui il computer fa due cose.
  1. Controlla l'enunciato su 1000 triangoli e punti a caso (verifica, non prova).
  2. Fa vedere che cosa succede se P NON sta sulla circonferenza: l'area del
     triangolo dei piedi (triangolo pedale) cresce in modo regolare con la
     distanza di P dal centro. Dai numeri si indovina la formula
         area(pedale) = |R^2 - OP^2| / (4 R^2) * area(ABC),
     che contiene Simson come caso particolare (OP = R). Dimostrarla è un
     bell'esercizio; il computer serve a trovarla e a crederci.
"""
import numpy as np

rng = np.random.default_rng(7)

def piede(P, Q, R):
    u = R - Q
    return Q + (P - Q) @ u / (u @ u) * u

def area(X, Y, Z):
    (u1, u2), (w1, w2) = Y - X, Z - X
    return abs(u1 * w2 - u2 * w1) / 2

peggiore, rapporti = 0.0, []
for _ in range(1000):
    ang = rng.uniform(0, 2 * np.pi, 3)
    A, B, C = (np.array([np.cos(t), np.sin(t)]) for t in ang)      # R = 1, centro O = 0
    rho, th = rng.uniform(0, 2), rng.uniform(0, 2 * np.pi)
    P = rho * np.array([np.cos(th), np.sin(th)])
    D, E, F = piede(P, B, C), piede(P, C, A), piede(P, A, B)
    rapporti.append((rho, area(D, E, F) / area(A, B, C)))
    # Simson: lo stesso P portato sulla circonferenza
    Pc = P / rho
    D, E, F = piede(Pc, B, C), piede(Pc, C, A), piede(Pc, A, B)
    peggiore = max(peggiore, area(D, E, F))

print("Simson su 1000 casi a caso: area massima del triangolo dei piedi =", f"{peggiore:.1e}")
print("(zero a meno degli errori di arrotondamento del calcolatore)\n")
print("  OP      area(pedale)/area(ABC)    |1 - OP^2|/4")
for rho, r in sorted(rapporti)[::125]:
    print(f"  {rho:5.3f}   {r:20.6f}      {abs(1 - rho**2) / 4:12.6f}")
