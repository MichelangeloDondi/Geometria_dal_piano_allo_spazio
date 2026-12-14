"""Incontro 8 - l'ombra media di un corpo convesso (teorema di Cauchy).

Si fa girare il solido in modo casuale (direzioni uniformi sulla sfera), si
proietta sul piano orizzontale e si misura l'area dell'ombra con l'involucro
convesso dei punti proiettati. La media, su molte direzioni, è un quarto
della superficie: per la sfera è ovvio (pi r^2 = 4 pi r^2 / 4), per gli altri
corpi è il teorema. È il fattore 4 del clima: la Terra intercetta il Sole con
l'area dell'ombra e irraggia con tutta la superficie.
"""
import numpy as np
from scipy.spatial import ConvexHull
from solidi import SOLIDI

rng = np.random.default_rng(8)

def rotazione_casuale():
    q = rng.normal(size=4); q /= np.linalg.norm(q)          # quaternione uniforme
    a, b, c, d = q
    return np.array([[a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)],
                     [2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)],
                     [2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d]])

for nome, P in SOLIDI.items():
    superficie = ConvexHull(P).area
    ombre = [ConvexHull((P @ rotazione_casuale().T)[:, :2]).volume for _ in range(20000)]   # in 2D "volume" = area
    print(f"{nome:11} ombra media {np.mean(ombre):8.4f}   superficie/4 {superficie/4:8.4f}"
          f"   (ombra minima {min(ombre):.3f}, massima {max(ombre):.3f})")
