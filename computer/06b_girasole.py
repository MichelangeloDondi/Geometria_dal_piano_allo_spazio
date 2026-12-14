"""Incontro 6 - esperimento alla Righi: le spirali di una pigna e l'angolo aureo.

Si prende una pigna (o un girasole, un cavolfiore, un ananas) e si contano le spirali nei due versi,
segnandone una con un pennarello. Vengono quasi sempre due numeri di Fibonacci vicini: 8 e 13 sulla
pigna, 34 e 55 sul girasole.

Il modello di Vogel (1979): il seme k sta a distanza sqrt(k) dal centro, ruotato di k volte un
angolo fisso. Con l'angolo aureo, 360/phi^2 = 137,508 gradi, i semi riempiono il disco senza buchi e
l'occhio vede spirali in numero di Fibonacci.

Colpo di scena: basta cambiare l'angolo di mezzo grado e il disco si riempie di raggi vuoti. Con 144
gradi (= 2/5 di giro) i semi si allineano su 5 raggi; con 135 (= 3/8) su 8. L'angolo aureo e' il piu'
lontano da tutte le frazioni semplici: phi e' il numero "piu' irrazionale".

Il programma conta le spirali guardando i vicini piu' prossimi di ogni seme (scipy, cKDTree) e misura
quanto e' grande il buco piu' grande; salva le figure in 06b_girasole.png.
"""
import numpy as np
from collections import Counter
from scipy.spatial import cKDTree

PHI = (1 + 5 ** 0.5) / 2
AUREO = 360 / PHI ** 2

def semi(angolo, n=1500):
    k = np.arange(1, n + 1)
    a = np.radians(angolo) * k
    return np.column_stack([np.sqrt(k) * np.cos(a), np.sqrt(k) * np.sin(a)])

def spirali(angolo, n=1500, anello=(0.75, 0.95)):
    """le differenze di indice fra un seme e i suoi due vicini piu' prossimi, nell'anello esterno: sono i numeri delle spirali"""
    P = semi(angolo, n); albero = cKDTree(P)
    k0, k1 = int(anello[0] ** 2 * n), int(anello[1] ** 2 * n)
    conta = Counter()
    for i in range(k0, k1):
        d, j = albero.query(P[i], 3)
        for jj in j[1:]:
            conta[abs(int(jj) - i)] += 1
    return [d for d, _ in conta.most_common(3)]

def buco(angolo, n=1500):
    """il cerchio vuoto piu' grande dentro il disco, in unita' della distanza tipica fra i semi"""
    P = semi(angolo, n); albero = cKDTree(P)
    r = np.sqrt(n) * 0.9
    g = np.mgrid[-r:r:300j, -r:r:300j].reshape(2, -1).T
    g = g[np.hypot(g[:, 0], g[:, 1]) < r]
    return albero.query(g)[0].max() / albero.query(P, 2)[0][:, 1].mean()

if __name__ == "__main__":
    print("angolo      spirali (differenze piu' frequenti)   buco piu' grande")
    for ang in (AUREO, AUREO - 0.5, AUREO + 0.5, 137.0, 144.0, 135.0):
        print(f"{ang:8.3f}    {str(spirali(ang)):34s}  {buco(ang):5.2f}")
    print("Con l'angolo aureo: numeri di Fibonacci e nessun buco. Mezzo grado in piu' o in meno, e compaiono i raggi vuoti.")

    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 4, figsize=(12, 3.3))
        for a, ang in zip(ax, (AUREO, 137.0, 144.0, 135.0)):
            P = semi(ang, 800); a.scatter(P[:, 0], P[:, 1], s=6, c="saddlebrown"); a.set_aspect("equal"); a.axis("off")
            a.set_title(f"{ang:.3f} gradi")
        fig.tight_layout(); fig.savefig("06b_girasole.png", dpi=120)
        print("Le figure sono in 06b_girasole.png")
    except ImportError:
        pass
