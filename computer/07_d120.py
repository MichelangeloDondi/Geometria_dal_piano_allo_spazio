"""Incontro 7 - la sfida del D120 risolta dal computer, per controllo.

Si costruiscono i 120 vertici dell'icosidodecaedro troncato (permutazioni
cicliche e cambi di segno di cinque punti), se ne calcola il duale rispetto
alla sfera intermedia (ogni faccia diventa un vertice, a distanza d^2/r) e si
chiede a scipy volume e superficie del D120. Il rapporto deve venire
(5 + 2 sqrt5) / sqrt(31 + 12 sqrt5) = 1,2455... con spigolo 1.
Il computer qui fa in un secondo il conto lungo; la lezione ha mostrato che
bastava una distanza.
"""
import numpy as np
from solidi import PHI, segni_e_cicli, facce

f = PHI
T = np.vstack([segni_e_cicli(p) for p in [(1/f, 1/f, 3+f), (2/f, f, 1+2*f), (1/f, f*f, 3*f-1),
                                          (2*f-1, 2, 2+f), (f, 3, 2*f)]])
T = T * (f / 2)                                     # spigolo 1
F, h = facce(T)
tipi = {}
for fa in F: tipi[len(fa)] = tipi.get(len(fa), 0) + 1
print("icosidodecaedro troncato: V =", len(T), " facce per numero di lati:", tipi)

R = np.linalg.norm(T[0]); d2 = R**2 - 0.25
duale = []
for eq in h.equations:                               # ogni piano n.x + c = 0 dà un vertice
    n, c = eq[:3], eq[3]
    duale.append(n * d2 / (-c))
duale = np.unique(np.round(duale, 9), axis=0)
Fd, hd = facce(duale)
print("D120: V =", len(duale), " F =", len(Fd), " (triangoli:", all(len(x) == 3 for x in Fd), ")")
print(f"volume/superficie al computer: {hd.volume / hd.area:.6f}")
print(f"formula della lezione:         {(5 + 2*5**0.5) / (31 + 12*5**0.5)**0.5:.6f}")
