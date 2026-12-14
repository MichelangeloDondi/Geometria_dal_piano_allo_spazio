"""Incontro 10 - esperimento alla Righi: il birapporto in una foto.

In classe: si fotografa di sbieco un metro da muratore appoggiato sul pavimento. Sulla foto si
misurano, in pixel lungo l'immagine del metro, le tacche 0, 10 e 20 cm. Dove sara' la tacca 30?
In strada: tre lampioni equidistanti in fila; dove cade il quarto? E a che distanza e' quella bici?

Nella foto le distanze si accorciano allontanandosi, ma il birapporto resta lo stesso (strumento 10A):
per quattro punti equidistanti A, B, C, D vale (A, B; C, D) = (CA/CB) : (DA/DB) = 2 : 3/2 = 4/3.
Bastano tre punti noti per ritrovare tutti gli altri, e anche il punto di fuga (il quarto punto
"all'infinito", con (A, B; C, V) = CA/CB = 2).

Colpo di scena: con le distanze ingenue (proporzioni sulla foto) si sbaglia di molto; con il
birapporto si sbaglia di qualche pixel. Il programma simula una fotocamera inclinata con un po'
di errore di misura; con una foto vera: python3 10b_lampioni.py foto.jpg (si cliccano le tacche
0, 10, 20 cm e poi un punto qualsiasi del metro).
"""
import sys
import numpy as np

def birapporto(a, b, c, d):
    return ((a - c) / (b - c)) / ((a - d) / (b - d))

def da_foto_a_metro(pa, pb, pc, p):
    """posizione vera (in passi: A = 0, B = 1, C = 2) del punto che in foto sta in p: si conserva il birapporto"""
    k = birapporto(pa, pb, pc, p)                       # = (0,1;2,x) = 2 / (x / (x - 1))
    return 2 / (2 - k)                                  # risolto in x

def da_metro_a_foto(pa, pb, pc, x):
    """dove cade in foto il punto che sta a x passi da A"""
    k = birapporto(0.0, 1.0, 2.0, x)
    # (pa, pb; pc, p) = k: l'equazione in p e' di primo grado
    r = (pa - pc) / (pb - pc)
    return (r * pb - k * pa) / (r - k) if np.isfinite(k) else (pa if x == 0 else None)

def fuga(pa, pb, pc):
    """il punto di fuga: l'immagine del punto all'infinito del metro, per cui (A, B; C, V) = CA/CB = 2"""
    r = (pa - pc) / (pb - pc)
    return (r * pb - 2 * pa) / (r - 2)

def adatta_proiettiva(xs, ps):
    """la proiettivita' p = (alfa x + beta) / (gamma x + 1) piu' vicina a tutte le coppie (minimi quadrati lineari)"""
    xs, ps = np.asarray(xs, float), np.asarray(ps, float)
    al, be, ga = np.linalg.lstsq(np.column_stack([xs, np.ones_like(xs), -xs * ps]), ps, rcond=None)[0]
    return lambda x: (al * x + be) / (ga * x + 1), al / ga          # la funzione e il punto di fuga

def fotocamera(x, h=1.6, d=1.0, f=800, inclina=0.6):
    """pixel (lungo la verticale della foto) di un punto del pavimento a distanza d + x davanti, camera alta h"""
    X = d + x; ang = np.arctan2(h, X) - inclina
    return f * np.tan(ang)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        import matplotlib.pyplot as plt
        plt.imshow(plt.imread(sys.argv[1])); plt.title("clicca 0, 10, 20 cm e poi un punto qualsiasi del metro")
        q = np.array(plt.ginput(4, timeout=0)); plt.close()
        s = np.hypot(*(q - q[0]).T) * np.sign((q - q[0]) @ (q[1] - q[0]))      # coordinate lungo il metro
        print(f"il quarto punto sta a {10 * da_foto_a_metro(*s):.1f} cm"); sys.exit()

    rng = np.random.default_rng(10)
    passo = 0.10                                        # tacche ogni 10 cm
    vere = [fotocamera(k * passo) for k in range(9)]
    misure = np.array(vere) + rng.normal(0, 1.0, 9)     # un pixel di errore
    pa, pb, pc = misure[:3]
    print("tacca   pixel vero   previsto col birapporto   previsto 'in proporzione'")
    for k in range(3, 9):
        pr = da_metro_a_foto(pa, pb, pc, k)
        ing = pa + k * (pb - pa)                         # come se la foto non accorciasse
        print(f"{10 * k:3d} cm   {vere[k]:9.1f}   {pr:14.1f}            {ing:12.1f}")
    print(f"punto di fuga del metro: pixel {fuga(pa, pb, pc):.1f} (vero {fotocamera(1e9):.1f})")
    mappa, V = adatta_proiettiva(range(9), misure)
    print(f"con tutte e nove le tacche (minimi quadrati): punto di fuga {V:.1f}; la tacca 80 cm prevista in {mappa(8):.1f}")
    p = misure[6]
    print(f"un punto che in foto sta in {p:.1f}: secondo il birapporto e' a {10 * da_foto_a_metro(pa, pb, pc, p):.1f} cm (vero 60)")
