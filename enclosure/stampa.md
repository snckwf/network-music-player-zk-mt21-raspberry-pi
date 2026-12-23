# Lettore di rete ZK-MT21 - istruzioni di stampa
**Progetto in corso: niente e' ancora stato stampato ne' montato, le misure dei componenti sono ipotesi. Stampa prima i provini.**

Contenitore per Raspberry Pi 4 + DAC ES9023 + amplificatore ZK-MT21, esterno **348 x 150 x 119 mm**.
Frontale e retro in **pezzo unico stampato con la faccia in ALTO**: verde (traslucido) sotto, nero sopra, con scritte e disegni vuoti nel nero
che si illuminano dal dietro con strisce LED 12 V.

Stampante delle prove: **Anycubic Kobra 3 Max, ugello 0,4, piatto 420 x 420**. Slicer: **Anycubic Slicer Next**.
**Serve un piatto grande**: base, corpo e coperchio sono lunghi 348 mm, solaio, frontale e retro 341,5 mm.

## Cartelle
| Cartella | Contenuto |
|---|---|
| `stl/` | un STL per pezzo, **gia' orientato per la stampa** e appoggiato a z = 0 (non ruotarlo) |
| `3mf/` | progetti per Anycubic Slicer Next con filamenti, colori, cambio e stiratura gia' impostati |
| `step/` | i pezzi in posizione di montaggio e `assieme.step` (frontale B) |
| `freecad/` | `lettore_zk_mt21.FCStd`: assieme con il foglio `Parametri` (frontale B) |
| `img/` | viste dell'assieme, esploso, interno, le varianti del frontale, `cambio_filamento.png` |
| `guide/` (nel repository: `docs/`) | `guida_montaggio.html` (18 passi) e `guida_cablaggio.html` (schemi, fili, prima accensione) |
| `raspberry/` | programma dei pulsanti rosso (spegnimento) e giallo (riavvio), istruzioni in `LEGGIMI.md` |

## Il frontale: 4 disegni a scelta
Quattro disegni luminosi (immagini in `img/`):

| File | Disegno | Schermo dietro | Strisce del disegno |
|---|---|---|---|
| `frontale_a` | scritta MUSIC PLAYER a tratto unico, alta 15, tratto 2,2 | `supporto_marchio` | 2 x 175 mm |
| `frontale_b` | 25 barre di spettro audio, larghe 3 a passo 6,6 | `supporto_marchio` | 2 x 175 mm |
| `frontale_c` | onda sonora, tratto 2,2 | `supporto_marchio` | 2 x 175 mm |
| `frontale_d` | spettro largo, 49 barre su quasi tutta la larghezza | **`supporto_marchio_d`** (schermo largo x 8-334) | **2 x 300 mm** |

Si stampa **un solo frontale**. Con il D si stampa `supporto_marchio_d` al posto di `supporto_marchio`.

## 0. Filamenti
| Pezzi | Filamento |
|---|---|
| frontale, retro, provino_scritte | **PETG verde trasparente/traslucido** + **PETG nero** |
| manopole | **PLA verde + PLA nero** |
| base, solaio, colonnine, piastra_v0_retro | PETG V-0 (autoestinguente) nero |
| corpo, coperchio, supporto_frontale, supporto_marchio (o _d), schermi retro, prova_accoppiamenti | PETG nero |

- **Mai PLA e PETG nello stesso pezzo.**
- Se dietro alle scritte si vedono i singoli LED come puntini: un foglio di carta da forno o di opalino sottile (0,3-0,5 mm) dentro lo schermo, davanti alla striscia.

## 1. Ordine di stampa
1. **provino_scritte** (barre del disegno B, scritta TREBLE e un'icona) e **prova_accoppiamenti**. Il provino conviene stamparlo due volte, con e senza stiratura (sezione 4).
2. **Misure** sui provini (sezione 8). Se qualcosa non va si corregge il foglio `Parametri` e si rigenera, PRIMA dei pezzi grandi.
3. frontale e retro, poi supporto_frontale, supporto_marchio, schermi retro, piastra_v0_retro, colonnine.
4. base, solaio, corpo, coperchio.
5. manopole (solo con stampante multicolore; altrimenti si usano quelle del ZK-MT21).

## 2. Pezzi
Tutti **senza supporti**. Strato 0,2, **primo strato 0,2** (serve per il cambio colore a quota fissa). Tempi e grammi dallo slicing di prova
(3 perimetri, 20 % riempimento, stiratura sui pannelli); dove manca c'e' il peso del pezzo pieno (massimo).

| Pezzo | Q.ta | Materiale | Orientamento (gia' nello STL) | Tempo | Grammi |
|---|---|---|---|---|---|
| provino_scritte (110 x 34 x 3) | 1-2 | PETG verde + nero | faccia in alto | 47 min | 4,0 nero + 6,8 verde |
| prova_accoppiamenti (3 corpi) | 1 | PETG nero | come nello STL | 45 min | 16,6 |
| frontale_a (341,5 x 112,75 x 3) | 1 | PETG verde + nero | faccia in alto | 6 h 47 min | 33,7 nero + 58,1 verde |
| frontale_b | 1 | PETG verde + nero | faccia in alto | 6 h 51 min | 33,2 nero + 59,3 verde |
| frontale_c | 1 | PETG verde + nero | faccia in alto | 6 h 47 min | 33,7 nero + 57,9 verde |
| frontale_d | 1 | PETG verde + nero | faccia in alto | 7 h 03 min | 32,3 nero + 61,5 verde |
| retro (341,5 x 112,75 x 3) | 1 | PETG verde + nero | faccia (esterno) in alto | 6 h 17 min | 33,6 nero + 53,1 verde |
| supporto_frontale (336,4 x 59,6 x 21,2) | 1 | PETG nero | piastra sul piatto, schermi in alto | 2 h 44 min | 75,9 |
| supporto_marchio (192 x 49,5 x 14,2) - A, B, C | 1 | PETG nero | fondo sul piatto | 56 min | 26,0 |
| supporto_marchio_d (326 x 49,5 x 14,2) - solo D | 1 | PETG nero | fondo sul piatto | - | max 45 |
| schermo_retro_1 ... 5 | 5 | PETG nero | fondo sul piatto | - | max 29 in tutto |
| piastra_v0_retro | 1 | PETG V-0 | piatta, 100 % riempimento | - | 4,4 |
| colonnina_ampli | 4 | PETG V-0 | piede sul piatto, 4 perimetri, 40 % | - | max 2,3 cad. |
| base (348 x 150) | 1 | PETG V-0 nero | fondo sul piatto | 10 h 14 min | 260 |
| solaio (341,5 x 141,5) | 1 | PETG V-0 nero | piatto | 5 h 00 min | 114 |
| corpo (348 x 150) | 1 | PETG nero | capovolto | 3 h 59 min | 82 |
| coperchio (348 x 150) | 1 | PETG nero | faccia esterna sul piatto | 4 h 57 min | 121 |
| manopole (5, un .3mf) | 5 | **PLA** nero + verde | testa sul piatto | 34 min | 9,5 nero + 1,3 verde |

Totale indicativo: circa 900 g di PETG (di cui circa 110 g verde) + 11 g di PLA; circa 45 h di stampa.

## 3. Parametri PETG (Kobra 3 Max 0,4)
- Ugello 235 C il primo strato, 225 C dopo; piatto 75 C, PEI pulito con alcol (su PEI liscio un velo di colla stick)
- Ventola 50-80 %; frontale e retro: perimetro esterno a 60 mm/s sugli strati neri
- **Compensazione zampa d'elefante 0,15** (scheda "Qualità"): con la faccia in alto riguarda il **retro del pannello** (flangia e scanalature), non le lettere
- Supporti spenti. Pezzi da 348: **tesa (brim) di 5 mm** su base, solaio, corpo e coperchio
- PETG asciutto (65 C, 4-6 h se ha preso umidita'): i fili sulle lettere sono il primo segno

## 4. Stiratura (frontale, retro, provino)
Scheda **"Qualità"**, gruppo **"Stiratura"** (gia' impostato nei .3mf):

| Voce | Valore |
|---|---|
| Tipo di stiratura | **Superfici superiori** |
| Motivo stiratura | rettilineo |
| Flusso stiratura | 15 % |
| Spaziatura linee di stiratura | 0,15 mm |
| Velocità stiratura | 25 mm/s |
| Distanza stiratura dai bordi | 0 |

**La stiratura puo' sbavare i bordi delle lettere.** Si decide sul provino: una copia cosi' e una con "Non stirare"; via di mezzo
"Superficie superiore più alta" (stira solo la faccia nera). Senza stiratura il frontale dura circa 4 h invece di 6 h 50.

## 5. Stampante a UN colore: pausa e cambio filamento, passo per passo
![cambio filamento](img/cambio_filamento.png)

Il pannello si stampa con la **faccia in alto**: strati **1-11 (0-2,2 mm) VERDI** pieni, strati **12-15 (2,2-3,0 mm) NERI** con scritte, icone,
linea, disegno e cornice vuoti fino al verde. La pausa va **prima dello strato 12**: nell'anteprima lo strato 12 compare come **2,40**
(lo slicer mostra la quota alta dello strato).

1. Importare `stl/frontale_b.stl` (o a, c, d), gia' orientato. "Altezza strato" 0,2 e "Altezza primo strato" 0,2. Stiratura come nella sezione 4.
2. "Taglia 1 piastra", poi in **"Anteprima"** portare il cursore verticale sullo strato **12** (quota **2,40**).
3. Clic destro sul "+" del cursore e **"Aggiungi pausa"** (sulla Kobra 3 Max la pausa e' **M601**). Se la stampante gestisce M600 va bene anche "Cambia filamento".
4. Controllare: strato 11 (2,20) tutto verde e pieno; strato 12 nero con le scritte vuote; la pausa a 2,40.
5. Caricare il **PETG VERDE** e stampare. Alla pausa **non spostare pezzo ne' piatto**: scaricare il verde, caricare il **NERO**,
   **spurgare 60-80 mm** finche' esce nero pulito.
6. Togliere il filo di spurgo dall'ugello, controllare che sul pezzo non ci siano gocce, riprendere dal display.

Stesso procedimento per `retro.stl` e `provino_scritte.stl` (strato 12, quota 2,40). Aprendo i `.3mf` il cambio e' gia' inserito come
"Cambio testina" allo strato 12: con un solo estrusore va sostituito con "Aggiungi pausa" sullo stesso strato.

## 6. Stampante multicolore (.3mf)
- Aprire il .3mf ("Apri Progetto").
  - **pannelli: filamento 1 = NERO, filamento 2 = VERDE** (il verde stampa per primo);
  - **manopole: filamento 1 = VERDE, filamento 2 = NERO** (il nero stampa per primo).
  Lo slicer conta sul filamento 2 tutto quello che si estrude prima del primo cambio: con l'ordine opposto il primo colore risulta "0,00 g".
- Prima di stampare, dopo "Taglia 1 piastra":
  1. la tabella dei filamenti deve avere **due righe con grammi diversi da zero** (frontale circa 33 + 58 g, retro 34 + 53, provino 4 + 7, manopole 1,5 + 9,5);
  2. "G-code personalizzato": **"Cambio testina - strato 12"** (pannelli e provino);
  3. strato 11 tutto verde, strato 12 nero con le scritte vuote;
  4. con il caricatore ACE: pannelli filamento 1 -> PETG NERO, filamento 2 -> PETG VERDE; manopole filamento 1 -> PLA VERDE, 2 -> PLA NERO.
     Devono comparire **tutti e due** gli slot.
- La torre di spurgo e' gia' spostata dietro al pezzo (x 195, y 320): nella posizione standard il pannello largo la tocca.
- L'avviso "temperatura del piatto piu' alta di quella consigliata" (75 C) si puo' ignorare per il PETG su PEI.

## 7. Schermi della luce e strisce LED
- **Rivestire l'interno degli schermi** con nastro di alluminio (o carta bianca): fondo e pareti, non i bordi che entrano nelle scanalature (1,2 mm).
- **L'alluminio conduce**: sotto la striscia e attorno alle saldature nastro isolante o Kapton; tagliarlo a 2-3 mm dalle piazzole.
- Dietro la cornice del display c'e' un incavo di 0,2 mm per una striscia di nastro bianco o di alluminio.
- Strisce previste: **10 x 2,5 mm, 12 V** (vanno anche quelle da 8 mm), tagli ogni 25 mm:

| Schermo | Pezzo | Posizione | Lunghezza |
|---|---|---|---|
| linea luminosa | supporto_frontale | di piatto sulla parete bassa | 325 mm |
| icone dei pulsanti | supporto_frontale | sul fondo | 125 mm |
| FREQ / TREBLE / VOLUME | supporto_frontale | di piatto sulla parete bassa | 100 mm |
| disegno A, B, C | supporto_marchio | 2 strisce sul fondo | 2 x 175 mm |
| disegno D | supporto_marchio_d | 2 strisce sul fondo | 2 x 300 mm |
| retro 1 (RIGHT, LEFT) | schermo_retro_1 | di piatto | 100 mm |
| retro 2, 3, 4 | schermi retro | sul fondo | 3 x 50 mm |
| retro 5 (230V, POWER) | schermo_retro_5 | di piatto | 50 mm |

Totale 1200 mm (A, B, C) o 1450 mm (D). La corrente vera va misurata (guida di cablaggio, prima accensione).

## 8. Misure sui provini (prima dei pezzi grandi)
| Provino | Cosa controllare | Modello | Se non va |
|---|---|---|---|
| provino_scritte (con e senza stiratura) | barre e lettere pulite, bordi non sbavati, luce solo dove deve | nero 0,8 sopra 2,2 di verde | stiratura si/no; temperatura |
| provino_scritte: scanalatura | il bordo di prova entra nella scanalatura 1,6 x 1,4 senza forzare | gioco 0,2 per lato | zampa d'elefante; `SCAN_G` |
| provino_scritte: gradino + labbro | la flangia (1,2 x 2,0) entra sotto il labbro di prova, faccia a filo | flangia 1,2 | `FL`, `LB` |
| prova: foro 13,5 | il cappuccio del pulsante scorre libero | 13,5 x 13,5 | foro pulsanti |
| prova: dima perno manopola | quale foro (5,8 / 6,0 / 6,2) calza sul perno | 6,0 | `MAN_FORO` |
| prova: torretta con inserto | inserto M3 a caldo entra dritto | foro 4,2 x 7 | foro inserti |
| prova: foro 2,1 | autofilettante 2,5 tiene senza spaccare | 2,1 | foro orecchie |
| prova: svasatura | testa M3 svasata a filo | 6,8 x 1,9 | svasatura |

Le misure dei componenti nel modello (perni dell'ampli, display, ventole, alimentatori, strisce, spina USB-C) sono ipotesi:
vanno controllate sui pezzi veri prima di stampare tutto.


Compatibile con Volumio, marchio del suo proprietario; progetto indipendente. Licenza CC BY-SA 4.0. Autore: Massimiliano Sandrin - https://www.emgi.it
Ultima modifica: 23/12/2026
