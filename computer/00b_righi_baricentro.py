"""Prologo - il metodo di Righi: il baricentro del semiellissoide con un esperimento.

Un semiellissoide pieno, con la base di raggio a e l'asse lungo c, appoggiato sulla
cupola si ferma con il baricentro G sulla verticale del punto di contatto P (fisica:
il peso e' verticale e la base d'appoggio e' un punto). G sta anche sull'asse di
simmetria (matematica). Quindi la normale alla cupola in P, che e' verticale, passa per G.

Parte 1 - la foto. Sulla foto, presa da lontano e di lato, si segnano gli estremi A e B
della faccia piana, il polo V (dove l'asse esce dalla cupola), il punto di contatto P e due
punti di un filo a piombo inquadrato. G e' l'incontro fra l'asse e la verticale per P.
Con tante foto si fa la media e si stima l'incertezza.
    python3 00b_righi_baricentro.py foto1.jpg foto2.jpg ...   (si clicca sulle foto)

Parte 2 - la traccia. Si sporca di colore la cupola, la si appoggia su un foglio e la si
fa rotolare senza strisciare finche' la faccia piana e' orizzontale: sul foglio resta un
segmento lungo quanto l'arco di ellisse da P al polo. Dalla lunghezza L si risale a P
(serve un integrale ellittico: lo fa il computer) e da P a G.

Parte 3 - perche' con una semisfera, o con un mezzo uovo troppo tozzo, non funziona.
"""
import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

# --------------------------------------------------- geometria: asse z, faccia piana a z = 0
def punto(a, c, t):                        # t = 0 nel polo, t = pi/2 sul bordo della faccia
    return a * np.sin(t), c * np.cos(t)

def quota_normale(a, c, t):                # dove la normale in punto(t) taglia l'asse
    x, z = punto(a, c, t)
    return z * (1 - a * a / (c * c))       # la normale ha la direzione (x/a^2, z/c^2)

def arco(a, c, t):                         # lunghezza dell'arco di ellisse dal polo a punto(t)
    return quad(lambda u: np.hypot(a * np.cos(u), c * np.sin(u)), 0, t)[0]

def contatto(a, c, zG):                    # equilibrio: la normale in P passa per G
    k = 1 - a * a / (c * c)
    if k <= 0 or zG / k >= c:
        return 0.0                         # niente equilibrio inclinato: sta diritto sul polo
    return np.arccos(zG / (k * c))

def inclinazione(a, c, t):                 # angolo fra l'asse e la verticale, in gradi
    x, z = punto(a, c, t)
    return np.degrees(np.arctan2(x / a**2, z / c**2))

# --------------------------------------------------- parte 1: dalla foto
def baricentro_da_foto(A, B, V, P, su):
    """A, B estremi della faccia piana, V polo, P contatto, su = direzione del filo a piombo"""
    A, B, V, P, su = (np.asarray(q, float) for q in (A, B, V, P, su))
    O = (A + B) / 2                        # centro della faccia piana
    s, r = np.linalg.solve(np.column_stack([V - O, -su]), P - O)   # O + s(V - O) = P + r su
    return s                               # OG / OV, cioe' la quota di G in unita' di c

def foto_simulata(a, c, rng, rumore):
    """le coordinate che si cliccherebbero su una foto: posa d'equilibrio, scala e rotazione a caso"""
    t = contatto(a, c, 3 * c / 8); x, z = punto(a, c, t)
    corpo = {"A": (-a, 0), "B": (a, 0), "V": (0, c), "P": (x, z)}
    su = -np.array([x / a**2, z / c**2]); su /= np.linalg.norm(su)   # la verticale: opposta alla normale in P
    k, ruota = rng.uniform(80, 120), rng.uniform(-np.pi, np.pi)      # pixel per cm, inquadratura qualsiasi
    Q = np.array([[np.cos(ruota), -np.sin(ruota)], [np.sin(ruota), np.cos(ruota)]])
    out = {n: k * Q @ np.array(q) + rng.normal(0, rumore, 2) for n, q in corpo.items()}
    out["su"] = Q @ su + rng.normal(0, 0.005, 2)                       # il filo a piombo, un po' tremolante
    return out

def clicca(file):                          # per le foto vere
    import matplotlib.pyplot as plt
    plt.imshow(plt.imread(file)); plt.title("clicca: A, B (faccia piana), V (polo), P (contatto), filo: alto, basso")
    A, B, V, P, F1, F2 = plt.ginput(6, timeout=0); plt.close()
    return baricentro_da_foto(A, B, V, P, np.subtract(F1, F2))

# --------------------------------------------------- parte 2: dalla traccia
def baricentro_da_traccia(a, c, L):
    t = brentq(lambda t: arco(a, c, t) - L, 0, np.pi / 2)    # l'arco cresce con t: una sola soluzione
    return quota_normale(a, c, t)

if __name__ == "__main__":
    rng = np.random.default_rng(1)
    if len(sys.argv) > 1:
        q = np.array([clicca(f) for f in sys.argv[1:]])
    else:
        print("Parte 1: dieci foto simulate di un mezzo uovo con a = 3 cm, c = 6 cm")
        q = np.array([baricentro_da_foto(**foto_simulata(3.0, 6.0, rng, rumore=4)) for _ in range(10)])
    print("  zG/c per ogni foto:", np.round(q, 3))
    print(f"  media {q.mean():.3f}, incertezza {q.std(ddof=1) / np.sqrt(len(q)):.3f}   (teoria 3/8 = 0.375)")

    a, c = 3.0, 6.0
    t = contatto(a, c, 3 * c / 8); L = arco(a, c, t)
    print(f"\nParte 2: a = {a} cm, c = {c} cm. Si ferma con l'asse a {inclinazione(a, c, t):.1f} gradi dalla verticale,")
    print(f"  e la traccia di colore dovrebbe essere lunga L = {L:.2f} cm")
    misure = [baricentro_da_traccia(a + rng.normal(0, 0.05), c + rng.normal(0, 0.05), L + rng.normal(0, 0.1)) / c
              for _ in range(2000)]               # righello: mezzo millimetro su a e c, un millimetro su L
    print(f"  dalla traccia: zG/c = {np.mean(misure):.3f} +- {np.std(misure):.3f}")

    print("\nParte 3: quando funziona?  c/a, inclinazione dell'asse, lunghezza della traccia L/c")
    for r in (1.0, 1.2, np.sqrt(8 / 5), 1.3, 1.5, 2.0, 3.0):
        t = contatto(1.0, r, 3 * r / 8)
        print(f"  c/a = {r:5.3f}   {inclinazione(1.0, r, t):5.1f} gradi   L/c = {arco(1.0, r, t) / r:.3f}")
    print("  Sotto c/a = sqrt(8/5) = 1.265 il mezzo uovo sta diritto: la traccia e' un punto e non dice nulla.")
