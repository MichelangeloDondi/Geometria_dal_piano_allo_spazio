"""Incontro 3 - conti esatti con le frazioni, e controlli su casi a caso.

Parte 1. Le ceviane che dividono i lati nel rapporto 1 : k racchiudono un
triangolo. Che frazione dell'area? Il metodo del caso simmetrico dice che basta
UN triangolo (un'affinità conserva i rapporti fra aree): prendiamo il più
comodo, A = (0,0), B = (1,0), C = (0,1), e facciamo i conti in frazioni esatte
(modulo fractions della libreria standard: nessun errore di arrotondamento).
Per k = 2 viene 1/7. Dalla tabella si indovina la formula di Routh.

Parte 2. IMO 2014/4 controllato su 1000 triangoli acutangoli a caso: il punto
d'incontro di BM e CN dista dal circocentro esattamente R.
"""
from fractions import Fraction as Fr
import numpy as np

def interseca(P1, P2, Q1, Q2):                     # rette P1P2 e Q1Q2, in frazioni
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = P1, P2, Q1, Q2
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a, b = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / d, (a * (y3 - y4) - (y1 - y2) * b) / d)

def area(P, Q, R):
    return abs((Q[0] - P[0]) * (R[1] - P[1]) - (Q[1] - P[1]) * (R[0] - P[0])) / 2

A, B, C = (Fr(0), Fr(0)), (Fr(1), Fr(0)), (Fr(0), Fr(1))
lerp = lambda P, Q, t: (P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1]))
print("  k    frazione esatta    (k-1)^2/(k^2+k+1)")
for k in range(1, 9):
    t = Fr(1, k + 1)                                # BD : DC = 1 : k, e così via
    D, E, F = lerp(B, C, t), lerp(C, A, t), lerp(A, B, t)
    X, Y, Z = interseca(A, D, B, E), interseca(B, E, C, F), interseca(C, F, A, D)
    print(f"  {k}    {str(area(X, Y, Z) / area(A, B, C)):>15}    {str(Fr((k - 1)**2, k * k + k + 1)):>12}")

rng = np.random.default_rng(14)
peggiore, prove = 0.0, 0
while prove < 1000:
    A, B, C = rng.normal(size=(3, 2))
    a, b, c = np.linalg.norm(B - C), np.linalg.norm(C - A), np.linalg.norm(A - B)
    if max(a, b, c)**2 >= a*a + b*b + c*c - max(a, b, c)**2:    # solo acutangoli
        continue
    P = B + (C - B) * (c * c / a) / a                             # BP = c^2/a
    Q = C + (B - C) * (b * b / a) / a                             # CQ = b^2/a
    M, N = 2 * P - A, 2 * Q - A
    T = np.linalg.solve(np.column_stack([M - B, C - N]), C - B)   # B + s(M-B) = C + u(N-C)
    T = B + T[0] * (M - B)
    O = np.linalg.solve(2 * np.array([B - A, C - A]), [B @ B - A @ A, C @ C - A @ A])
    peggiore = max(peggiore, abs(np.linalg.norm(T - O) - np.linalg.norm(A - O)))
    prove += 1
print(f"\nIMO 2014/4 su {prove} triangoli: | OT - R | massimo = {peggiore:.1e}")
