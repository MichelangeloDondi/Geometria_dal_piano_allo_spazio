"""Incontro 5 - geometria e fisica: il pendolo di Foucault e il cono di carta.

Nel 1851, al Pantheon di Parigi, Leon Foucault appese un pendolo di 67 m: il piano di oscillazione gira
lentamente rispetto al pavimento. Al polo fa un giro al giorno, all'equatore non gira, alla latitudine
phi gira di 360 * sin(phi) gradi in un giorno siderale (23 h 56 min). A Bologna, un giro in circa 34 ore.

Il cono di carta: il cono tangente alla Terra lungo il parallelo, srotolato, e' un settore piano di
angolo 360 * sin(phi) gradi. Sul settore il pendolo tiene una direzione fissa; i meridiani invece, fatto
il giro, sono girati dell'angolo del settore. L'angolo che manca al settore, 360 * (1 - sin(phi)), e' il
difetto angolare del vertice del cono (Descartes, incontro 5) ed e' anche l'area della calotta polare
sopra il parallelo, su una sfera di raggio 1: la curvatura della Terra racchiusa dal parallelo.

Il programma risolve il moto del pendolo con la forza di Coriolis e misura quanto gira il piano.
"""
import numpy as np
from scipy.integrate import solve_ivp

OMEGA = 2 * np.pi / 86164.1                 # rotazione della Terra, rad/s (giorno siderale)

def pendolo(lat, L=10.0, ore=2.0, g=9.81, A=1.0):
    """piccole oscillazioni nel sistema del pavimento: x verso est, y verso nord"""
    w2, W = g / L, OMEGA * np.sin(np.radians(lat))
    f = lambda t, s: [s[2], s[3], -w2 * s[0] + 2 * W * s[3], -w2 * s[1] - 2 * W * s[2]]
    t = np.linspace(0, ore * 3600, int(ore * 3600 * 20))
    sol = solve_ivp(f, (0, t[-1]), [A, 0, 0, 0], t_eval=t, rtol=1e-10, atol=1e-12)
    return t, sol.y[0], sol.y[1]

def piano(x, y):
    """direzione del piano di oscillazione: l'asse principale dei punti (gradi)"""
    C = np.cov(np.vstack([x, y])); w, V = np.linalg.eigh(C)
    return np.degrees(np.arctan2(V[1, 1], V[0, 1])) % 180

def rotazione(lat, ore=2.0):
    t, x, y = pendolo(lat, ore=ore)
    n = len(t) // 20; ang = []
    for k in range(20):
        ang.append(piano(x[k * n:(k + 1) * n], y[k * n:(k + 1) * n]))
    ang = np.degrees(np.unwrap(np.radians(ang), period=np.pi))
    tm = (np.arange(20) + 0.5) * n / 20 / 3600 * (t[1] - t[0]) * 20
    return -np.polyfit(tm, ang, 1)[0]                 # gradi all'ora (in senso orario, visto dall'alto)

if __name__ == "__main__":
    print("latitudine   simulato (gradi/ora)   360 sin(phi) / giorno siderale   settore del cono")
    for nome, lat in (("equatore", 0.0), ("Bologna", 44.49), ("Parigi", 48.85), ("polo", 90.0)):
        teo = 360 * np.sin(np.radians(lat)) / (86164.1 / 3600)
        print(f"{nome:9s} {lat:5.1f}   {rotazione(lat):10.2f}             {teo:10.2f}                     {360 * np.sin(np.radians(lat)):6.1f} gradi")
    s = np.sin(np.radians(44.49))
    print(f"\nA Bologna un giro completo in {86164.1 / 3600 / s:.1f} ore; il cono srotolato e' un settore di {360 * s:.0f} gradi;")
    print(f"mancano {360 * (1 - s):.0f} gradi: il difetto del vertice, cioe' l'area della calotta polare {2 * np.pi * (1 - s):.3f} (sfera di raggio 1) in radianti.")
