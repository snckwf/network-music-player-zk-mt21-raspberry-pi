"""Piano di taglio, disegno quotato, dime 1:1 e schema del subwoofer. Uso: python disegni_sub.py"""
import os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle as R, Circle as C, Polygon
from misure_sub import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "disegni")
TEAL, LEGNO, ROSSO, FON = "#0f766e", "#e9c998", "#c62828", "#b9d6e8"
Y = lambda y: H - y
def salva(f, n):
    for e in ("png", "pdf"): f.savefig(os.path.join(OUT, f"{n}.{e}"), dpi=130, facecolor="white")
    plt.close(f)
def quota(ax, p, q, t, off=0, fs=9.5):
    (x0, y0), (x1, y1) = p, q; o = y0 == y1; k = dict(color="#333")
    a, b = ((x0, y0+off), (x1, y0+off)) if o else ((x0+off, y0), (x0+off, y1))
    for u, v in ((p, a), (q, b)): ax.plot([u[0], v[0]], [u[1], v[1]], lw=.5, **k)
    ax.annotate("", a, b, arrowprops=dict(arrowstyle="<->", lw=.9, shrinkA=0, shrinkB=0, **k))
    ax.text((a[0]+b[0])/2, (a[1]+b[1])/2, t, ha="center", va="center", rotation=0 if o else 90, fontsize=fs, bbox=dict(fc="white", ec="none", pad=1), **k)
# ---- taglio
f, axs = plt.subplots(2, 1, figsize=(12, 11.2)); f.subplots_adjust(top=.88, bottom=.08, left=.05, right=.97, hspace=.2)
f.suptitle("Subwoofer: 2 pannelli 1000 x 400 x 18, uguali tra loro", fontsize=17, fontweight="bold", color=TEAL, y=.965)
f.text(.5, .915, "Lama 4 mm. Freccia = vena del legno.", ha="center", fontsize=11)
for ax, n, nomi in zip(axs, (1, 2), (("Fronte", "Fianco", "Sopra"), ("Retro", "Fianco", "Sotto"))):
    ax.add_patch(R((0, 0), 1000, 400, fc="#eceff1", ec="#555", hatch="//")); x = 0
    for nome, l, h in zip(nomi, (H, H, INT), (W, P, P)):
        ax.add_patch(R((x, 400-h), l, h, fc=LEGNO, ec="k", lw=1.3)); ax.text(x+l/2, 400-h/2, f"{nome}\n{l} x {h}", ha="center", va="center", fontsize=13, fontweight="bold")
        ax.annotate("", (x+l/2+50, 400-h+35), (x+l/2-50, 400-h+35), arrowprops=dict(arrowstyle="<->", color="#8a5a1a"))
        x += l + LAMA
    if n == 1:
        ax.add_patch(R((0, 0), INT, TR_H, fc="#f3dfbd", ec="k", lw=1.3)); ax.text(INT/2, TR_H/2, f"Traversa {TR_L} x {TR_H}", ha="center", va="center", fontsize=11, fontweight="bold")
    quota(ax, (0, 400), (1000, 400), "1000", 26); quota(ax, (0, 0), (0, 400), "400", -28)
    ax.set_title(f"Pannello {n}", loc="left", fontsize=13, fontweight="bold"); ax.set_xlim(-50, 1015); ax.set_ylim(-10, 440); ax.set_aspect("equal"); ax.axis("off")
f.text(.5, .03, "Taglia prima di traverso (340, 340, 304), poi porta ogni pezzo in larghezza.", ha="center", fontsize=11.5, color=ROSSO)
salva(f, "piano_taglio_sub")
# ---- quotato
f, axs = plt.subplots(1, 3, figsize=(18, 8.6), gridspec_kw=dict(width_ratios=[1, 1.08, 1])); f.subplots_adjust(top=.84, bottom=.1, left=.01, right=.99, wspace=.02)
f.suptitle(f"Subwoofer reflex: {W} x {H} x {PROF} mm, circa {VOL_NETTO:.0f} litri netti, accordo circa 38 Hz", fontsize=18, fontweight="bold", color=TEAL, y=.965)
for ax, t in zip(axs, ("FRONTE", "SEZIONE DI LATO", "RETRO (visto da dietro)")):
    ax.set_title(t, fontsize=13, fontweight="bold"); ax.set_aspect("equal"); ax.axis("off"); ax.set_ylim(-62, H+22); ax.set_xlim(-65, 440)
ax = axs[0]; ax.set_xlim(-75, 400); M = W/2
ax.add_patch(R((0, 0), W, H, fc=LEGNO, ec="k", lw=1.5)); ax.add_patch(C((M, M), WF_D/2, fc="#d9dde1", ec="k")); ax.add_patch(C((M, M), WF_FORO/2, fc="white", ec=ROSSO, ls="--", lw=1.3))
ax.text(M, M, f"woofer ø {WF_D}\nforo ø {WF_FORO}", ha="center", va="center", fontsize=12, color=ROSSO)
quota(ax, (0, 0), (W, 0), str(W), -40); quota(ax, (0, 0), (M, 0), "170", -18); quota(ax, (0, 0), (0, H), str(H), -45); quota(ax, (W, M), (W, H), "170", 25)
ax = axs[1]
for r in ((0, 0, S, H), (S+P, 0, S, H), (S, H-S, P, S), (S, 0, P, S)): ax.add_patch(R(r[:2], *r[2:], fc=LEGNO, ec="k", hatch="///"))
ax.add_patch(R((S, S), P, INT, fc="#fbfbfb", ec="k", lw=.6)); ax.add_patch(R((S, S), P, 30, fc=FON, ec="#4a7d9b")); ax.text(S+P/2, S+15, "fonoassorbente 30", ha="center", va="center", fontsize=10, color="#1f4e68")
ax.add_patch(R((-5, M-WF_D/2), 5, WF_D, fc="#555", ec="k")); ax.add_patch(R((0, M-WF_FORO/2), S, WF_FORO, fc="white", ec=ROSSO, ls="--"))
ax.add_patch(Polygon([(0, M-88), (0, M+88), (62, M+WF_MAG/2), (62, M-WF_MAG/2)], fc="#c6ccd2", ec="k")); ax.add_patch(R((62, M-WF_MAG/2), 33, WF_MAG, fc="#6b747d", ec="k"))
ax.add_patch(R((PROF-TB_L, Y(TB_Y)-TB_D/2), TB_L, TB_D, fc="#dfe3e6", ec="k", lw=1.3)); ax.text(PROF-TB_L/2, Y(TB_Y), f"tubo HT DN{TB_D}", ha="center", va="center", fontsize=11)
ax.add_patch(R((S+TR_P, M-S/2), TR_H, S, fc=LEGNO, ec="k", hatch="///")); ax.text(S+TR_P+28, M-22, "traversa", ha="center", fontsize=10)
ax.add_patch(R((S+P, Y(PR_Y)-24), S, 48, fc="#333", ec="k"))
quota(ax, (PROF-TB_L, Y(TB_Y)-TB_D/2), (PROF, Y(TB_Y)-TB_D/2), str(TB_L), -14); quota(ax, (0, 0), (PROF, 0), str(PROF), -44); quota(ax, (S, 0), (S+P, 0), str(P), -20); quota(ax, (PROF, S), (PROF, H-S), f"{INT} interni", 28)
quota(ax, (S, M-S/2), (S+TR_P, M-S/2), str(TR_P), -26)
ax = axs[2]
ax.add_patch(R((0, 0), W, H, fc=LEGNO, ec="k", lw=1.5))
for x, y in VITI: ax.add_patch(C((x, Y(y)), 4, fc="#444", ec="k"))
ax.add_patch(C((TB_X, Y(TB_Y)), TB_D/2, fc="white", ec="k", lw=1.4)); ax.text(TB_X, Y(TB_Y), f"tubo\nforo ø {TB_D}", ha="center", va="center", fontsize=10.5)
ax.add_patch(C((M, Y(PR_Y)), PR_FL/2, fc="#444")); ax.add_patch(C((M, Y(PR_Y)), PR_FORO/2, fc="white", ec="k", ls="--")); ax.text(M, Y(PR_Y), f"presa\nø {PR_FORO}", ha="center", va="center", fontsize=9.5)
quota(ax, (0, H), (TB_X, H), str(TB_X), 14); quota(ax, (0, Y(TB_Y)), (0, H), str(TB_Y), -18); quota(ax, (0, Y(PR_Y)), (0, H), str(PR_Y), -46)
prev = 0
for y in (40, 170, 300, H): quota(ax, (W, Y(y)), (W, Y(prev)), str(y-prev), 22); prev = y
quota(ax, (0, 0), (110, 0), "110", -18); quota(ax, (110, 0), (230, 0), "120", -18); quota(ax, (230, 0), (W, 0), "110", -18)
ax.text(M, -52, "10 viti da legno 4 x 40, a 9 mm dal bordo", ha="center", fontsize=11)
f.text(.5, .03, "Quote in mm. Tubo ad almeno 10 cm dal muro.", ha="center", fontsize=12); salva(f, "disegno_quotato_sub")
# ---- dime
def foglio(pdf, n, t, righe, dis):
    f = plt.figure(figsize=(210/25.4, 297/25.4)); ax = f.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 210); ax.set_ylim(297, 0); ax.axis("off"); dis(ax)
    ax.text(105, 238, f"{n}/2  {t}", ha="center", fontsize=15, fontweight="bold")
    for i, r in enumerate(righe): ax.text(105, 246+i*6, r, ha="center", fontsize=10)
    ax.plot([55, 155], [276, 276], "k", lw=1.2)
    for x in range(55, 156, 10): ax.plot([x, x], [273, 276], "k", lw=.8)
    ax.text(105, 282, "Controllo: la barra deve misurare 100 mm. Stampa al 100%, senza adattare alla pagina.", ha="center", fontsize=9, color=ROSSO); pdf.savefig(f); plt.close(f)
def foro(ax, x, y, d, t):
    ax.add_patch(C((x, y), d/2, fc="none", ec=ROSSO, lw=.9)); ax.plot([x-8, x+8], [y, y], "k", lw=.6); ax.plot([x, x], [y-8, y+8], "k", lw=.6); ax.text(x, y+15, t, ha="center", fontsize=10, color=ROSSO)
def d1(ax):
    foro(ax, 105, 112, WF_FORO, f"woofer: foro ø {WF_FORO}"); ax.plot([105, 105], [8, 216], color="#777", lw=.5, ls="-."); ax.plot([6, 204], [112, 112], color="#777", lw=.5, ls="-.")
def d2(ax):
    ax.plot([20, 20], [15, 205], "k", lw=1); ax.plot([20, 200], [15, 15], "k", lw=1); ax.text(24, 21, "angolo in alto a sinistra del retro, visto da dietro", fontsize=9)
    foro(ax, 20+TB_X, 15+TB_Y, TB_D, f"tubo: foro ø {TB_D}")
    for x, y in VITI:
        if x < 180 and y < 180: ax.add_patch(C((20+x, 15+y), 2.25, fc="none", ec=ROSSO)); ax.plot([17+x, 23+x], [15+y]*2, "k", lw=.5); ax.plot([20+x]*2, [12+y, 18+y], "k", lw=.5)
with PdfPages(os.path.join(OUT, "dime_1a1_sub.pdf")) as pdf:
    foglio(pdf, 1, "Fronte, woofer", ["Traccia sul fronte le due mezzerie a 170 mm e fai combaciare le linee tratteggiate."], d1)
    foglio(pdf, 2, "Retro, tubo reflex", ["Prova il foro sull'avanzo: il tubo deve entrare giusto. Presa: centro a 170 mm da sinistra", f"e {PR_Y} mm dall'alto, foro {PR_FORO}."], d2)
# ---- schema
f, ax = plt.subplots(figsize=(15, 6.6)); f.subplots_adjust(0, 0, 1, 1); ax.set_xlim(0, 1500); ax.set_ylim(660, 0); ax.axis("off")
def bl(x, y, w, h, t, s=""):
    ax.add_patch(R((x, y), w, h, fc="#eef3fb", ec="#1f3a6e", lw=1.5)); ax.text(x+w/2, y+24, t, ha="center", fontsize=13, fontweight="bold", color="#1f3a6e"); ax.text(x+w/2, y+46, s, ha="center", fontsize=10, color="#555")
def pin(x, y, t, sx): ax.add_patch(C((x, y), 5, fc="#1f3a6e")); ax.text(x+(12 if sx else -12), y+5, t, ha="left" if sx else "right", fontsize=11.5)
def ln(p, c): ax.plot(*zip(*p), color=c, lw=2.6, solid_joinstyle="round")
r, n = "#d62828", "#111"
ax.text(30, 42, "Subwoofer: collegamenti", fontsize=19, fontweight="bold"); ax.text(30, 70, "Rosso = positivo, nero = negativo. Le due bobine da 8 Ω sono in parallelo: 4 Ω.", fontsize=12, color="#444")
bl(30, 170, 240, 180, "ZK-MT21", "piastra SUB, una sola RCA"); bl(620, 170, 210, 180, "Presa rotonda", "sul retro della cassa"); bl(1130, 110, 330, 310, "Dayton SD215A-88", "2 bobine da 8 Ω")
ln([(270, 260), (620, 260)], r); ln([(270, 310), (620, 310)], n); ax.text(445, 242, "spina RCA, cavo 2 x 1,5 mm², fili nudi", ha="center", fontsize=11, color="#444")
ln([(830, 260), (960, 260), (960, 205), (1130, 205)], r); ln([(960, 260), (960, 325), (1130, 325)], r); ln([(830, 310), (900, 310), (900, 375), (1130, 375)], n); ln([(1040, 375), (1040, 255), (1130, 255)], n)
ax.add_patch(C((960, 260), 6, fc=r)); ax.add_patch(C((1040, 375), 6, fc=n)); ax.plot([960], [325], alpha=0)
for x, y, t, s in ((270, 260, "centrale +", 0), (270, 310, "esterno −", 0), (620, 260, "+ rosso", 1), (620, 310, "− nero", 1), (830, 260, "", 1), (830, 310, "", 1), (1130, 205, "bobina 1 +", 1), (1130, 255, "bobina 1 −", 1), (1130, 325, "bobina 2 +", 1), (1130, 375, "bobina 2 −", 1)): pin(x, y, t, s)
for i, t in enumerate(("Tester sulla presa, cavo dell'ampli staccato: circa 3 Ω. Se leggi circa 6 una bobina è staccata, se leggi circa 13 sono in serie.",
    "Se inverti una sola bobina le due si annullano: il cono quasi non si muove. Spegni subito e controlla.",
    "Il negativo non va unito a massa né ai negativi di RIGHT e LEFT. Collega e scollega solo ad ampli spento.")): ax.text(30, 500+i*34, "•  "+t, fontsize=12)
f.savefig(os.path.join(OUT, "schema_sub.png"), dpi=130, facecolor="white"); f.savefig(os.path.join(OUT, "schema_sub.svg")); plt.close(f)
