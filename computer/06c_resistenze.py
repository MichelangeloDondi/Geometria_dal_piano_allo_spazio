"""Incontro 6 - geometria e fisica: una scala di resistenze vale phi.

Una scala infinita di resistenze da 1 ohm: una in serie, una verso il basso, una in serie, una verso il
basso... Tolto il primo gradino, resta la stessa scala: R = 1 + R/(1 + R), cioe' R^2 = R + 1, R = phi.
E' la stessa equazione del rettangolo aureo, che tolto un quadrato resta simile a se stesso.

Con n gradini la resistenza e' F(2n+1)/F(2n), un rapporto di numeri di Fibonacci: 2, 5/3, 13/8, 34/21, ...
Con un tester e dieci resistenze si legge phi alla terza cifra; ogni gradino divide l'errore per phi^4.

Il programma calcola la scala in due modi: con le frazioni esatte e con le leggi di Kirchhoff (un sistema
lineare, come fanno i simulatori di circuiti).
"""
from fractions import Fraction
import numpy as np

PHI = (1 + 5 ** 0.5) / 2

def scala_esatta(n):
    R = Fraction(2)                                       # l'ultimo gradino: serie + verso il basso
    for _ in range(n - 1):
        R = 1 + R / (1 + R)
    return R

def scala_kirchhoff(n):
    """nodi: 0 = rotaia di sotto, 1..n+1 = nodi di sopra; si inietta 1 A nel nodo 1 e si legge la tensione"""
    N = n + 2; G = np.zeros((N, N))
    def resistenza(a, b, r=1.0):
        g = 1 / r; G[a, a] += g; G[b, b] += g; G[a, b] -= g; G[b, a] -= g
    for k in range(1, n + 1):
        resistenza(k, k + 1)                              # in serie
        resistenza(k + 1, 0)                              # verso il basso
    I = np.zeros(N); I[1] = 1.0
    V = np.linalg.solve(G[1:, 1:], I[1:])                 # la rotaia di sotto a terra (V = 0)
    return V[0]

if __name__ == "__main__":
    print(" n   esatta      Kirchhoff     errore da phi")
    err = []
    for n in range(1, 11):
        R = scala_esatta(n); e = abs(float(R) - PHI); err.append(e)
        print(f"{n:2d}   {str(R):10s} {scala_kirchhoff(n):.10f}   {e:.2e}")
    print(f"\nogni gradino divide l'errore per circa {np.mean([err[i] / err[i + 1] for i in range(len(err) - 1)]):.2f}  (phi^4 = {PHI ** 4:.2f})")
