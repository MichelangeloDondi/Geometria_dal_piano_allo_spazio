# Geometria dal piano allo spazio

Corso di preparazione alle Olimpiadi di matematica in dodici incontri da due ore.
Michelangelo Dondi

[Percorso individuale](PERCORSO.md) · [English syllabus](SYLLABUS.md)

**Modulo I — La luce e il cerchio.** 1. La piega e lo specchio (con un prologo dal cubo all'ellissoide). 2. Il cerchio.
3. Ingrandire e pesare. 4. La lezione perduta di Feynman: le orbite sono ellissi.

**Modulo II — La geometria dei dadi.** 5. I solidi platonici. 6. La sezione aurea. 7. Archimede e Catalan: dadi equi e
impilature di sfere. 8. Strumenti per lo spazio.

**Modulo III — Coniche e onde.** 9. L'ombra della palla. 10. Specchi, immagini e polari. 11. Prospettiva: Pascal,
Brianchon, Desargues. 12. Fuochi e onde, e le coniche nei problemi di gara.


## Materiali didattici

| file o cartella | che cos'è |
|---|---|
| `Quaderno_del_docente.pdf` | Da leggere per primo (25 pagine). Una scheda per incontro: obiettivo di gara, materiali da preparare, scaletta delle due ore con i numeri delle slide, compiti da correggere, sfida di squadra, quiz con le risposte, che cosa si può saltare. |
| `Dispense_Geometria_dal_piano_allo_spazio.pdf` | Il libro del corso, per gli studenti (436 pagine): dodici capitoli, esercizi su tre livelli, la cassetta degli attrezzi, l'indice dei problemi di gara, le appendici (matrici, spazio-tempo, computer), le gare a squadre. Nel testo dei capitoli non ci sono soluzioni: suggerimenti e soluzioni dei problemi, del problema guida, delle sfide, dei compiti, degli esercizi e dei quiz sono tutti in fondo, e ogni problema rimanda alla pagina giusta. |
| `Guida_per_il_docente.pdf` | Il retroterra (86 pagine): l'impostazione del corso, il lavoro in squadra, la fisica e la storia di ogni incontro, le domande per la discussione con le risposte. I tempi indicati lì sono orientativi: in aula vale la scaletta del quaderno. |
| `slide/` | Tre file PowerPoint, uno per modulo (incontri 1–4, 5–8, 9–12), formato 16:9. Ogni slide ha le note per il docente. |
| `quiz/` | I quiz di ogni incontro, da importare in Kahoot!, e `tutti_i_quiz.xlsx` con tutte le domande. |
| `computer/` | Gli script Python «Al computer», uno o più per incontro. |
| `note_originali/` | Le mie note manoscritte da cui nascono alcune parti del corso, e il lavoro *Alea elucidata est*. |


## Preparazione degli incontri

1. La scheda dell'incontro nel quaderno del docente (una o due pagine).
2. Le slide dell'incontro con le note: dicono che cosa fare e dire su ogni slide, quali domande fare alla classe, che
   risposte aspettarsi, e danno le note storiche.
3. Il capitolo delle dispense, almeno gli strumenti di gara e la sfida.
4. I materiali dell'esperienza da banco (elencati nella scheda) e, se si usa Kahoot!, i due file dell'incontro.

In aula il passo è sempre lo stesso: quiz, compiti corretti e mappa dell'incontro (15'), domande d'ingresso, esperienza
e problema guida (10'), strumenti di gara (50'), esempi e segnali di gara (10'), sfida di squadra (25'), soluzione,
quiz d'uscita e compiti (10').

Le slide con un'etichetta in alto a destra si possono saltare senza perdere il percorso di gara: *filo* (sfide senza
matita, esperimenti alla Righi, geometria e fisica, computer, sondaggi), *complemento* (uno strumento che in gara serve
meno, e resta nelle dispense), *approfondimento*.

Chi salta un incontro, o studia senza seguire il corso, trova all'inizio di ogni capitolo delle dispense il riquadro
«Da soli», con il percorso del capitolo, le pagine e i tempi.


## Presentazioni e note per il docente

I file si aprono con PowerPoint, Keynote, LibreOffice Impress o Google Presentazioni. Le note per il docente sono nel
riquadro delle note sotto ogni slide (in PowerPoint: Visualizza → Note; in presentazione, la visualizzazione relatore).
Ogni file è diviso in sezioni, una per incontro. I testi si possono modificare; figure e diagrammi sono immagini. I
caratteri sono Cambria, Calibri e Consolas, presenti in Office.


## Quiz di ingresso e di uscita

- `quiz/incontro_NN_apertura.xlsx`: ripasso all'inizio dell'incontro NN (nell'incontro 1, i prerequisiti); quattro
  domande da 20 secondi.
- `quiz/incontro_NN_uscita.xlsx`: le due domande d'ingresso, votate a intuito all'inizio e giocate alla fine, quando
  gli strumenti dell'incontro le rendono facili; 30 secondi a domanda.
- `quiz/tutti_i_quiz.xlsx`: tutte le domande con la risposta giusta, la spiegazione e lo strumento che la rende facile;
  serve per Wayground (ex Quizizz), Wooclap, ClassQuiz (open source), Moodle, o per stamparle.

Importazione in Kahoot!: Crea → Aggiungi domanda → Importa foglio di calcolo. I file seguono il modello di Kahoot!
(domande fino a 120 caratteri, risposte fino a 75). Se l'importazione rifiuta un file, si scarica il modello ufficiale
dalla stessa finestra e si incollano le righe dalla 9 in giù (colonne B–H). Senza telefoni bastano i cartoncini A, B,
C, D delle squadre: le domande sono anche nelle slide, nelle dispense e nel quaderno.


## Laboratorio di calcolo

Servono a giocare con le figure e a capire in quali problemi un computer aiuta davvero (esplorare, verificare su molti
casi, fare conti lunghi, ottimizzare, simulare) e in quali no (dimostrare il perché). Sono facoltativi, da usare a casa.

- Senza installare niente: Google Colab (colab.research.google.com); si carica lo script (per gli incontri 5–8 anche
  `solidi.py`) e lo si esegue.
- Sul proprio computer: Python 3 con NumPy, SciPy e Matplotlib (`pip install numpy scipy matplotlib`), poi per esempio
  `python 04_orbita.py`.

Ogni script comincia con un testo che dice che cosa fa e che cosa provare a cambiare. Gli script completi sono anche
nell'appendice «Il computer come laboratorio» delle dispense.

| file | incontro | che cosa fa |
|---|---|---|
| `00_prologo_montecarlo.py` | prologo | volume e baricentri del semiellissoide con punti a caso |
| `00b_righi_baricentro.py` | prologo | il baricentro misurato dalle foto e dalla traccia di colore |
| `01_fagnano_bagnino.py` | 1 | il minimo di Fagnano e la legge di Snell trovati numericamente |
| `02_simson.py` | 2 | la retta di Simson su mille casi e l'area del triangolo pedale |
| `02b_gnomone.py` | 2 | lo gnomone: cerchio indiano, mezzogiorno vero, latitudine e raggio della Terra |
| `02c_sapone.py` | 2 | il sapone al computer: il cerchio, i quadrilateri ciclici e Brahmagupta |
| `02d_spago.py` | 2 | lo spago attorno alla Terra: 2π metri, e quanto si alza in un punto solo |
| `03_baricentriche.py` | 3 | frazioni esatte, la formula di Routh, IMO 2014/4 verificato |
| `03b_foro.py` | 3 | il Sole tondo da un foro quadrato; dalle macchie di luce l'altezza del Sole |
| `04_orbita.py` | 4 | orbita e odografo; con 1/r³ l'odografo non è un cerchio |
| `04b_pendolo.py` | 4 | il pendolo che disegna ellissi: centro, fuochi e rotazione di Airy |
| `05_eulero_maxwell.py` | 5 | V − S + F e la rigidità dei telai |
| `05b_foucault.py` | 5 | il pendolo di Foucault: 360° · sin φ al giorno |
| `06_aureo_duali.py` | 6 | coordinate auree, dualità, il problema di Ipsicle |
| `06b_girasole.py` | 6 | le spirali della pigna: l'angolo aureo e gli angoli vicini |
| `06c_resistenze.py` | 6 | una scala di resistenze vale φ: frazioni esatte e leggi di Kirchhoff |
| `07_d120.py` | 7 | il D120 costruito e misurato |
| `08_ombra_media.py` | 8 | l'ombra media di un solido convesso è un quarto della superficie |
| `08b_degua.py` | 8 | de Gua e le aree vettoriali: la somma su una superficie chiusa è zero |
| `09_meridiana.py` | 9 | la curva dell'ombra di una meridiana è un'iperbole |
| `10_specchi.py` | 10 | specchio parabolico e aberrazione dello specchio sferico |
| `10b_lampioni.py` | 10 | il birapporto in una foto: tacche previste e punto di fuga |
| `11_pascal_prospettiva.py` | 11 | Pascal su mille esagoni e una prospettiva disegnata |
| `12_onde_apollonio.py` | 12 | frange d'interferenza e le 8 soluzioni di Apollonio |
| `solidi.py` | 5–8 | coordinate dei solidi platonici, usate dagli altri script |

Programmi gratuiti citati nelle dispense: GeoGebra (anche 3D), OpenSCAD, Blender.


## Appunti originali

| file | da dove viene | dove serve |
|---|---|---|
| `Feynman_la_lezione_perduta.pdf` | note manoscritte sulla *Feynman's Lost Lecture* (Goodstein, 1996) e sul video di minutephysics e 3Blue1Brown, con la versione con le derivate dell'odografo | incontro 4 |
| `Discettazione_sui_solidi.pdf` | *Discettazione elementare sui solidi poliedrici*, note manoscritte: il metodo dei triangoli rettangoli, i rettangoli aurei | modulo II |
| `Alea_elucidata_est.pdf` | *Alea elucidata est. La geometria recondita dei dadi da gioco*, Rete delle Idee 2019: la geometria dei dadi equi e la sfida del D120 | modulo II, incontro 7 |
| `Coniche_appendice.pdf` | note manoscritte sulle coniche e sulla loro storia | modulo III |
| `Trasformazioni_di_Galileo.pdf` | note manoscritte | appendice sullo spazio-tempo, incontro 12 |
| `Trasformazioni_di_Lorentz.pdf` | note manoscritte (senza le tre pagine di una corrispondenza privata) | appendice sullo spazio-tempo, incontro 12 |

Le scansioni sono ridotte a 130 punti per pollice, per tenere leggero il pacchetto.


## Materiali in rete citati nel corso

L'elenco completo, incontro per incontro, è nell'appendice «Per approfondire» e nella bibliografia delle dispense.

Gare e allenamento
- Olimpiadi della Matematica, testi e soluzioni delle gare: https://olimpiadi.dm.unibo.it
- Stage Senior, videolezioni e materiali: https://olimpiadi.dm.unibo.it/videolezioni/
- Il Senior in pillole: https://olimpiadi.dm.unibo.it/il-senior-in-pillole/
- L'eserciziario dello Stage Senior: https://olimpiadi.dm.unibo.it/videolezioni/Training/Esercizi_Stage/SeniorEs.pdf
- M. Gobbino, *Schede Olimpiche* (UMI): https://umi.dm.unibo.it/prodotto/schede-olimpiche/ ; campione gratuito:
  https://pagine.dm.unipi.it/gobbino/Home_Page/Files/Olimpiadi/OS_Try.pdf ; Training Olimpico:
  https://pagine.dm.unipi.it/gobbino/Home_Page/OT_Index.html
- PhiQuadro, gare a squadre: https://www.phiquadro.it
- Olimpiade Sharygin (sola geometria): https://www.geometry.ru/olimp/
- OliForum: https://www.oliforum.it ; AoPS: https://artofproblemsolving.com

Dispense di geometria
- G.a.u.s.S. (Sapienza), *Preparazione alle finali individuali di Cesenatico — Geometria*, a cura di D. Ciaffi:
  https://www.mat.uniroma1.it/sites/default/files/liceomatematico/olimpiadi/geometria_individualisti.pdf
- E. Chen, M. Schindler, *Barycentric Coordinates in Olympiad Geometry*: https://web.evanchen.cc/handouts/bary/bary-full.pdf
- Y. Zhao, *Lemmas in Euclidean Geometry*, *Cyclic Quadrilaterals — The Big Picture*, *Power of a Point*:
  https://yufeizhao.com/olympiad/

Fisica
- R. Feynman, *The Feynman Lectures on Physics*: https://www.feynmanlectures.caltech.edu
- Olimpiadi di Fisica: https://www.olifis.it ; Stage di fisica della Normale: https://stagefisica.sns.it
- J. Kalda, dispense per le olimpiadi di fisica: https://www.ioc.ee/~kalda/ipho/ ; K. Zhou, *Physics Olympiad
  Handouts*: https://knzhou.github.io
- *Feynman's Lost Lecture*, video di minutephysics e 3Blue1Brown: https://youtu.be/xdIjYBtnvZU
