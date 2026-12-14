"""Coordinate dei solidi platonici, usate dagli script degli incontri 5-8."""
import itertools
import numpy as np

PHI = (1 + 5 ** 0.5) / 2

def segni_e_cicli(p):
    """tutte le permutazioni cicliche di p, con tutti i cambi di segno"""
    out = set()
    for s in itertools.product((-1, 1), repeat=3):
        q = tuple(si * pi for si, pi in zip(s, p))
        for k in range(3):
            out.add(tuple(round(c, 12) for c in q[k:] + q[:k]))
    return np.array(sorted(out))

TETRAEDRO = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], float)
CUBO = np.array(list(itertools.product((-1, 1), repeat=3)), float)
OTTAEDRO = segni_e_cicli((1, 0, 0))
ICOSAEDRO = segni_e_cicli((0, 1, PHI))
DODECAEDRO = np.vstack([CUBO, segni_e_cicli((0, PHI, 1 / PHI))])
SOLIDI = {"tetraedro": TETRAEDRO, "cubo": CUBO, "ottaedro": OTTAEDRO,
          "dodecaedro": DODECAEDRO, "icosaedro": ICOSAEDRO}

def facce(P):
    """facce di un poliedro convesso: scipy le dà a triangoli, qui si riuniscono"""
    from scipy.spatial import ConvexHull
    h = ConvexHull(P)
    piani = {}
    for simplesso, eq in zip(h.simplices, h.equations):
        chiave = tuple(np.round(eq, 6))
        piani.setdefault(chiave, set()).update(simplesso)
    return [sorted(v) for v in piani.values()], h

def spigoli(P):
    """coppie di vertici a distanza minima (vale per i solidi con spigoli uguali)"""
    D = np.linalg.norm(P[:, None] - P[None], axis=2)
    m = D[D > 1e-9].min()
    return [(i, j) for i in range(len(P)) for j in range(i + 1, len(P)) if abs(D[i, j] - m) < 1e-6]
