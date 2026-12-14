"""Incontro 6 - dodecaedro e icosaedro: controlli con le coordinate auree.

Si verificano con i numeri, in pochi secondi:
  - gli spigoli dell'icosaedro (tre rettangoli aurei) sono lunghi 2;
  - quelli del dodecaedro (cubo con i tetti) sono lunghi 2/phi;
  - i due solidi hanno lo stesso raggio intermedio (phi) e R * r' = d^2;
  - il problema guida: inscritti nella stessa sfera, hanno la stessa sfera
    inscritta, facce nella stessa circonferenza, volume/superficie uguale.
Volume e superficie li dà scipy (ConvexHull.volume, ConvexHull.area).
"""
import numpy as np
from solidi import ICOSAEDRO, DODECAEDRO, PHI, facce, spigoli

def raggi(P):
    F, h = facce(P)
    S = spigoli(P)
    R = np.linalg.norm(P[0])
    d = np.linalg.norm((P[S[0][0]] + P[S[0][1]]) / 2)
    r = abs(h.equations[0][3])                       # distanza del piano di una faccia
    lato = np.linalg.norm(P[S[0][0]] - P[S[0][1]])
    return dict(lato=lato, R=R, d=d, r=r, volume=h.volume, area=h.area)

I, D = raggi(ICOSAEDRO), raggi(DODECAEDRO)
for nome, X in (("icosaedro", I), ("dodecaedro", D)):
    print(f"{nome:11} spigolo {X['lato']:.6f}  R {X['R']:.6f}  d {X['d']:.6f}  r {X['r']:.6f}")
print(f"\nphi = {PHI:.6f},  2/phi = {2/PHI:.6f}")
print(f"R_icosaedro * r_dodecaedro = {I['R'] * D['r']:.6f}   R_dodecaedro * r_icosaedro = {D['R'] * I['r']:.6f}   d^2 = {PHI**2:.6f}")

print("\nIl problema guida (stessa sfera circoscritta, R = 1):")
for nome, X in (("icosaedro", I), ("dodecaedro", D)):
    k = 1 / X["R"]
    r = X["r"] * k
    print(f"  {nome:11} r = {r:.6f}   raggio della circonferenza di una faccia = {np.sqrt(1 - r*r):.6f}"
          f"   volume/superficie = {X['volume'] * k**3 / (X['area'] * k**2):.6f}")
