"""Dime di foratura in scala 1:1, 4 fogli A4. Uso: python dime.py -> ../disegni/dime_1a1.pdf"""
import os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle as R, Circle as C
from misure import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "disegni", "dime_1a1.pdf")
ROSSO = "#c62828"
def foglio(pdf, n, titolo, righe, disegna):
    f = plt.figure(figsize=(210/25.4, 297/25.4)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 210); ax.set_ylim(297, 0); ax.axis("off")
    disegna(ax)
    ax.text(105, 236, f"{n}/4  {titolo}", ha="center", fontsize=15, fontweight="bold")
    for i, r in enumerate(righe): ax.text(105, 244 + i*6, r, ha="center", fontsize=10)
    ax.plot([55, 155], [276, 276], "k", lw=1.2)
    for x in range(55, 156, 10): ax.plot([x, x], [273 if x in (55, 155) else 274.5, 276], "k", lw=.8)
    ax.text(105, 282, "Controllo: questa barra deve misurare 100 mm. Stampa al 100%, senza adattare alla pagina.", ha="center", fontsize=9, color=ROSSO)
    pdf.savefig(f); plt.close(f)
X0, Y0 = 7, 10                 # angolo del pezzo sul foglio
def base(ax, y0, y1, alto=False, basso=False, larg=W):
    """tratto del pannello da y0 a y1; linea piena = bordo vero del pannello"""
    x = (210 - larg)/2; a, b = Y0, Y0 + y1 - y0
    ax.plot([x, x], [a, b], "k", lw=1); ax.plot([x+larg]*2, [a, b], "k", lw=1)
    for y, pieno, q in ((a, alto, y0), (b, basso, y1)):
        ax.plot([x, x+larg], [y, y], "k" if pieno else "#777", lw=1 if pieno else .7, ls="-" if pieno else "--")
        ax.text(x+3, y+(5 if y == a else -2), "bordo del pannello" if pieno else f"linea a {q} mm dal bordo alto", fontsize=8, color="#444")
    ax.plot([105, 105], [a, b], color="#777", lw=.5, ls="-.")
    return lambda q: Y0 + q - y0
def foro(ax, y, d, t, x=105):
    ax.add_patch(C((x, y), d/2, fc="none", ec=ROSSO, lw=.9)); ax.plot([x-6, x+6], [y, y], "k", lw=.6); ax.plot([x, x], [y-6, y+6], "k", lw=.6)
    if t: ax.text(x, y+13, t, ha="center", fontsize=10, color=ROSSO)
def flangia(ax, y, d): ax.add_patch(C((105, y), d/2, fc="none", ec="#777", lw=.6, ls=":"))
def d1(ax):
    q = base(ax, 0, 130, alto=True); foro(ax, q(TW_Y), TW_FORO, f"tweeter: foro ø {TW_FORO}\ncentro a {TW_Y}"); flangia(ax, q(TW_Y), TW_D)
def d2(ax):
    q = base(ax, 130, 310); foro(ax, q(WF_Y), WF_FORO, f"woofer: foro ø {WF_FORO}\ncentro a {WF_Y}"); flangia(ax, q(WF_Y), WF_D)
def d3(ax):
    q = base(ax, 370, H, basso=True); foro(ax, q(PR_Y), PR_FORO, f"presa: foro ø {PR_FORO}")
    for x, y in VITI:
        if y > 380: foro(ax, q(y), 4.5, "", 7 + x)
    ax.text(25, q(454)+1.5, "viti ø 4,5", fontsize=9, color=ROSSO)
def d4(ax):
    x = 105 - LARG_INT/2; ax.add_patch(R((x, Y0), LARG_INT, P, fc="none", ec="k"))
    a, b = SETTO_FIN; ax.add_patch(R((105-a/2, Y0+(P-b)/2), a, b, fc="none", ec=ROSSO)); ax.text(105, Y0+P/2, f"finestra {a} x {b}\nangoli arrotondati", ha="center", va="center", fontsize=11, color=ROSSO)
with PdfPages(OUT) as pdf:
    foglio(pdf, 1, "Fronte, tweeter", ["Allinea il bordo alto e i due lati al pannello. Puntinato: flangia da 98.", "Appoggia il tweeter: il corpo deve entrare nel cerchio rosso."], d1)
    foglio(pdf, 2, "Fronte, woofer", ["Traccia sul fronte una linea a 130 mm dal bordo alto e allinea lì il foglio.", "Appoggia il woofer: il cestello entra nel rosso, la flangia (puntinata, 165) lo copre."], d2)
    foglio(pdf, 3, "Retro, presa e viti in basso", ["Allinea il bordo basso del retro. Le altre viti laterali: 40, 178 e 316 mm dal bordo alto,", "a 9 mm dai lati, più una al centro in alto a 9 mm."], d3)
    foglio(pdf, 4, "Setto", ["Allinea ai bordi del pezzo 160 x 196."], d4)
