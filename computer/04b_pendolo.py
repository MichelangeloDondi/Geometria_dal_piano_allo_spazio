"""Incontro 4 - esperimento alla Righi: il pendolo che disegna ellissi.

Un pendolo lungo (un metro di filo e un peso con una lucina, o il telefono con la torcia accesa)
si sposta di lato e si lancia di traverso. Dal basso, una foto a lunga esposizione (o un barattolo
forato pieno di sabbia) disegna la traiettoria: un'ellisse. Anche i pianeti fanno ellissi.

Colpo di scena 1: il punto di riposo del pendolo sta nel CENTRO dell'ellisse, non in un fuoco.
La forza del pendolo cresce con la distanza (come una molla, legge di Hooke); quella del Sole
cala con il quadrato della distanza (Newton). Due forze, due ellissi, due punti diversi.
Colpo di scena 2: dopo qualche giro l'ellisse del pendolo ruota, e la foto mostra una rosetta:
il pendolo vero non e' una molla perfetta. Il computer misura la rotazione e la confronta con la
formula di Airy (1851): l'asse gira di (3/8) * omega * a * b / l^2 radianti al secondo.

Il programma risolve il moto del pendolo sferico, adatta un'ellisse ai punti (minimi quadrati)
e ne trova centro e fuochi. Con una foto vera: python3 04b_pendolo.py foto.jpg (si clicca la traccia).
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp

def adatta_ellisse(x, y):
    """la conica A x^2 + B xy + C y^2 + D x + E y + F = 0 piu' vicina ai punti, poi centro, semiassi, fuochi"""
    M = np.column_stack([x * x, x * y, y * y, x, y, np.ones_like(x)])
    A, B, C, D, E, F = np.linalg.svd(M)[2][-1]
    c = np.linalg.solve([[2 * A, B], [B, 2 * C]], [-D, -E])             # il centro: dove il gradiente si annulla
    Q = np.array([[A, B / 2], [B / 2, C]])
    k = -(A * c[0] ** 2 + B * c[0] * c[1] + C * c[1] ** 2 + D * c[0] + E * c[1] + F)
    lam, V = np.linalg.eigh(Q / k)
    semiassi = 1 / np.sqrt(lam)                                       # il primo e' il maggiore
    u = V[:, 0]; f = np.sqrt(semiassi[0] ** 2 - semiassi[1] ** 2)
    return c, semiassi, np.degrees(np.arctan2(u[1], u[0])) % 180, (c + f * u, c - f * u)

def pendolo(l=1.0, a=0.20, b=0.10, durata=60, g=9.81):
    """pendolo sferico: spostato di a, lanciato di traverso in modo da fare un'ellisse di semiasse circa b"""
    w = np.sqrt(g / l)
    def f(t, s):
        th, ph, dth, dph = s
        return [dth, dph, np.sin(th) * np.cos(th) * dph ** 2 - g / l * np.sin(th), -2 * dth * dph / np.tan(th)]
    th0 = np.arcsin(a / l)
    sol = solve_ivp(f, (0, durata), [th0, 0, 0, b * w / a], rtol=1e-10, atol=1e-12, dense_output=True)
    t = np.linspace(0, durata, 20000); th, ph = sol.sol(t)[:2]
    return t, l * np.sin(th) * np.cos(ph), l * np.sin(th) * np.sin(ph), w

def pianeta(e=0.5, giri=1):
    """un pianeta attorno al Sole fermo nell'origine (unita' comode: GM = 1, semiasse 1)"""
    def f(t, s):
        r3 = np.hypot(s[0], s[1]) ** 3
        return [s[2], s[3], -s[0] / r3, -s[1] / r3]
    v = np.sqrt((1 + e) / (1 - e))                                    # al perielio, a distanza 1 - e
    sol = solve_ivp(f, (0, 2 * np.pi * giri), [1 - e, 0, 0, v], rtol=1e-11, atol=1e-12, dense_output=True)
    x, y = sol.sol(np.linspace(0, 2 * np.pi * giri, 4000))[:2]
    return x, y

if __name__ == "__main__":
    if len(sys.argv) > 1:
        import matplotlib.pyplot as plt
        plt.imshow(plt.imread(sys.argv[1])); plt.title("clicca il punto di riposo, poi una ventina di punti della traccia")
        p = np.array(plt.ginput(-1, timeout=0)); plt.close()
        c, s, ang, fu = adatta_ellisse(p[1:, 0], p[1:, 1])
        print("riposo", p[0].round(1), " centro", c.round(1), " fuochi", fu[0].round(1), fu[1].round(1)); sys.exit()

    t, x, y, w = pendolo()
    giro = t < 2 * np.pi / w                                          # il primo giro
    c, s, ang, fu = adatta_ellisse(x[giro], y[giro])
    print("Pendolo di 1 m, ellisse di semiassi circa 20 cm e 10 cm (il punto di riposo e' l'origine)")
    print(f"  ellisse adattata al primo giro: centro ({100 * c[0]:.2f}, {100 * c[1]:.2f}) cm, semiassi {100 * s[0]:.1f} e {100 * s[1]:.1f} cm")
    print(f"  fuochi a {100 * np.linalg.norm(fu[0]):.1f} cm dal punto di riposo: il riposo e' nel CENTRO")

    angoli = []
    for k in range(25):                                               # un'ellisse per ogni giro, per 25 giri
        m = (t >= 2 * np.pi / w * k) & (t < 2 * np.pi / w * (k + 1))
        angoli.append(adatta_ellisse(x[m], y[m])[2])
    rot = np.polyfit(np.arange(25) * 2 * np.pi / w, np.unwrap(np.radians(angoli), period=np.pi), 1)[0]
    print(f"  l'asse maggiore ruota di {np.degrees(rot * 2 * np.pi / w):.2f} gradi a giro: misurato {rot:.4f} rad/s, "
          f"Airy {3 / 8 * w * 0.20 * 0.10 / 1.0 ** 2:.4f} rad/s")

    x, y = pianeta(0.5)
    c, s, ang, fu = adatta_ellisse(x, y)
    print("\nPianeta con eccentricita' 0,5 (il Sole e' l'origine, semiasse 1)")
    print(f"  centro ({c[0]:.4f}, {c[1]:.4f}), fuochi ({fu[0][0]:.4f}, {fu[0][1]:.4f}) e ({fu[1][0]:.4f}, {fu[1][1]:.4f}): il Sole e' in un FUOCO")
