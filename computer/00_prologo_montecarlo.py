"""Prologo - il semiellissoide con il metodo Monte Carlo.

Si lanciano N punti a caso nella scatola [-a,a] x [-a,a] x [0,c] e si contano
quelli che cadono dentro il semiellissoide  x^2/a^2 + y^2/a^2 + z^2/c^2 <= 1.
  - frazione di punti dentro  x  volume della scatola  =  stima del volume;
  - media delle quote dei punti dentro                 =  stima del baricentro.
Provate a cambiare a: il baricentro non si muove (lo stiramento orizzontale
non cambia le quote). Provate a cambiare N: l'errore scende come 1/sqrt(N).
Il computer non dimostra niente, ma controlla in un minuto le tre formule.
"""
import numpy as np

rng = np.random.default_rng(2026)

def stima(a, c, N=2_000_000):
    P = rng.uniform([-a, -a, 0], [a, a, c], size=(N, 3))
    dentro = (P[:, 0]**2 + P[:, 1]**2) / a**2 + P[:, 2]**2 / c**2 <= 1
    volume = dentro.mean() * (2 * a) * (2 * a) * c
    zG = P[dentro, 2].mean()
    return volume, zG

print("Il semiellissoide pieno")
for a, c in [(1, 1), (1, 2), (3, 2), (0.5, 2)]:
    vol, zG = stima(a, c)
    print(f"  a = {a:3}, c = {c}:  volume ~ {vol:7.4f}  (2/3 pi a^2 c = {2/3*np.pi*a*a*c:7.4f})"
          f"   z_G ~ {zG:.4f}  (3c/8 = {3*c/8:.4f})")

# Il guscio: i punti fra il semiellissoide e la sua copia ingrandita di lam
print("\nIl guscio sottile (omeoide)")
a, c, N = 1.0, 2.0, 4_000_000
for lam in [1.5, 1.2, 1.05, 1.01]:
    P = rng.uniform([-lam*a, -lam*a, 0], [lam*a, lam*a, lam*c], size=(N, 3))
    q = (P[:, 0]**2 + P[:, 1]**2) / a**2 + P[:, 2]**2 / c**2
    guscio = (q <= lam**2) & (q > 1)
    zG = P[guscio, 2].mean()
    previsto = 3*c/8 * (lam**3 + lam**2 + lam + 1) / (lam**2 + lam + 1)
    print(f"  lambda = {lam:4}:  z_G ~ {zG:.4f}   formula del prologo {previsto:.4f}   (c/2 = {c/2})")
