"""Incontro 8 - geometria e fisica: il teorema di Pitagora nello spazio, dimostrato dall'acqua.

De Gua (1783): in un tetraedro con tre angoli retti nel vertice O, il quadrato dell'area della faccia
opposta e' la somma dei quadrati delle aree delle tre facce rettangole.

La fisica: una scatola chiusa piena d'acqua (o di gas) alla stessa pressione non si muove da sola; le
forze di pressione sulle facce, p * area * normale, si annullano: la somma delle "aree vettoriali" di una
superficie chiusa e' zero. Nell'angolo del tetraedro le tre facce rettangole danno tre forze lungo gli
assi, di intensita' p*A, p*B, p*C; la faccia obliqua le equilibra: p*D = |(p*A, p*B, p*C)|. Ecco de Gua.
Nel piano la stessa frase dice: i lati di un poligono chiuso, ruotati di 90 gradi, sommano a zero.
Per un triangolo rettangolo e' Pitagora.

Il programma controlla la somma delle aree vettoriali su tetraedri e poliedri convessi a caso.
"""
import numpy as np
from scipy.spatial import ConvexHull

def aree_vettoriali(P, facce):
    """per ogni faccia triangolare (con i vertici in senso antiorario visti da fuori): area * normale uscente"""
    c = P.mean(axis=0); out = []
    for f in facce:
        a, b, d = P[f]; v = np.cross(b - a, d - a) / 2
        if v @ (a - c) < 0: v = -v
        out.append(v)
    return np.array(out)

if __name__ == "__main__":
    rng = np.random.default_rng(8)
    peggio = 0
    for _ in range(1000):
        P = rng.normal(size=(4, 3))
        peggio = max(peggio, np.linalg.norm(aree_vettoriali(P, [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]]).sum(0)))
    print(f"1000 tetraedri a caso: la somma delle aree vettoriali vale al piu' {peggio:.1e}")
    a, b, c = 2.0, 3.0, 5.0
    P = np.array([[0, 0, 0], [a, 0, 0], [0, b, 0], [0, 0, c]])
    A = aree_vettoriali(P, [[0, 2, 3], [0, 1, 3], [0, 1, 2], [1, 2, 3]])
    s = np.linalg.norm(A, axis=1)
    print(f"Angolo retto con spigoli {a}, {b}, {c}: facce rettangole {s[0]:.2f}, {s[1]:.2f}, {s[2]:.2f}; faccia obliqua {s[3]:.4f}")
    print(f"  de Gua: sqrt({s[0]:.2f}^2 + {s[1]:.2f}^2 + {s[2]:.2f}^2) = {np.sqrt((s[:3] ** 2).sum()):.4f}")
    for n in (10, 100, 1000):
        H = ConvexHull(rng.normal(size=(n, 3)))
        aree = [np.linalg.norm(np.cross(H.points[s_[1]] - H.points[s_[0]], H.points[s_[2]] - H.points[s_[0]])) / 2 for s_ in H.simplices]
        tot = (H.equations[:, :3] * np.array(aree)[:, None]).sum(0)    # normali uscenti per aree
        print(f"poliedro convesso con {len(H.simplices)} facce: somma delle aree vettoriali {np.linalg.norm(tot):.1e}")
