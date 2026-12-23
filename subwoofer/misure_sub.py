"""Misure del subwoofer (mm). Quote verticali dal bordo ALTO, orizzontali da sinistra."""
S = 18; W = H = 340; P = 325; LAMA = 4
INT = W - 2*S               # 304
PROF = P + 2*S              # 361
# Dayton Audio SD215A-88: esterno 216, foro 180, profondita' totale 95, 5 viti
WF_D, WF_FORO, WF_PROF, WF_MAG = 216, 180, 95, 130   # magnete stimato
# reflex: tubo HT DN75 (interno 71,2), lungo 254 compreso lo spessore del retro
TB_D, TB_L, TB_X, TB_Y = 75, 254, 75, 75             # centro visto da DIETRO, in alto a sinistra
PR_FORO, PR_FL, PR_Y = 48, 55, 260
VITI = [(x, y) for x in (9, W-9) for y in (40, 170, 300)] + [(x, y) for x in (110, 230) for y in (9, H-9)]
VITI_CORPO, VITI_TRAV = (60, 162, 265), (214, 242)   # viti 4 x 50 sui fianchi, dal bordo davanti
VITI_FRONTE = VITI          # silicone nero e poi viti
TR_L, TR_H = INT, 56        # traversa tra i fianchi, ricavata dallo sfrido
TR_P = 200                  # distanza dall'interno del fronte
VOL_LORDO = INT*INT*P/1e6
VOL_NETTO = VOL_LORDO - 3.1416*(TB_D/2)**2*(TB_L-S)/1e6 - 1.3 - TR_L*TR_H*S/1e6
if __name__ == "__main__": print(f"esterno {W} x {H} x {PROF}, lordo {VOL_LORDO:.1f} l, netto {VOL_NETTO:.1f} l")
