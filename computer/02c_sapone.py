"""Incontro 2 - geometria e fisica: il sapone trova il cerchio, e i quadrilateri ciclici.

Esperimento: un telaio di fil di ferro immerso in acqua e sapone (con un po' di glicerina) e, sulla
lamina, un anello di filo bagnato. Si buca la lamina dentro l'anello con un ago caldo: il filo scatta
e diventa un CERCHIO perfetto. La lamina che resta fuori tira il filo verso l'esterno con la stessa
forza in ogni punto, e rende minima la propria area: cioe' massima l'area dentro il filo. Fra tutte le
curve di lunghezza data, la piu' capiente e' il cerchio (il problema isoperimetrico, o di Didone).

Colpo di scena: al posto del filo si infilano quattro cannucce di lunghezze diverse (un quadrilatero
snodato). Il sapone le dispone su una circonferenza: fra i quadrilateri con lati dati, quello di area
massima e' CICLICO, e la sua area e' data dalla formula di Brahmagupta.

Il programma fa il conto del sapone: cerca il poligono di area massima con i lati dati (SciPy, SLSQP),
poi controlla che i vertici stiano su una circonferenza.
"""
import numpy as np
from scipy.optimize import minimize

def vertici(ang, lati):
    passi = np.column_stack([lati * np.cos(ang), lati * np.sin(ang)])
    return np.vstack([[0, 0], np.cumsum(passi, axis=0)[:-1]])

def area(P):
    x, y = P[:, 0], P[:, 1]
    return 0.5 * (x @ np.roll(y, -1) - y @ np.roll(x, -1))

def piu_capiente(lati, prove=20, seme=0):
    """il poligono di area massima con i lati dati: come fa la lamina di sapone"""
    lati = np.asarray(lati, float); rng = np.random.default_rng(seme); meglio = None
    chiuso = lambda a: [lati @ np.cos(a), lati @ np.sin(a)]          # il poligono si chiude
    for _ in range(prove):
        a0 = np.sort(rng.uniform(0, 2 * np.pi, len(lati)))
        r = minimize(lambda a: -area(vertici(a, lati)), a0, constraints={"type": "eq", "fun": chiuso}, method="SLSQP",
                     options={"maxiter": 500, "ftol": 1e-12})
        if r.success and (meglio is None or r.fun < meglio.fun): meglio = r
    return vertici(meglio.x, lati)

def cerchio_per(P):
    """la circonferenza piu' vicina ai punti (minimi quadrati): centro, raggio, scarto"""
    A = np.column_stack([2 * P, np.ones(len(P))]); b = (P ** 2).sum(1)
    cx, cy, k = np.linalg.lstsq(A, b, rcond=None)[0]
    d = np.hypot(P[:, 0] - cx, P[:, 1] - cy)
    return (cx, cy), d.mean(), d.std()

if __name__ == "__main__":
    print("Un filo di 60 perline uguali (lunghezza totale 1):")
    P = piu_capiente(np.full(60, 1 / 60), prove=3)
    c, r, s = cerchio_per(P)
    print(f"  area {area(P):.5f}; il cerchio di circonferenza 1 ha area 1/(4 pi) = {1 / (4 * np.pi):.5f}; scarto dal cerchio {s:.1e}")
    for lati in ((3, 4, 5, 6), (2, 7, 4, 4), (1, 2, 3, 4, 5)):
        P = piu_capiente(lati)
        c, r, s = cerchio_per(P)
        riga = f"\nLati {lati}: area massima {area(P):.4f}, vertici a distanza {r:.4f} +- {s:.1e} dal centro: ciclico"
        if len(lati) == 4:
            p = sum(lati) / 2
            riga += f"\n  Brahmagupta: sqrt((p-a)(p-b)(p-c)(p-d)) = {np.sqrt(np.prod([p - x for x in lati])):.4f}"
        print(riga)
