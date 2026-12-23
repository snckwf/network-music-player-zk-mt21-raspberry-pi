# Printing guide and model page text
Tabletop enclosure for a network music player **compatible with Volumio**: Raspberry Pi 4, ES9023 I2S DAC, ZK-MT21 2.1 amplifier, 1.3" OLED, two power supplies and three fans. It comes with printed trims for a pair of wooden two-way speakers and an 8" subwoofer.

Checked in CAD and sliced, but **not printed or tested yet**. Images are renders. Some dimensions come from datasheets or similar parts: **measure your parts first, above all the pitch of the amplifier potentiometers.** I will add photos after the first print.

- 348 x 150 x 119 mm, two floors: 230 V below, low voltage above
- no screws on the front, back-lit labels, light shields around the LEDs
- ironed two-colour front and back with **one filament change**
- **four fronts to choose from**: A MUSIC PLAYER lettering, B spectrum bars (shown), C sound wave, D wide spectrum (wider: it needs its own light shield `supporto_marchio_d` and two 300 mm LED strips)
- no supports

## Print settings
0.20 mm layers **including the first**, 3 perimeters, 20 % infill, no supports, STL files already oriented. **PETG for the whole case, no PLA: there is 230 V inside** (only the knobs are PLA). Base, middle floor and rear plate in **V-0 flame-retardant PETG**; feet in TPU 95A.
- **Case front and back:** one-piece two-colour panels, printed visible side up (translucent green, then black) and ironed, with a separate black support behind.
- **Single-colour printer:** manual filament swap, see below. Use the knobs supplied with the amplifier.
- **Multi-colour printer:** 3MF files, colours already assigned.
- Large bed needed: the front and back are 342 mm wide, the subwoofer ring is 246 mm.

The whole case takes about 900 g of PETG (176 g translucent green) and about 45 hours, with no supports (from trial slicing). **A large bed is needed**: base, middle shell and top are 348 mm long, plus the brim. The files are set up for a 420 mm bed. Speaker trims: about 635 g of PETG, 45 g of TPU, 30 h. The two-colour 3MF files of the trims open in Anycubic Slicer Next with both colours assigned; they have not been printed yet. The separate STL parts are included.

All STL and 3MF files are in the zip package. The STL file on its own is only a preview of all the parts. The PDF guides are in Italian, with many pictures.

## Two-colour parts on a single-colour printer

You do not need a multi-colour printer: **pause the print and swap the filament by hand**. Every part starts in green and changes to black once, but the layer is not the same.

| Part | Start with | Change | Ironing |
|---|---|---|---|
| Case front (4 versions) and back | translucent green | before layer 12: black to the end | yes |
| Supports behind the case front and back | black | – | no |
| Speaker bezels and subwoofer ring | green | before layer 22: black to the end | no |
| LEFT / RIGHT / SUB labels | green | before layer 12: black to the end | no |
| Knobs | multi-colour 3MF only | use the ones supplied with the amplifier | – |

1. Import the **STL** and do not rotate it: it is already oriented.
2. Set 0.2 mm layers, **first layer included**.
3. For the case front and back set **100 % infill** and turn on **ironing**, topmost surface only. The speaker parts are printed face up too, without ironing.
4. Slice, open the preview and go to the layer of the change: 12 for the case panels and the labels, 22 for the speaker bezels and the subwoofer ring. Many slicers show the top of the layer, so 2.40 and 4.40 mm: the pause happens at 2.2 and 4.2 mm, when the layers below are finished.
5. In Anycubic Slicer Next, right-click the **+** on the slider and add a pause. Other slicers have a similar pause or filament change command.
6. Do not put labels and bezels on the same plate: their change is at a different layer.
7. Print. At the pause swap the filament and **purge 60 to 80 mm** until the colour comes out clean.
8. Remove the purged strand (hot nozzle!) and resume **without moving the part or the bed**.

Ironing only the topmost surface keeps the nozzle off the green bottom of the letters. If the edges still smear, print again without ironing. Never mix PLA and PETG in one part. If your printer ignores the pause, check whether it needs M600 or M601.

## Before the big prints
1. Measure the potentiometer pitch of your ZK-MT21: the front is made for 17.5 mm. The amplifier has no posts or screws, it hangs on its five potentiometers, tightened from the front with their own M7 nuts.
2. Print `anelli_prova` (speaker rings) and try them on your drivers.
3. Measure display board, fans, power supplies and RCA plates.

## Extra materials
20 20 M3 heat-set inserts and black countersunk M3 screws (full list in the guide), 2.5 mm self-tapping screws, 12 V white LED strip, soft washers for the display, 40x40 metal grilles, construction adhesive and thin double-sided tape for the speaker trims.

## Safety
Mains voltage inside: earth connection, T2A fuse and closed compartment are mandatory. Always unplug before opening. If you are not familiar with mains wiring, ask an electrician.

## Wiring, wood cut plans and full guides
Article (in Italian): https://www.emgi.it/2026/12/23/lettore-di-rete-volumio-ampli-casse-subwoofer/
Files and drawings: https://github.com/snckwf/network-music-player-zk-mt21-raspberry-pi

Last modified: 23/12/2026

Volumio is a trademark of its owner; this is an independent project.
Designed by Massimiliano Sandrin - https://www.emgi.it
