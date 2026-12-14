"""Incontro 9 - la curva dell'ombra di una meridiana è una conica.

Un bastoncino verticale alto g, a latitudine 45 gradi. Si calcola la posizione
del Sole ogni minuto del giorno e il punto dove cade l'ombra della punta.
Poi si cerca la conica che passa meglio per quei punti (minimi quadrati con la
decomposizione SVD) e se ne guarda il discriminante B^2 - 4AC: positivo per
un'iperbole. All'equinozio i punti stanno invece su una retta.
Perché: i raggi che passano per la punta durante il giorno formano un cono
con l'asse parallelo all'asse terrestre, e il piano del terreno lo taglia.
"""
import numpy as np
import matplotlib.pyplot as plt

lat, g = np.radians(45.0), 1.0

def ombra(declinazione_gradi):
    dec = np.radians(declinazione_gradi)
    H = np.radians(np.linspace(-180, 180, 1441))             # angolo orario, un punto al minuto
    s = np.array([-np.cos(dec) * np.sin(H),                   # x verso est
                  np.sin(dec) * np.cos(lat) - np.cos(dec) * np.cos(H) * np.sin(lat),   # y verso nord
                  np.sin(dec) * np.sin(lat) + np.cos(dec) * np.cos(H) * np.cos(lat)])  # z in alto
    giorno = s[2] > 0.15                                     # Sole abbastanza alto
    return -g * s[0, giorno] / s[2, giorno], -g * s[1, giorno] / s[2, giorno]

def conica(x, y):
    M = np.column_stack([x * x, x * y, y * y, x, y, np.ones_like(x)])
    coeff = np.linalg.svd(M)[2][-1]                           # il vettore che rende M c minimo
    A, B, C = coeff[:3]
    return B * B - 4 * A * C, np.abs(M @ coeff).max()

for nome, dec in (("solstizio d'estate", 23.44), ("equinozio", 0.0), ("solstizio d'inverno", -23.44)):
    x, y = ombra(dec)
    disc, residuo = conica(x, y)
    scarto_retta = np.abs(np.polyval(np.polyfit(x, y, 1), x) - y).max()
    tipo = "una retta" if scarto_retta < 1e-9 else ("un'iperbole" if disc > 0 else "un'ellisse")
    print(f"{nome:20} B^2-4AC = {disc:+.3f}   scarto dalla conica {residuo:.0e}   "
          f"scarto dalla retta {scarto_retta:.0e}   ->  {tipo}")
    plt.plot(x, y, label=nome)
plt.plot(0, 0, "k^", label="bastoncino")
plt.gca().set_aspect("equal", adjustable="box"); plt.xlim(-4, 4); plt.ylim(-1.5, 4); plt.legend(); plt.title("curve dell'ombra a latitudine 45°")
plt.savefig("09_meridiana.png", dpi=120); plt.show()
