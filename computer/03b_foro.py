"""Incontro 3 - esperimento alla Righi: il Sole tondo da un foro quadrato.

Una scatola da scarpe con un foro quadrato di lato s e uno schermo di carta da forno a distanza L.
Ogni punto del Sole manda attraverso il foro un fascio che disegna sullo schermo una copia del foro;
le copie sono spostate come i punti del Sole, rimpiccioliti di un fattore L (un'omotetia di centro
il foro). L'immagine e' quindi il foro "allargato" dal disco del Sole di diametro L * alfa, con
alfa = 0,533 gradi = 1/107 di radiante: vicino al foro e' quadrata, lontano e' rotonda.

Colpi di scena: sotto un albero le macchie di luce sono ellissi (immagini del Sole attraverso i buchi
fra le foglie, su un pavimento obliquo ai raggi); durante un'eclissi sono falci. E una macchia di luce
misura l'altezza del Sole (asse minore / asse maggiore = seno dell'altezza) e quella dei rami.

Prova a cambiare: il lato del foro, la distanza dello schermo, le misure della macchia.
    python3 03b_foro.py           (salva anche 03b_foro.png)
"""
import numpy as np

ALFA = 0.533 * np.pi / 180                 # diametro apparente del Sole, in radianti

def immagine(s, L, n=401, campo=None):
    """intensita' sullo schermo: il quadrato del foro convoluto con il disco del Sole (in mm)"""
    D = L * ALFA                                        # diametro del disco del Sole sullo schermo
    campo = campo or (s + D) * 0.8
    x = np.linspace(-campo, campo, n); X, Y = np.meshgrid(x, x)
    foro = (np.abs(X) <= s / 2) & (np.abs(Y) <= s / 2)
    disco = X ** 2 + Y ** 2 <= (D / 2) ** 2
    F = np.fft.fft2(np.fft.ifftshift(foro)) * np.fft.fft2(np.fft.ifftshift(disco))
    return x, np.real(np.fft.fftshift(np.fft.ifft2(F)))

def rotondita(s, L):
    """larghezza lungo la diagonale / larghezza lungo il lato: 1,41 per un quadrato, 1 per un cerchio"""
    D = L * ALFA
    return (s * np.sqrt(2) + D) / (s + D)

def macchia(minore, maggiore):
    """da una macchia di luce sul pavimento: altezza del Sole e altezza del buco fra le foglie"""
    h = np.arcsin(minore / maggiore)
    return np.degrees(h), minore * np.sin(h) / ALFA      # il fascio percorre H/sin(h): minore = alfa*H/sin(h)

if __name__ == "__main__":
    s = 5.0                                              # foro quadrato di 5 mm
    print("Foro quadrato di 5 mm. Rapporto diagonale/lato dell'immagine (quadrato 1,41, cerchio 1):")
    for L in (100, 300, 1000, 3000, 10000):              # distanza dello schermo in mm
        print(f"  schermo a {L / 1000:5.1f} m: disco del Sole {L * ALFA:6.1f} mm, rapporto {rotondita(s, L):.2f}")
    print("Il diametro dell'immagine lontana, diviso per la distanza, e' l'angolo del Sole: 1/107.")
    print("Lo stesso conto dice quanto e' grande il Sole: 1/107 della sua distanza, 150 milioni di km -> 1,4 milioni di km.")

    print("\nUna macchia di luce sotto un albero, assi 30 mm e 40 mm:")
    h, H = macchia(30, 40)
    print(f"  il Sole e' alto {h:.1f} gradi, e il buco fra le foglie e' a {H / 1000:.2f} m dal pavimento")

    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 4, figsize=(12, 3.2))
        for a, L in zip(ax, (100, 500, 2000, 8000)):
            x, I = immagine(s, L)
            a.imshow(I, extent=[x[0], x[-1], x[0], x[-1]], cmap="inferno"); a.set_title(f"L = {L / 1000} m"); a.set_xlabel("mm")
        fig.tight_layout(); fig.savefig("03b_foro.png", dpi=120)
        print("\nLe quattro immagini sono in 03b_foro.png")
    except ImportError:
        pass
