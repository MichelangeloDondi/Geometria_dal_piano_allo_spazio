"""Incontro 2 - esperimento alla Righi: l'ombra di uno gnomone e il cerchio indiano.

Un bastone verticale (lo gnomone, alto g) e un foglio sul pavimento. Ogni dieci minuti si segna la
punta dell'ombra. Poi, con un filo e una matita, si traccia un cerchio con il centro ai piedi del
bastone: l'ombra lo tocca due volte, al mattino in M e al pomeriggio in P. La bisettrice dell'angolo
MOP e' la linea nord-sud (il meridiano), e l'istante a meta' strada fra le due toccate e' il
mezzogiorno vero. Dall'ombra di mezzogiorno si ricava la latitudine; con una seconda scuola sullo
stesso meridiano, il raggio della Terra (Eratostene).

Colpi di scena: il mezzogiorno vero non e' alle 12; la punta dell'ombra e' sfocata (il Sole non e'
un punto) e conviene un disco forato al posto della punta, come nella meridiana di San Petronio;
e con molti cerchi e molti punti il computer fa la media e stima l'incertezza.

Prova a cambiare: la data (giorno dell'anno), la citta', l'errore delle misure.
    python3 02b_gnomone.py
"""
import numpy as np

RAD = np.pi / 180

def declinazione(n):                       # gradi; n = giorno dell'anno (formula approssimata)
    return 23.44 * np.sin(2 * np.pi * (n - 81) / 365)

def equazione_del_tempo(n):                # minuti: di quanto la meridiana anticipa l'orologio
    B = 2 * np.pi * (n - 81) / 364
    return 9.87 * np.sin(2 * B) - 7.53 * np.cos(B) - 1.5 * np.sin(B)

def sole(lat, dec, H):                     # versore verso il Sole: x est, y nord, z su; H = angolo orario
    f, d, h = lat * RAD, dec * RAD, H * RAD
    return np.array([-np.cos(d) * np.sin(h),
                     np.sin(d) * np.cos(f) - np.cos(d) * np.cos(h) * np.sin(f),
                     np.sin(d) * np.sin(f) + np.cos(d) * np.cos(h) * np.cos(f)])

def ombra(g, lat, dec, H):                 # punta dell'ombra sul pavimento (piede dello gnomone nell'origine)
    s = sole(lat, dec, H)
    return -g * s[:2] / s[2]

def traccia(g, lat, n, minuti, rumore, rng):
    """punte d'ombra segnate ogni tot minuti, con l'errore di chi segna (in metri)"""
    H = np.arange(-150, 150.1, minuti / 4)                 # 1 grado di angolo orario = 4 minuti
    H = H[[sole(lat, declinazione(n), h)[2] > np.sin(10 * RAD) for h in H]]   # solo col Sole alto almeno 10 gradi
    dec = declinazione(n + H / 360)                        # la declinazione cambia anche durante il giorno
    P = np.array([ombra(g, lat, d, h) for d, h in zip(dec, H)])
    return H, P + rng.normal(0, rumore, P.shape)

def cerchio_indiano(H, P, R):
    """le due toccate del cerchio di raggio R (interpolando fra due segni): meridiano e mezzogiorno"""
    r = np.hypot(P[:, 0], P[:, 1]) - R
    tocchi = []
    for i in range(len(r) - 1):
        if r[i] * r[i + 1] < 0:
            t = r[i] / (r[i] - r[i + 1])
            tocchi.append((H[i] + t * (H[i + 1] - H[i]), P[i] + t * (P[i + 1] - P[i])))
    (h1, M), (h2, Q) = tocchi[0], tocchi[-1]
    b = M / np.linalg.norm(M) + Q / np.linalg.norm(Q)      # la bisettrice di MOQ
    e = np.degrees(np.arctan2(b[0], b[1]))                 # angolo fra la bisettrice e la linea nord-sud
    return (e + 90) % 180 - 90, (h1 + h2) / 2              # errore del meridiano (gradi), mezzogiorno

def ombra_minima(g, lat, dec, rumore, rng):
    """ombra misurata ogni 2 minuti da mezz'ora prima a mezz'ora dopo; il minimo di una parabola"""
    H = np.arange(-7.5, 7.6, 0.5)
    L = np.array([np.linalg.norm(ombra(g, lat, dec, h)) for h in H]) + rng.normal(0, rumore, len(H))
    a, b, c = np.polyfit(H, L, 2)
    return c - b * b / (4 * a)

def latitudine(g, ombra_mezzogiorno, dec):
    h = np.degrees(np.arctan2(g, ombra_mezzogiorno))      # altezza del Sole a mezzogiorno
    return 90 - h + dec

if __name__ == "__main__":
    rng = np.random.default_rng(2)
    g, lat, lon = 1.0, 44.49, 11.34                        # bastone di un metro, a Bologna
    for n, nome in ((80, "equinozio di primavera"), (172, "solstizio d'estate"), (324, "20 novembre")):
        print(f"\n{nome}: declinazione {declinazione(n):+.1f} gradi")
        errori = []
        for prova in range(200):                           # 200 classi, ognuna con i suoi errori
            H, P = traccia(g, lat, n, 10, 0.003, rng)       # un segno ogni 10 minuti, 3 mm d'errore
            r = np.hypot(P[:, 0], P[:, 1]); r0 = np.linalg.norm(ombra(g, lat, declinazione(n), 0))
            stime = [cerchio_indiano(H, P, R) for R in r0 * np.array([1.3, 1.6, 1.9, 2.2]) if R < 0.9 * min(r[0], r[-1])]
            errori.append(np.mean([s[0] for s in stime]))
        print(f"  cerchio indiano: il meridiano sbaglia di {np.mean(errori):+.2f} +- {np.std(errori):.2f} gradi")
        oc = equazione_del_tempo(n); ora = 12 * 60 + (15 - lon) * 4 - oc + (60 if 87 <= n <= 300 else 0)
        print(f"  mezzogiorno vero a Bologna: {int(ora // 60)}:{int(ora % 60):02d} dell'orologio (equazione del tempo {oc:+.1f} min)")
        o = np.linalg.norm(ombra(g, lat, declinazione(n), 0)) + rng.normal(0, 0.003)
        print(f"  ombra di mezzogiorno {o:.3f} m  ->  latitudine {latitudine(g, o, declinazione(n)):.2f} gradi (vera {lat})")

    print("\nEratostene con due scuole quasi sullo stesso meridiano, all'equinozio (bastone di 1 m, 3 mm d'errore):")
    citta = {"Bologna": 44.49, "Padova": 45.41}
    for nome, misura in (("una sola misura a mezzogiorno", lambda la: np.linalg.norm(ombra(g, la, 0, 0)) + rng.normal(0, 0.003)),
                         ("31 misure in un'ora e una parabola", lambda la: ombra_minima(g, la, 0, 0.003, rng))):
        stime = []
        for prova in range(2000):
            f = [latitudine(g, misura(la), 0) for la in citta.values()]
            stime.append((45.41 - 44.49) * 111.2 / ((f[1] - f[0]) * RAD))     # distanza nord-sud in km / angolo
        print(f"  {nome}: raggio della Terra {np.median(stime):.0f} km, metà delle classi entro +-{np.subtract(*np.percentile(stime, [75, 25])) / 2:.0f} km (vero 6371)")
    s = 0.533 * RAD * np.linalg.norm([1, np.linalg.norm(ombra(g, lat, 0, 0))])
    print(f"\nLa punta dell'ombra e' sfocata: la penombra e' larga {1000 * s:.0f} mm. Meglio un disco forato in cima al bastone.")
