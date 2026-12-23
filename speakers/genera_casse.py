"""Modello FreeCAD di una cassa (le due sono uguali). Misure da ../script/misure.py.
Uso: freecadcmd genera_casse.py -> casse_2_vie.FCStd e casse_2_vie.step
Assi: x larghezza, y profondita' (0 = faccia del fronte), z altezza."""
import os, sys
import FreeCAD as App, Part
from FreeCAD import Vector as V
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(QUI, "..", "script"))
sys.dont_write_bytecode = True
from misure import *
Z = lambda y: H - y
box = lambda x, y, z, a, b, c: Part.makeBox(a, b, c, V(x, y, z))
cil = lambda x, z, d, y0, y1: Part.makeCylinder(d/2, y1-y0, V(x, y0, z), V(0, 1, 0))
M = W/2
fronte = box(0, 0, 0, W, S, H).cut(cil(M, Z(TW_Y), TW_FORO, -1, S+1)).cut(cil(M, Z(WF_Y), WF_FORO, -1, S+1))
retro = box(0, S+P, 0, W, S, H).cut(cil(M, Z(PR_Y), PR_FORO, S+P-1, PROF+1))
for x, y in VITI: retro = retro.cut(cil(x, Z(y), 4.5, S+P-1, PROF+1))
a, b = SETTO_FIN
legno = {"Fronte": fronte, "Retro": retro, "Fianco_sx": box(0, S, 0, S, P, H), "Fianco_dx": box(W-S, S, 0, S, P, H),
    "Sopra": box(S, S, H-S, LARG_INT, P, S), "Sotto": box(S, S, 0, LARG_INT, P, S),
    "Setto": box(S, S, Z(SETTO_Y+S), LARG_INT, P, S).cut(box(M-a/2, S+(P-b)/2, Z(SETTO_Y+S)-1, a, b, S+2))}
def altop(y, d, f, prof, mag):
    z = Z(y)
    return cil(M, z, d, -5, 0).fuse(Part.makeCone(f/2-2, min(mag, f-4)/2, prof-26, V(M, 0, z), V(0, 1, 0)) if mag < f-4 else cil(M, z, f-3, 0, prof-26)).fuse(cil(M, z, mag, prof-26, prof))
comp = {"Tweeter_ingombro": altop(TW_Y, TW_D, TW_FORO, TW_PROF, TW_MAG), "Woofer_ingombro": altop(WF_Y, WF_D, WF_FORO, WF_PROF, WF_MAG),
    "Presa_ingombro": cil(M, Z(PR_Y), PR_FL, PROF, PROF+2.7).fuse(cil(M, Z(PR_Y), 46.5, PROF-14.3, PROF)),
    "Crossover_ingombro": box(M-50, S+P-28, Z(255), 100, 28, 140)}
doc = App.newDocument("casse_2_vie"); ogg = []
for nome, d in (("Legno", legno), ("Componenti", comp)):
    g = doc.addObject("App::DocumentObjectGroup", nome)
    for k, s in d.items():
        o = doc.addObject("Part::Feature", k); o.Shape = s; g.addObject(o); ogg.append(o)
doc.recompute()
err = 0
for i, p in enumerate(ogg):
    if not p.Shape.isValid(): err += 1; print("NON VALIDO", p.Name)
    for q in ogg[i+1:]:
        v = p.Shape.common(q.Shape).Volume
        if v > 1: err += 1; print("INTERFERENZA", p.Name, q.Name, round(v), "mm3")
bb = Part.makeCompound(list(legno.values())).BoundBox
print("legno", bb.XLength, bb.ZLength, bb.YLength, "errori", err)
doc.saveAs(os.path.join(QUI, "casse_2_vie.FCStd")); Part.export(ogg, os.path.join(QUI, "casse_2_vie.step")); print("salvato")
