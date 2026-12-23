"""Piano di taglio e disegno quotato (PNG + PDF). Uso: python disegni.py"""
import os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as R, Circle as C, Polygon
from misure import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "disegni")
plt.rcParams["font.family"] = ["DejaVu Sans"]
TEAL, LEGNO, SCARTO, ROSSO = "#0f766e", "#e9c998", "#eceff1", "#c62828"

def salva(fig, nome):
    for e in ("png", "pdf"):
        fig.savefig(os.path.join(OUT, f"{nome}.{e}"), dpi=130, facecolor="white")
    plt.close(fig)

def quota(ax, p, q, testo, off=0, col="#333", fs=9):
    """quota orizzontale o verticale tra p e q, spostata di off"""
    (x0, y0), (x1, y1) = p, q
    if y0 == y1:
        y = y0 + off
        for x in (x0, x1): ax.plot([x, x], [y0, y], color=col, lw=.5)
        ax.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<->", color=col, lw=.9, shrinkA=0, shrinkB=0))
        ax.text((x0 + x1) / 2, y, testo, ha="center", va="center", fontsize=fs, color=col, bbox=dict(fc="white", ec="none", pad=1))
    else:
        x = x0 + off
        for y in (y0, y1): ax.plot([x0, x], [y, y], color=col, lw=.5)
        ax.annotate("", (x, y0), (x, y1), arrowprops=dict(arrowstyle="<->", color=col, lw=.9, shrinkA=0, shrinkB=0))
        ax.text(x, (y0 + y1) / 2, testo, ha="center", va="center", rotation=90, fontsize=fs, color=col, bbox=dict(fc="white", ec="none", pad=1))

# ---------------------------------------------------------------- piano di taglio
fig, axs = plt.subplots(3, 1, figsize=(12, 15.2))
fig.subplots_adjust(top=.915, bottom=.06, left=.05, right=.97, hspace=.22)
fig.suptitle("Piano di taglio: 3 pannelli 1000 x 400 x 18 per 2 casse", fontsize=17, fontweight="bold", color=TEAL, y=.975)
fig.text(.5, .945, "Lama 4 mm. Tutte le strisce larghe 196: stessa regolazione della guida per tutte. Freccia = vena del legno.", ha="center", fontsize=11)
piani = [("Pannello 1", [[("Fronte A", H), ("Fronte B", H)], [("Retro A", H), ("Retro B", H)]]),
         ("Pannello 2", [[("Fianco A", H), ("Fianco A", H)], [("Fianco B", H), ("Fianco B", H)]]),
         ("Pannello 3", [[("Sopra A", LARG_INT), ("Sotto A", LARG_INT), ("Setto A", LARG_INT), ("Sopra B", LARG_INT), ("Sotto B", LARG_INT), ("Setto B", LARG_INT)], []])]
for ax, (t, strisce) in zip(axs, piani):
    ax.add_patch(R((0, 0), *PANN, fc=SCARTO, ec="#555", lw=1.4, hatch="//", alpha=.9))
    for i, st in enumerate(strisce):
        y = 400 - W if i == 0 else 400 - 2 * W - LAMA
        x = 0
        if not st:
            ax.add_patch(R((0, 0), 1000, 400 - W - LAMA, fc="#f7f9fa", ec="#555", lw=1, ls="--"))
            ax.text(500, 100, "Avanzo 1000 x circa 200: tienilo intero (prove dei fori e ricambio)", ha="center", va="center", fontsize=11)
        for nome, l in st:
            ax.add_patch(R((x, y), l, W, fc=LEGNO, ec="black", lw=1.3))
            ax.text(x + l / 2, y + W / 2 + 16, nome, ha="center", va="center", fontsize=12 if l > 200 else 10.5, fontweight="bold")
            ax.text(x + l / 2, y + W / 2 - 20, f"{l} x {W}", ha="center", va="center", fontsize=10.5)
            ax.annotate("", (x + l / 2 + 45, y + 25), (x + l / 2 - 45, y + 25), arrowprops=dict(arrowstyle="<->", color="#8a5a1a", lw=1.2))
            x += l + LAMA
    quota(ax, (0, 400), (1000, 400), "1000", 28); quota(ax, (0, 0), (0, 400), "400", -28)
    ax.set_title(t, loc="left", fontsize=13, fontweight="bold")
    ax.set_xlim(-50, 1015); ax.set_ylim(-12, 445); ax.set_aspect("equal"); ax.axis("off")
fig.text(.5, .025, "Taglia prima per il lungo, poi per il corto con un fermo di battuta: 8 pezzi da 494 e 6 da 160.", ha="center", fontsize=11.5, color=ROSSO)
salva(fig, "piano_taglio")

# ---------------------------------------------------------------- disegno quotato
Y = lambda y: H - y
fig, axs = plt.subplots(1, 3, figsize=(17, 11.4), gridspec_kw=dict(width_ratios=[1, 1.1, 1]))
fig.subplots_adjust(top=.87, bottom=.12, left=.02, right=.985, wspace=.02)
fig.suptitle(f"Cassa a 2 vie: {W} x {H} x {PROF} mm, circa {VOL_NETTO:.0f} litri netti, chiusa".replace(".", ","), fontsize=18, fontweight="bold", color=TEAL, y=.965)
fig.text(.5, .915, "Quote in mm. In rosso le misure prese da altoparlanti simili: prova i tuoi pezzi sulle dime prima di forare.", ha="center", fontsize=12, color=ROSSO)
for ax, t in zip(axs, ("FRONTE", "SEZIONE DI LATO", "RETRO (visto da dietro)")):
    ax.set_title(t, fontsize=13, fontweight="bold"); ax.set_aspect("equal"); ax.axis("off"); ax.set_ylim(-60, H + 48)
ax = axs[0]
ax.add_patch(R((0, 0), W, H, fc=LEGNO, ec="k", lw=1.5))
for yy, d, f, n in ((TW_Y, TW_D, TW_FORO, "tweeter"), (WF_Y, WF_D, WF_FORO, "woofer")):
    ax.add_patch(C((W / 2, Y(yy)), d / 2, fc="#d9dde1", ec="k", lw=1.2))
    ax.add_patch(C((W / 2, Y(yy)), f / 2, fc="white", ec=ROSSO, lw=1.2, ls="--"))
    ax.text(W / 2, Y(yy) + 2, f"{n} ø {d}\nforo ø {f}", ha="center", va="center", fontsize=10, color=ROSSO)
ax.plot([W / 2] * 2, [-8, H + 8], color="#888", lw=.6, ls="-.")
ax.add_patch(R((0, Y(SETTO_Y + S)), W, S, fc="none", ec="#8a5a1a", ls=":", lw=1)); ax.text(W / 2, Y(SETTO_Y + S / 2), "setto interno", ha="center", va="center", fontsize=8.5, color="#8a5a1a")
quota(ax, (0, 0), (W, 0), f"{W}", -30); quota(ax, (0, 0), (0, H), f"{H}", -58)
quota(ax, (0, Y(TW_Y)), (0, H), f"{TW_Y}", -24); quota(ax, (W, Y(WF_Y)), (W, H), f"{WF_Y}", 26); quota(ax, (0, 0), (98, 0), "98", -14, fs=8)
ax.set_xlim(-80, 250)
ax = axs[1]                 # sezione: fronte a sinistra
for x, y, w, h in ((0, 0, S, H), (S + P, 0, S, H), (S, H - S, P, S), (S, 0, P, S)):
    ax.add_patch(R((x, y), w, h, fc=LEGNO, ec="k", lw=1.2, hatch="///"))
ax.add_patch(R((S, S), P, ALT_INT, fc="#fbfbfb", ec="k", lw=.6))
f0 = (P - SETTO_FIN[1]) / 2
for x, w in ((S, f0), (S + f0 + SETTO_FIN[1], f0)): ax.add_patch(R((x, Y(SETTO_Y + S)), w, S, fc=LEGNO, ec="k", hatch="///"))
FON = "#b9d6e8"
for x, y, w, h in ((S + P - 120, Y(SETTO_Y), 120, SETTO_Y - S), (S, S, P, Y(SETTO_Y + S) - S)):
    ax.add_patch(R((x, y), w, h, fc=FON, ec="none", alpha=.45))
ax.add_patch(R((S + P - 140, H - S - 30), 140, 30, fc=FON, ec="#4a7d9b", lw=.8)); ax.add_patch(R((S, S), P, 30, fc=FON, ec="#4a7d9b", lw=.8))
ax.text(S + P / 2, 33, "fonoassorbente 30", ha="center", va="center", fontsize=9, color="#1f4e68")
def alt(yy, d, f, prof, mag):
    c = Y(yy)
    ax.add_patch(C((0, 0), 0)); ax.add_patch(R((-5, c - d / 2), 5, d, fc="#555", ec="k"))
    ax.add_patch(R((0, c - f / 2), S, f, fc="white", ec=ROSSO, ls="--"))
    ax.add_patch(Polygon([(0, c - f / 2 + 2), (0, c + f / 2 - 2), (prof - 26, c + mag / 2), (prof - 26, c - mag / 2)], fc="#c6ccd2", ec="k"))
    ax.add_patch(R((prof - 26, c - mag / 2), 26, mag, fc="#6b747d", ec="k"))
alt(TW_Y, TW_D, TW_FORO, TW_PROF, TW_MAG); alt(WF_Y, WF_D, WF_FORO, WF_PROF, WF_MAG)
ax.add_patch(R((S + P - 28, Y(260)), 28, 150, fc="#7fae7f", ec="k")); ax.text(S + P - 14, Y(185), "crossover", rotation=90, ha="center", va="center", fontsize=9)
ax.add_patch(R((S + P, Y(PR_Y + 24)), S, 48, fc="#333", ec="k")); ax.add_patch(R((S + P - 14, Y(PR_Y) - 8), 14, 16, fc="#999", ec="k"))
ax.text(S + P / 2 - 6, Y(SETTO_Y + S / 2) + 0, f"finestra {SETTO_FIN[0]} x {SETTO_FIN[1]}", ha="center", va="center", fontsize=8.5)
quota(ax, (0, 0), (PROF, 0), f"{PROF}", -44); quota(ax, (S, 0), (S + P, 0), f"{P}", -22); quota(ax, (0, 0), (S, 0), f"{S}", -22, fs=8)
quota(ax, (PROF, Y(SETTO_Y)), (PROF, H), f"{SETTO_Y}", 24); quota(ax, (PROF, S), (PROF, H - S), f"{ALT_INT} interni", 48)
quota(ax, (0, Y(WF_Y) + 40), (WF_PROF, Y(WF_Y) + 40), f"{WF_PROF}", 0, ROSSO, 8.5)
ax.set_xlim(-25, 310)
ax = axs[2]
ax.add_patch(R((0, 0), W, H, fc=LEGNO, ec="k", lw=1.5))
for x, y in VITI: ax.add_patch(C((x, Y(y)), 4, fc="#444", ec="k"))
ax.add_patch(C((W / 2, Y(PR_Y)), PR_FL / 2, fc="#444", ec="k")); ax.add_patch(C((W / 2, Y(PR_Y)), PR_FORO / 2, fc="white", ec="k", ls="--"))
ax.text(W / 2, Y(PR_Y), f"presa\nforo ø {PR_FORO}", ha="center", va="center", fontsize=9.5)
ax.add_patch(R(((W - XO_L) / 2, Y(XO_Y[1])), XO_L, XO_Y[1] - XO_Y[0], fc="none", ec="#2e7d32", ls="--", lw=1.4))
ax.text(W / 2, Y(180), f"spazio per il crossover\n(dentro)\nmax {XO_L} x {XO_Y[1]-XO_Y[0]}", ha="center", va="center", fontsize=10, color="#2e7d32")
quota(ax, (0, Y(PR_Y)), (0, H), f"{PR_Y}", -50)
prev = 0
for y in (40, 178, 316, 454):
    quota(ax, (W, Y(y)), (W, Y(prev)), f"{y-prev}", 24); prev = y
quota(ax, (W, 0), (W, Y(454)), "40", 24); quota(ax, (0, 0), (9, 0), "9", -22, fs=8)
ax.text(W / 2, -38, "10 viti da legno 4 x 40, a 9 mm dal bordo", ha="center", fontsize=10)
ax.set_xlim(-75, 245)
fig.text(.5, .055, "Corpo e fronte con silicone nero e viti 4 x 50. Retro avvitato su guarnizione, così puoi riaprire per crossover e materiale fonoassorbente.", ha="center", fontsize=11.5)
fig.text(.5, .028, "Interno 160 x 196 x 458. Il tweeter sta in alto, all'altezza delle orecchie se la cassa è su un mobile o uno stativo.", ha="center", fontsize=11.5)
salva(fig, "disegno_quotato")
