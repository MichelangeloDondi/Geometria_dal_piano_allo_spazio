"""Incontro 1 - il computer cerca il minimo (ma non dimostra).

Parte 1. Problema di Fagnano: fra i triangoli DEF inscritti nel triangolo
acutangolo ABC, quello di perimetro minimo. Si muovono D, E, F sui lati e si
lascia che un algoritmo di minimizzazione (Nelder-Mead) cerchi il minimo
partendo da punti a caso. Poi si confronta con i piedi delle altezze.

Parte 2. Il bagnino di Feynman: il punto della riva che rende minimo il tempo.
Si controlla che nel punto trovato valga la legge di Snell.
"""
import numpy as np
from scipy.optimize import minimize, minimize_scalar

A, B, C = np.array([0.2, 3.6]), np.array([-2.6, 0.0]), np.array([3.2, 0.0])

def punti(t):
    t = np.clip(t, 0, 1)
    D = B + t[0] * (C - B); E = C + t[1] * (A - C); F = A + t[2] * (B - A)
    return D, E, F

def perimetro(t):
    D, E, F = punti(t)
    return np.linalg.norm(D - E) + np.linalg.norm(E - F) + np.linalg.norm(F - D)

def piede(P, Q, R):                      # piede della perpendicolare da P su QR
    u = R - Q
    return Q + (P - Q) @ u / (u @ u) * u

rng = np.random.default_rng(1)
migliore = min((minimize(perimetro, rng.uniform(0, 1, 3), method="Nelder-Mead",
                         options={"xatol": 1e-10, "fatol": 1e-12}) for _ in range(20)),
               key=lambda r: r.fun)
D, E, F = punti(migliore.x)
print("Fagnano")
print("  perimetro minimo trovato:", round(migliore.fun, 6))
print("  D trovato:", D.round(5), "  piede dell'altezza da A:", piede(A, B, C).round(5))
print("  E trovato:", E.round(5), "  piede dell'altezza da B:", piede(B, C, A).round(5))
print("  F trovato:", F.round(5), "  piede dell'altezza da C:", piede(C, A, B).round(5))

# Parte 2: dal punto (-3, 2.2) sulla sabbia al punto (2.6, -2.4) in acqua
Pa, Pb, v1, v2 = np.array([-3.0, 2.2]), np.array([2.6, -2.4]), 2.0, 1.0
tempo = lambda x: np.hypot(x - Pa[0], Pa[1]) / v1 + np.hypot(Pb[0] - x, Pb[1]) / v2
x = minimize_scalar(tempo, bounds=(-3, 2.6), method="bounded", options={"xatol": 1e-12}).x
sin1 = (x - Pa[0]) / np.hypot(x - Pa[0], Pa[1])       # seno dell'angolo con la normale
sin2 = (Pb[0] - x) / np.hypot(Pb[0] - x, Pb[1])
print("\nBagnino")
print(f"  punto di ingresso x = {x:.6f}")
print(f"  sin(t1)/v1 = {sin1/v1:.8f}    sin(t2)/v2 = {sin2/v2:.8f}   (legge di Snell)")
