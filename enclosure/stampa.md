# Lettore di rete ZK-MT21 - istruzioni di stampa
Contenitore per Raspberry Pi 4 + DAC ES9023 + amplificatore ZK-MT21, esterno **348 x 150 x 119 mm**.
Frontale e retro in **pezzo unico stampato con la faccia in ALTO**: verde (traslucido) sotto, nero sopra, con scritte e disegni vuoti nel nero
che si illuminano dal dietro con strisce LED 12 V.

Stampante delle prove: **Anycubic Kobra 3 Max, ugello 0,4, piatto 420 x 420**. Slicer: **Anycubic Slicer Next**.
**Serve un piatto grande**: base, corpo e coperchio sono lunghi 348 mm, solaio, frontale e retro 341,5 mm.

## Cartelle
| Cartella | Contenuto |
|---|---|
| `stl/` | un STL per pezzo, **gia' orientato per la stampa** e appoggiato a z = 0 (non ruotarlo) |
| `3mf/` | progetti per Anycubic Slicer Next con i due colori, riempimento e stiratura gia' impostati |
| `step/` | i pezzi in posizione di montaggio e `assieme.step` (frontale B) |
| `freecad/` | `lettore_zk_mt21.FCStd`: assieme con il foglio `Parametri` (frontale B) |
| `img/` | viste dell'assieme, esploso, interno, le varianti del frontale, `cambio_filamento.png` |
| `guide/` (nel repository: `docs/`) | `guida_montaggio.html` (19 passi) e `guida_cablaggio.html` (schemi, fili, prima accensione) |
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
| frontale, retro | **PETG verde trasparente/traslucido** + **PETG nero** |
| manopole | **PLA verde + PLA nero** |
| base, solaio, piastra_v0_retro | PETG V-0 (autoestinguente) nero |
| corpo, coperchio, supporto_frontale, supporto_marchio (o _d), schermi retro | PETG nero |

- **Mai PLA e PETG nello stesso pezzo.**
- Se dietro alle scritte si vedono i singoli LED come puntini: un foglio di carta da forno o di opalino sottile (0,3-0,5 mm) dentro lo schermo, davanti alla striscia.

## 1. Ordine di stampa
1. frontale e retro, poi supporto_frontale, supporto_marchio, schermi retro, piastra_v0_retro.
2. base, solaio, corpo, coperchio.
3. manopole (solo con stampante multicolore; altrimenti si usano quelle del ZK-MT21).
4. 5 piedini in TPU.

## 2. Pezzi
Tutti **senza supporti**. Strato 0,2, **primo strato 0,2** (serve per il cambio colore a quota fissa). Tempi e grammi dallo slicing di prova
(3 perimetri, 20 % riempimento, stiratura sui pannelli); dove manca c'e' il peso del pezzo pieno (massimo).

| Pezzo | Q.ta | Materiale | Orientamento (gia' nello STL) | Tempo | Grammi |
|---|---|---|---|---|---|
| frontale_a (341,5 x 112,75 x 3) | 1 | PETG verde + nero | faccia in alto, 100 % riempimento | 7 h 07 min | 33,2 nero + 89,7 verde |
| frontale_b | 1 | PETG verde + nero | faccia in alto, 100 % riempimento | 7 h 05 min | 32,7 nero + 89,7 verde |
| frontale_c | 1 | PETG verde + nero | faccia in alto, 100 % riempimento | 7 h 06 min | 33,3 nero + 89,7 verde |
| frontale_d | 1 | PETG verde + nero | faccia in alto, 100 % riempimento | 7 h 06 min | 31,9 nero + 89,0 verde |
| retro (341,5 x 112,75 x 3) | 1 | PETG verde + nero | faccia (esterno) in alto, 100 % riempimento | 6 h 58 min | 33,6 nero + 86,4 verde |
| supporto_frontale (336,4 x 59,6 x 21,2) | 1 | PETG nero | piastra sul piatto, schermi in alto | 2 h 44 min | 75,9 |
| supporto_marchio (192 x 49,5 x 14,2) - A, B, C | 1 | PETG nero | fondo sul piatto | 56 min | 26,0 |
| supporto_marchio_d (326 x 49,5 x 14,2) - solo D | 1 | PETG nero | fondo sul piatto | - | max 45 |
| schermo_retro_1 ... 5 | 5 | PETG nero | fondo sul piatto | - | max 29 in tutto |
| piastra_v0_retro | 1 | PETG V-0 | piatta, 100 % riempimento | - | 4,4 |
| base (348 x 150) | 1 | PETG V-0 nero | fondo sul piatto | 10 h 14 min | 260 |
| solaio (341,5 x 141,5) | 1 | PETG V-0 nero | piatto | 4 h 59 min | 114 |
| corpo (348 x 150) | 1 | PETG nero | capovolto | 3 h 59 min | 82 |
| coperchio (348 x 150) | 1 | PETG nero | faccia esterna sul piatto | 4 h 57 min | 121 |
| manopole (5, un .3mf) | 5 | **PLA** nero + verde | testa sul piatto | 35 min | 9,3 nero + 1,4 verde |
| piedino (d 20 a contatto col fondo, d 16 a terra, alto 6) | 5 | **TPU 95A** nero | lato largo sul piatto | 16 min (5 pezzi) | 5,7 (5 pezzi) |

**Piedini in TPU:** profilo TPU dello slicer, 3 perimetri, 20 % gyroid, senza supporti; TPU asciutto. Si stampa 5 volte `piedino.stl` (stesso piatto). Si incollano nei 5 incavi del fondo della base (4 agli angoli, 1 al centro; d 20,6, profondi 1 mm: sporgono 5 mm) con cianoacrilato in gel o colla poliuretanica flessibile (guida di montaggio, passo 18).

Totale indicativo: circa 900 g di PETG (di cui circa 176 g verde) + 11 g di PLA + 5,7 g di TPU; circa 45 h di stampa.

## 3. Parametri PETG (Kobra 3 Max 0,4)
- Ugello 235 C il primo strato, 225 C dopo; piatto 75 C, PEI pulito con alcol (su PEI liscio un velo di colla stick)
- Ventola 50-80 %; frontale e retro: perimetro esterno a 60 mm/s sugli strati neri
- **Compensazione zampa d'elefante 0,15** (scheda "Qualità"): con la faccia in alto riguarda il **retro del pannello** (flangia e scanalature), non le lettere
- Supporti spenti. Pezzi da 348: **tesa (brim) di 5 mm** su base, solaio, corpo e coperchio
- PETG asciutto (65 C, 4-6 h se ha preso umidita'): i fili sulle lettere sono il primo segno

## 4. Stiratura e riempimento dei pannelli (frontale, retro) - nomi dei menu di Anycubic Slicer Next
Gia' impostati nei .3mf. Con gli STL vanno messi a mano: scheda **"Qualità"**, gruppo **"Stiratura"**, e **riempimento 100 %**
(col verde trasparente la trama del riempimento si vedrebbe nelle scritte illuminate).

| Voce | Valore |
|---|---|
| Tipo di stiratura | **Superficie superiore più alta** |
| Motivo stiratura | rettilineo |
| Flusso stiratura | 15 % |
| Spaziatura linee di stiratura | 0,15 mm |
| Velocità stiratura | 25 mm/s |
| Distanza stiratura dai bordi | 0 |
| Densità riempimento | **100 %** |

Cosi' l'ugello liscia solo la faccia nera e non passa sul fondo verde delle lettere: i bordi restano puliti.
Se una stampa uscisse con sbavature nelle lettere, ristampare con "Tipo di stiratura" = "Non stirare".

## 5. Stampante a UN colore: pausa e cambio filamento, passo per passo
![cambio filamento](img/cambio_filamento.png)

Il pannello si stampa con la **faccia in alto**: strati **1-11 (0-2,2 mm) VERDI** pieni, strati **12-15 (2,2-3,0 mm) NERI** con scritte, icone,
linea, disegno e cornice vuoti fino al verde. La pausa va **prima dello strato 12**: nell'anteprima lo strato 12 compare come **2,40**
(lo slicer mostra la quota alta dello strato).

1. Importare `stl/frontale_b.stl` (o a, c, d), gia' orientato. "Altezza strato" 0,2 e "Altezza primo strato" 0,2, riempimento **100 %**, stiratura come nella sezione 4.
2. "Taglia 1 piastra", poi in **"Anteprima"** portare il cursore verticale sullo strato **12** (quota **2,40**).
3. Clic destro sul "+" del cursore e **"Aggiungi pausa"** (sulla Kobra 3 Max la pausa e' **M601**). Se la stampante gestisce M600 va bene anche "Cambia filamento".
4. Controllare: strato 11 (2,20) tutto verde e pieno; strato 12 nero con le scritte vuote; la pausa a 2,40.
5. Caricare il **PETG VERDE** e stampare. Alla pausa **non spostare pezzo ne' piatto**: scaricare il verde, caricare il **NERO**,
   **spurgare 60-80 mm** finche' esce nero pulito.
6. Togliere il filo di spurgo dall'ugello, controllare che sul pezzo non ci siano gocce, riprendere dal display.

Stesso procedimento per `retro.stl` (strato 12, quota 2,40). Con un solo estrusore si parte sempre dagli STL, non dai .3mf.

## 6. Stampante multicolore (.3mf)
- Aprire il **.3mf** ("Apri Progetto"), non l'STL: l'STL non contiene i colori e si vede sempre di un colore solo.
- Ogni pannello e' **un oggetto con due parti**: VERDE (0-2,2 mm) e NERO (2,2-3,0 mm). I due colori si vedono gia' in "Prepara".
  - **pannelli: filamento 1 = NERO, filamento 2 = VERDE** (il verde stampa per primo);
  - **manopole: filamento 1 = VERDE, filamento 2 = NERO** (il nero stampa per primo).
- Prima di stampare, dopo "Taglia 1 piastra":
  1. la tabella dei filamenti deve avere **due righe con grammi diversi da zero**: frontale 32,7 nero + 89,7 verde (variante B), retro 33,6 nero + 86,4 verde, manopole 9,3 nero + 1,4 verde;
  2. in "Anteprima" strato 11 (2,20) tutto verde, strato 12 (2,40) nero con le scritte vuote;
  3. con il caricatore ACE, alla finestra di invio: pannelli filamento 1 -> PETG NERO, 2 -> PETG VERDE; manopole filamento 1 -> PLA VERDE, 2 -> PLA NERO.
     Devono comparire **tutti e due** gli slot: se ne compare uno solo, annullare.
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

## 8. Misure usate per i componenti
Prese da schede tecniche, disegni dei produttori e foto quotate, con margine dove serve. Il contenitore non e' ancora stato montato: confrontare le misure con i propri componenti prima di stampare.

| Componente | Misura usata | Margine nel modello |
|---|---|---|
| ZK-MT21 | 5 potenziometri a passo 17,5, bussola M7 x 0,75, alberino zigrinato d 6 lungo 15 | foro centrale d 7,4, gli altri ad asola (fino a 0,9 per lato) |
| Dadi dei potenziometri | chiave 10, spessi 2 | incavo d 12,2 nel frontale, d 12,8 x 2,4 nella manopola |
| Foro manopola | 6,2 con 3 costole a 5,8 | le costole si adattano all'alberino |
| Display 1,3" SH1106 | scheda 35,4 x 33,5, fori a 30,4 x 28,5, vetro 34,5 x 23 | 1 mm di aria attorno al vetro; posto anche per schede 40,5 x 37,5 |
| Alimentatore 12 V 10 A | 200 x 98-100, alto 38-45 | spazio sopra riempito con spugna di neoprene |
| Alimentatore 5 V | fino a 95 x 52 x 30 | fermato da 2 fascette |
| Ventole | 40 x 40 x 10, fori a 32 | - |
| Inserti M3 | esterno 4,6, lunghi fino a 5,7 | foro 4,2 profondo 7 |
| Piastre RCA | foro 16 x 25 | asole per viti da interasse 30 a 44 |
| Strisce LED | 10 x 2,5 | entrano anche da 8 |
