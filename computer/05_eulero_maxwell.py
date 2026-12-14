"""Incontro 5 - il computer conta vertici, spigoli, facce e gradi di libertà.

Parte 1. Con l'involucro convesso (scipy.spatial.ConvexHull) si ricavano le
facce dei cinque solidi dalle sole coordinate dei vertici: V - S + F = 2.

Parte 2. La regola di Maxwell si può rendere esatta con la "matrice di
rigidità": una riga per ogni asta, tre colonne per ogni snodo. Il numero di
deformazioni possibili (a parte i 6 moti rigidi) è 3V - 6 - rango.
Si controlla l'esercizio dei pannelli: tre pannelli attorno a un vertice
irrigidiscono il cubo, tre pannelli "in fila" no.
Un pannello quadrato si modella con una diagonale più un vertice in più,
fuori dal piano, legato ai quattro angoli (una piramide): vale 2 condizioni.
"""
import numpy as np
from solidi import SOLIDI, CUBO, facce, spigoli

print("Parte 1: V - S + F")
for nome, P in SOLIDI.items():
    F, _ = facce(P); S = spigoli(P)
    print(f"  {nome:11}  V = {len(P):2}  S = {len(S):2}  F = {len(F):2}   V - S + F = {len(P) - len(S) + len(F)}")

def deformazioni(P, aste):
    M = np.zeros((len(aste), 3 * len(P)))
    for k, (i, j) in enumerate(aste):
        d = P[i] - P[j]
        M[k, 3*i:3*i+3], M[k, 3*j:3*j+3] = d, -d
    return 3 * len(P) - 6 - np.linalg.matrix_rank(M, tol=1e-9)

def con_pannelli(quali):
    P, aste = [tuple(p) for p in CUBO], spigoli(CUBO)
    for asse, segno in quali:                         # faccia del cubo: x, y o z = +-1
        ang = [i for i, p in enumerate(CUBO) if p[asse] == segno]
        centro = CUBO[ang].mean(axis=0); centro[asse] = 1.6 * segno
        P.append(tuple(centro)); k = len(P) - 1
        aste += [(i, k) for i in ang]
        a = ang[0]; b = max(ang, key=lambda j: np.linalg.norm(CUBO[j] - CUBO[a]))
        aste.append((a, b))                           # una diagonale
    return deformazioni(np.array(P, float), aste)

print("\nParte 2: deformazioni del telaio")
print("  cubo nudo:                            ", con_pannelli([]))
print("  ottaedro:                             ", deformazioni(SOLIDI["ottaedro"], spigoli(SOLIDI["ottaedro"])))
print("  icosaedro:                            ", deformazioni(SOLIDI["icosaedro"], spigoli(SOLIDI["icosaedro"])))
print("  cubo, 3 pannelli attorno a un vertice:", con_pannelli([(0, 1), (1, 1), (2, 1)]))
print("  cubo, 3 pannelli in fila:             ", con_pannelli([(1, -1), (2, 1), (1, 1)]))
