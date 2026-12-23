"""Modello FreeCAD del subwoofer. Misure da ../misure_sub.py.
Uso: freecadcmd genera_sub.py -> subwoofer.FCStd e subwoofer.step
Assi: x larghezza, y profondita' (0 = faccia del fronte), z altezza."""
import os, sys
import FreeCAD as App, Part
from FreeCAD import Vector as V
sys.dont_write_bytecode = True
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(QUI, ".."))
from misure_sub import *
Z = lambda y: H - y
box = lambda x, y, z, a, b, c: Part.makeBox(a, b, c, V(x, y, z))
cil = lambda x, z, d, y0, y1: Part.makeCylinder(d/2, y1-y0, V(x, y0, z), V(0, 1, 0))
M = W/2; XT = W - TB_X   # a sinistra visto da dietro = x alta
fronte = box(0, 0, 0, W, S, H).cut(cil(M, M, WF_FORO, -1, S+1))
retro = box(0, S+P, 0, W, S, H).cut(cil(XT, Z(TB_Y), TB_D, S+P-1, PROF+1)).cut(cil(M, Z(PR_Y), PR_FORO, S+P-1, PROF+1))
for x, y in VITI: retro = retro.cut(cil(x, Z(y), 4.5, S+P-1, PROF+1))
gruppi = {
 "Legno": {"Fronte": fronte, "Retro": retro, "Fianco_1": box(0, S, 0, S, P, H), "Fianco_2": box(W-S, S, 0, S, P, H),
   "Sopra": box(S, S, H-S, INT, P, S), "Sotto": box(S, S, 0, INT, P, S), "Traversa": box(S, S+TR_P, M-S/2, INT, TR_H, S)},
 "Componenti": {"Woofer_ingombro": cil(M, M, WF_D, -5, 0).fuse(Part.makeCone(88, WF_MAG/2, 62, V(M, 0, M), V(0, 1, 0))).fuse(cil(M, M, WF_MAG, 62, WF_PROF)),
   "Tubo_DN75": cil(XT, Z(TB_Y), TB_D, PROF-TB_L, PROF).cut(cil(XT, Z(TB_Y), 71.2, PROF-TB_L-1, PROF+1)),
   "Presa_ingombro": cil(M, Z(PR_Y), PR_FL, PROF, PROF+2.7).fuse(cil(M, Z(PR_Y), 46.5, PROF-35, PROF))},
 "Fonoassorbente": {"Fianco_1_basso": box(S, S+3, S, 30, P-6, INT/2-9), "Fianco_1_alto": box(S, S+3, M+9, 30, P-6, INT/2-9),
   "Fianco_2_basso": box(W-S-30, S+3, S, 30, P-6, INT/2-9), "Fondo": box(S+30, S+3, S, INT-60, P-6, 30)}}
doc = App.newDocument("subwoofer"); ogg = []
for nome, d in gruppi.items():
    g = doc.addObject("App::DocumentObjectGroup", nome)
    for k, s in d.items():
        o = doc.addObject("Part::Feature", ("Fono_" if nome == "Fonoassorbente" else "") + k); o.Shape = s; g.addObject(o); ogg.append(o)
doc.recompute(); err = 0
for i, p in enumerate(ogg):
    if not p.Shape.isValid(): err += 1; print("NON VALIDO", p.Name)
    for q in ogg[i+1:]:
        v = p.Shape.common(q.Shape).Volume
        if v > 1: err += 1; print("INTERFERENZA", p.Name, q.Name, round(v), "mm3")
bb = Part.makeCompound([o.Shape for o in ogg[:7]]).BoundBox
print("legno", bb.XLength, bb.ZLength, bb.YLength, "errori", err)
doc.saveAs(os.path.join(QUI, "subwoofer.FCStd")); Part.export(ogg, os.path.join(QUI, "subwoofer.step")); print("salvato")
