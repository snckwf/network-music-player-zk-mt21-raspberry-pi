"""Misure delle casse a 2 vie (mm). Unica fonte per disegni, render e piano di taglio.
Quote verticali: distanza dal bordo ALTO della cassa. Cambia qui e rilancia gli altri script."""
S = 18                      # spessore pannelli
W = 196                     # larghezza di tutte le strisce (e della cassa)
H = 494                     # altezza cassa
P = 196                     # profondita' dei fianchi (stessa striscia)
LARG_INT = W - 2 * S        # 160: larghezza interna = lunghezza dei pezzi corti
ALT_INT = H - 2 * S         # 458
PROF = P + 2 * S            # 232: profondita' esterna
LAMA = 4                    # taglio lama
PANN = (1000, 400)
# altoparlanti: diametri esterni nominali; fori presi da schede di modelli con gli stessi dati
# woofer DS18 6PRO300MB-4 (165, 150/300 W, 4 ohm): foro 143, profondita' 73; tweeter Bassface SPLT.1 (98, 150 W, 4 ohm): foro 72, prof. 37
TW_D, TW_FORO, TW_Y = 98, 73, 75
WF_D, WF_FORO, WF_Y = 165, 145, 218
WF_PROF = 73                # profondita' dietro il pannello
TW_PROF = 37
WF_MAG, TW_MAG = 115, 70    # diametro dei magneti
# setto di rinforzo
SETTO_Y = 330               # faccia superiore
SETTO_FIN = (100, 130)      # finestra larghezza x profondita'
# presa rotonda (disegno del venditore: flangia 55, corpo 46,5, alette 48,3)
PR_FORO, PR_FL, PR_Y = 48, 55, 412
# viti del retro: (x, y dal bordo alto)
VITI = [(x, y) for x in (9, W - 9) for y in (40, 178, 316, 454)] + [(W / 2, 9), (W / 2, H - 9)]
# assemblaggio: silicone nero nelle giunte e poi viti 4 x 50 svasate
VITI_CORPO = (40, 156)      # sui fianchi, dal bordo davanti; al centro dello spessore di sopra, setto e sotto
VITI_FRONTE = VITI          # stesse posizioni del retro
# crossover sul retro, zona libera
XO_Y = (60, 300)
XO_L = 140
VOL_LORDO = LARG_INT * P * ALT_INT / 1e6
VOL_NETTO = VOL_LORDO - (LARG_INT * P - SETTO_FIN[0] * SETTO_FIN[1]) * S / 1e6 - 0.75
if __name__ == "__main__":
    print(f"esterno {W} x {H} x {PROF}; lordo {VOL_LORDO:.1f} l, netto {VOL_NETTO:.1f} l")
