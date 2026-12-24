# Printing guide and model page text
Tabletop enclosure for a network music player **compatible with Volumio**: Raspberry Pi 4, ES9023 I2S DAC, ZK-MT21 2.1 amplifier, 1.3" OLED, two power supplies and three fans. It comes with a complete 3D printed cladding for a pair of two-way speakers and an 8" subwoofer: black panels, green corners and profiles on every edge, drivers in plain view and no wood in sight.

Checked in CAD and sliced. Images are renders. Some dimensions come from datasheets or similar parts: **measure your parts first, above all the pitch of the amplifier potentiometers.**

- 348 x 150 x 119 mm (124 mm with the feet), two floors: 230 V below, low voltage above
- no screws on the front, back-lit labels, light shields around the LEDs
- ironed two-colour front and back with **one filament change**
- **four fronts to choose from**: A MUSIC PLAYER lettering, B spectrum bars (shown), C sound wave, D wide spectrum (wider: it needs its own light shield `supporto_marchio_d` and two 300 mm LED strips)
- no supports

## Print settings
0.20 mm layers **including the first**, 3 perimeters, 20 % infill, no supports, STL files already oriented. **PETG for the whole case, no PLA: there is 230 V inside** (only the knobs are PLA). Base, middle floor and rear plate in **V-0 flame-retardant PETG**; feet in TPU 95A.
- **Case front and back:** one-piece two-colour panels, printed visible side up (translucent green, then black) and ironed, with a separate black support behind.
- **Single-colour printer:** manual filament swap, see below. Use the knobs supplied with the amplifier.
- **Multi-colour printer:** 3MF files, colours already assigned.
- Large bed needed: the front and back are 342 mm wide, the subwoofer panels are up to 330.4 x 330.4 mm.

The whole case takes about 900 g of PETG (176 g translucent green) and about 45 hours, with no supports (from trial slicing). Five small TPU feet (`piedino.stl` in the enclosure folder, 6 g and 16 minutes for all five, 3 perimeters, 20 % gyroid) are glued into shallow pockets under the base. **A large bed is needed**: base, middle shell and top are 348 mm long, plus the brim. The files are set up for a 420 mm bed. Speaker and subwoofer cladding: about 3.4 kg of PETG (2590 g black, 805 g green, 47 g for the two-colour labels), 156 g of TPU for the feet (3 perimeters, 20 % gyroid, to damp vibration) and about 131 h in total. The largest panel is 330.4 x 330.4 mm. The two-colour 3MF file of the labels opens in Anycubic Slicer Next with both colours assigned; the separate STL parts are included.

All STL and 3MF files are in the zip package. The STL file on its own is only a preview of all the parts. The PDF guides are in Italian, with many pictures.

## Two-colour parts on a single-colour printer

You do not need a multi-colour printer: **pause the print and swap the filament by hand**. Every part starts in green and changes to black once, always before layer 12.

| Part | Start with | Change | Ironing |
|---|---|---|---|
| Case front (4 versions) and back | translucent green | before layer 12: black to the end | yes |
| Supports behind the case front and back | black | – | no |
| LEFT / RIGHT / SUB labels | green | before layer 12: black to the end | no |
| Knobs | multi-colour 3MF only | use the ones supplied with the amplifier | – |

1. Import the **STL** and do not rotate it: it is already oriented.
2. Set 0.2 mm layers, **first layer included**.
3. For the case front and back set **100 % infill** and turn on **ironing**, topmost surface only. The speaker labels are printed face up too, without ironing. The black speaker panels are one colour, with the visible side on a clean textured plate.
4. Slice, open the preview and go to layer 12. Many slicers show the top of the layer, so 2.40 mm: the pause happens at 2.2 mm, when the layers below are finished.
5. In Anycubic Slicer Next, right-click the **+** on the slider and add a pause. Other slicers have a similar pause or filament change command.
6. Load the first colour of the table: green.
7. Print. At the pause swap the filament and **purge 60 to 80 mm** until the colour comes out clean.
8. Remove the purged strand (hot nozzle!) and resume **without moving the part or the bed**.

Ironing only the topmost surface keeps the nozzle off the green bottom of the letters. If the edges still smear, print again without ironing. Never mix PLA and PETG in one part. If your printer ignores the pause, check whether it needs M600 or M601.

## Before the big prints
1. Measure the potentiometer pitch of your ZK-MT21: the front is made for 17.5 mm. The amplifier has no posts or screws, it hangs on its five potentiometers, tightened from the front with their own M7 nuts.
2. Print `anelli_prova` (test rings) and try them on your drivers: the panel holes come from nominal flange sizes.
3. Measure display board, fans, power supplies and RCA plates.

## Extra materials
20 M3 heat-set inserts and black countersunk M3 screws (full list in the guide), 2.5 mm self-tapping screws, 12 V white LED strip, soft washers for the display, 40x40 metal grilles, a KCD11 rocker switch (10x15 mm, 3 A 250 V, panel hole 13.8 x 9.2 mm, soldered wires) and a 22 ohm 2.8 A NTC inrush limiter for the mains side, neutral black silicone, 4x50 and 3.5x20 countersunk wood screws, black MS polymer construction adhesive and black tape for the speakers.

## Safety
Mains voltage inside: earth connection, T2A fuse and closed compartment are mandatory. Always unplug before opening. If you are not familiar with mains wiring, ask an electrician.

## Wiring, wood cut plans and full guides
Article (in Italian): https://www.emgi.it/2026/12/23/lettore-di-rete-volumio-ampli-casse-subwoofer/
Files and drawings: https://github.com/snckwf/network-music-player-zk-mt21-raspberry-pi

Last modified: 24/12/2026

Volumio is a trademark of its owner; this is an independent project.
Designed by Massimiliano Sandrin - https://www.emgi.it
