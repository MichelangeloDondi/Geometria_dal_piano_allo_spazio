"""Incontro 2 - lo spago attorno alla Terra.

1. Uno spago aderisce all'equatore. Di quanto va allungato perche', sollevato da persone tutto attorno al
   mondo, stia dappertutto a un metro da terra? Risposta: 2*pi*(R + 1) - 2*pi*R = 2*pi metri, circa 6,28 m,
   qualunque sia R: per la Terra come per un'arancia.
2. Con quella lunghezza, tutti riappoggiano lo spago tranne uno, che lo solleva il piu' possibile tenendolo
   teso. Lo spago e' fatto di due tangenti e di un arco: l'allungamento 2*pi metri e' 2*(t - R*theta),
   con t = R*tan(theta) la tangente e theta l'angolo al centro di mezza "tenda". Quindi
   tan(theta) - theta = pi / R, e l'altezza e' h = R / cos(theta) - R.

Il programma risolve l'equazione (SciPy, brentq) per la Terra, la Luna, Marte e un pallone, e la confronta
con l'approssimazione tan(theta) - theta ~ theta^3 / 3, che da' h ~ (3*pi)^(2/3) * R^(1/3) / 2.
"""
import numpy as np
from scipy.optimize import brentq

def tenda(R, extra=2 * np.pi):
    """angolo theta, tangente t e altezza h quando l'allungamento extra serve a sollevare un solo punto"""
    th = brentq(lambda t: np.tan(t) - t - extra / (2 * R), 1e-12, np.pi / 2 - 1e-12)
    return th, R * np.tan(th), R / np.cos(th) - R

if __name__ == "__main__":
    print("Domanda 1: lo spago va allungato di 2 pi = %.3f m, per qualunque raggio." % (2 * np.pi))
    print("\nDomanda 2: alzato in un punto solo, con lo stesso allungamento")
    print("corpo        raggio            angolo theta      meta' tenda t      altezza h      approssimazione")
    for nome, R in (("Terra", 6378137.0), ("Marte", 3396200.0), ("Luna", 1737400.0), ("pallone", 0.11)):
        th, t, h = tenda(R)
        ap = (3 * np.pi) ** (2 / 3) * R ** (1 / 3) / 2
        print(f"{nome:9s} {R:14.1f} m   {np.degrees(th):8.4f} gradi   {t / 1000:10.3f} km   {h:10.1f} m   {ap:10.1f} m")
    th, t, h = tenda(6378137.0)
    print(f"\nSulla Terra: chi tiene lo spago e' a {h:.0f} m, piu' in alto della Torre Eiffel (330 m);")
    print(f"la 'tenda' e' larga {2 * t / 1000:.0f} km, e chi la regge sente solo 2 sin(theta) = 1/{1 / (2 * np.sin(th)):.0f} della tensione.")
    print(f"Controllo: tan(theta) - theta = {np.tan(th) - th:.4e},  theta^3/3 = {th ** 3 / 3:.4e}")
