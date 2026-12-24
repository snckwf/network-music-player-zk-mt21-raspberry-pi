# Volumio on Raspberry Pi: network music player with 2.1 amplifier, two-way speakers and subwoofer

> 📖 **Full article with step-by-step explanations (in Italian):**  
> **[Volumio su Raspberry Pi: lettore di rete con ampli 2.1, casse e subwoofer - www.emgi.it](https://www.emgi.it/2026/12/23/lettore-di-rete-volumio-ampli-casse-subwoofer/)**
>
> More electronics, Arduino, ESP32, Home Assistant and 3D printing projects at **[www.emgi.it](https://www.emgi.it)**

![Network music player with speakers and subwoofer](images/cover.png)

> Enclosure, speakers and subwoofer are designed and checked on the computer. Images are renders and drawings. Some dimensions come from datasheets or from similar parts: see [Measure before you print or cut](#measure-before-you-print-or-cut).

A complete home audio system from one mains cable, based on **Volumio running on a Raspberry Pi 4**: a 3D printed tabletop unit with the Raspberry Pi, an **ES9023 I2S DAC** and a **ZK-MT21 2.1 amplifier**, plus a pair of **two-way speakers** and an 8" **bass-reflex subwoofer**, built in wood and fully covered with 3D printed panels.

## What it does

- plays music from the network, web radio and USB with Volumio, controlled from a phone or browser
- drives two speakers and a subwoofer, with VOLUME, BASS, TREBLE, SUB and FREQ knobs
- shows the current track on a **1.3" OLED display**
- **7 buttons**: previous, play/pause, next, volume −, volume +, shutdown, reboot
- **back-lit labels** on front and back, printed in two colours with a single filament change
- **LINE OUT** from the DAC, for example for the [stereo LED VU meter](https://github.com/snckwf/stereo-led-vu-meter-esp32-ws2812b)
- mains wiring in a **closed compartment**, separated from the low-voltage electronics

## What Volumio does

**Volumio** is a music operating system: written to the microSD card, it turns the Raspberry Pi into a network player with no monitor or keyboard, controlled from its app or from `volumio.local` in a browser. The free version, which is enough here, plays USB and NAS files (FLAC, ALAC, AAC, MP3, DSD), web radio, AirPlay and UPnP, with plugins for Spotify, buttons and displays. TIDAL, Qobuz, multiroom and Bluetooth input need the paid Premium plan ([Volumio website](https://volumio.com/en/get-started/), December 2026).

Signal path: Volumio → I2S → DAC → ZK-MT21 → speakers and subwoofer.

## Hardware

| Part | Qty | Notes |
|---|---|---|
| Raspberry Pi 4 (4 GB) + microSD | 1 | heatsink on the CPU |
| Dual ES9023 I2S DAC board | 1 | on the 40-pin header |
| ZK-MT21 2.1 amplifier | 1 | front plate and top cover removed |
| 12 V 10 A power supply (200×100 mm) | 1 | amplifier, LEDs, fans |
| 5 V 5 A power supply | 1 | Raspberry Pi only, through USB-C |
| SH1106 1.3" I2C OLED | 1 | powered from 3.3 V |
| 12×12 tactile button with square cap | 7 | 1 green, 2 white, 2 blue, 1 red, 1 yellow |
| 40×40×10 fan with metal grille | 3 | Pi, amplifier, power supply |
| NE555 12 V relay delay module, 0–10 s | 1 | AUX input delay |
| LM2596 module | 2 | LEDs, slower fans |
| 12 V white LED strip | ~1.2 m | 1.45 m with front D, piece lengths in the guide |
| Dual RCA panel socket | 4 | RIGHT, LEFT, SUB, LINE OUT |
| 230 V panel socket, T2A fuse | 1 | |
| KCD11 rocker switch, 10×15 mm, 3 A 250 V, red | 1 | single pole, 13.8×9.2 mm panel hole, soldered wires (no crimp terminals) |
| NTC inrush limiter, 22 Ω 2.8 A | 1 | in series with the live wire, after the switch |
| 165 mm 4 Ω woofer / 98 mm tweeter / 2-way crossover | 2 each | speakers |
| Dayton Audio SD215A-88 | 1 | 8" dual voice coil subwoofer |
| Solid wood panel 1000×400×18 mm | 5 | 3 for the speakers, 2 for the subwoofer |

The complete screw and insert list is in the assembly guides.

![Exploded view](images/esploso.png)

## Measure before you print or cut

| What | Value used | How to check |
|---|---|---|
| ZK-MT21 potentiometers | Ø 6 mm shafts, 17.5 mm pitch, M7 nuts | **calipers, before printing the front**: boards may differ |
| RCA plates | slots for 30 to 44 mm hole spacing | your plate |
| Display board | 35.4×33.5 mm, room for 40.5×37.5 | the glass must not touch the plastic |
| 12 V power supply | 45 mm maximum height | calipers |
| Woofer and tweeter cut-outs | 145 and 73 mm | 1:1 templates, printed on A4 at 100 % |
| Driver holes in the printed panels | 99, 166 and 217.5 mm | print `anelli_prova` (test rings) first |

## Wiring

| Signal | Raspberry Pi | Notes |
|---|---|---|
| Display VCC / GND | pin 1 (3.3 V) / pin 6 | not 5 V |
| Display SDA / SCL | GPIO2 / GPIO3 | I2C |
| DAC I2S | GPIO18, 19, 21 | reserved |
| Previous / play / next | GPIO23 / GPIO24 / GPIO5 | to GND |
| Volume − / volume + | GPIO6 / GPIO16 | to GND |
| Shutdown / reboot | GPIO12 / GPIO13 | hold for 2 s |

- DAC 3.5 mm jack → amplifier AUX; DAC RCA → LINE OUT.
- Amplifier R, L, SUB → the other three RCA plates (centre = +, outer = −). ⚠️ These carry **speaker power, not line level**.
- One 4 Ω speaker per output. **Never join the output negatives together or to ground.**
- ⚠️ **Never use 24 V** on this board: the main capacitor is rated 25 V. At 12 V the theoretical output is about 18 W per channel into 4 Ω.

⚡ **230 V**: fuse and switch on the live wire, earth to the metal case of the 12 V supply and to the side fan grille. The switch is a **KCD11 rocker**, 10×15 mm, rated 3 A 250 V, with soldered wires. The two power supplies can draw a 30–60 A inrush at power-on, far beyond that contact, so a **22 Ω 2.8 A NTC** goes in series with the live wire after the switch: by calculation it cuts the inrush to about 15 A, it does not remove it. The NTC gets hot: keep it in free air, away from plastic and wires. For more margin use a double-pole switch with a declared inrush rating and adapt the panel hole. The KCD11 opens **one wire only**, so with a reversible plug live may still be present when it is off: **always unplug before opening**. If you are not familiar with mains voltage, ask an electrician.

### ZK-MT21 modification: automatic AUX at power-on

The amplifier selects AUX only **at the moment the jack is inserted**. With the cable always plugged in, it stays on Bluetooth after every power-on. The jack detection line sits at about 3 V without the jack and 0 V with it, so a 12 V **NE555 relay delay module** can simulate the insertion a few seconds after power-on.

1. **Measure first:** about 3 V without the jack, 0 V with it. If not, stop: your board is a different revision.
2. Unplug. With the continuity tester find which 1 kΩ resistor near the jack connects to **pin 15** of the Bluetooth chip (**R59 or R6**, from the photo I started from).
3. Remove only that resistor. The pad on the jack side stays free.
4. Pad on the pin 15 side → 1 kΩ resistor → relay **COM**. Relay **NO** → amplifier ground. NC stays free.
5. Power the module from the **same 12 V** as the amplifier and set about **5 seconds**.
6. Power cycle 10 times with the jack plugged in: it must select AUX every time.

I have used this kind of module before; on this unit it is still to be fitted. Board measurements: [satellite60.blogspot.com](https://satellite60.blogspot.com/2026/11/261117-21ch-zkmt21-aux.html).

![AUX delay wiring](images/aux_delay.png)

### Speaker cables

Use two-conductor **copper (OFC) speaker cable**, not CCA and **not a ready-made RCA audio cable**: about 2 A flow here.

| Cable | Maximum length, 4 Ω speaker | Use |
|---|---|---|
| 2×1 mm² | about 5 m | speakers next to the player |
| **2×1.5 mm²** | about 8 m | right for most rooms, subwoofer included |
| 2×2.5 mm² | about 14 m | large rooms, check that it fits the RCA plug |

Calculated to keep the round-trip cable resistance below 0.2 Ω. Solder a male RCA plug on the player side (red to the centre, black to the outer ring); bare wire or ferrules on the speaker side. Same polarity on both speakers. Connect and disconnect **only with the amplifier off**.

## Enclosure

348×150×119 mm plus knobs (124 mm high with the feet), two floors: mains and power supplies below, low voltage above. Base and middle floor in **V-0 flame-retardant PETG**, the rest in PETG. No PLA except for the knobs, no supports, 0.20 mm layers **including the first one**.

Front and back are **one-piece** flat 3 mm panels, printed visible side up: 2.2 mm of translucent green, then 0.8 mm of black with empty lettering, and the top layer is **ironed** smooth. Display, buttons and light shields sit on a **separate black support** behind the panel.

- **Single-colour printer**: use the STL files and swap the filament by hand ([step by step](#two-colour-parts-on-a-single-colour-printer)). Use the knobs supplied with the amplifier.
- **Multi-colour printer**: use the `.3mf` files, colours already assigned. Knobs in green and black PLA.

**Four fronts to choose from**, everything else is identical: **A** MUSIC PLAYER lettering, **B** spectrum bars (shown in the images), **C** sound wave, **D** wide spectrum (wider: it needs its own light shield `supporto_marchio_d` and two 300 mm LED strips).

![The four fronts](images/four_fronts.png)

![Filament change](images/cambio_filamento.png)

The amplifier is held only by its five potentiometers: their own M7 nuts are tightened from the front, with no posts and no screws, and the printed knobs (Ø 15.5×14 mm) hide them. **Measure the potentiometer pitch of your board before printing the front.** The whole case takes about 900 g of PETG (176 g translucent green) and about 45 hours, with no supports (from trial slicing). Five small TPU 95A feet (6 g and 16 minutes for all five) are glued into 1 mm deep pockets under the base, four at the corners and one in the centre. **A large bed is needed**: base, middle shell and top are 348 mm long, plus the brim. The files are set up for a 420 mm bed.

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

## Speakers and subwoofer

| | Two-way speakers (×2) | Subwoofer |
|---|---|---|
| Type | sealed | bass reflex |
| Outside | 196×494×232 mm | 340×340×361 mm |
| Net volume | about 13 L | about 27 L |
| Port | – | DN75 pipe, 254 mm, tuned to about 38 Hz |

The tuning and the −3 dB point (about 39 Hz) are **calculated, not measured**. Wire the two 8 Ω voice coils of the subwoofer **in parallel** (4 Ω). **Why there is no midrange driver:** with the subwoofer the system is already three-way, and the woofer and tweeter cover the midrange. A similar 165 mm woofer reaches 6 kHz and similar tweeters start at 3 to 3.5 kHz, so the ranges overlap. A midrange would need a 3-way crossover, a separate sealed chamber and a new front panel. What matters is the crossover frequency: about 3.5 to 5 kHz with drivers like these. The figures come from similar models, so check yours.

**Wood assembly:** neutral black silicone in every joint, then 4×50 countersunk screws: 22 for each speaker, 26 for the subwoofer. The feet use one 3.5×20 countersunk screw each, with the head 10 mm above the floor. No dowels and no wood glue. Wipe off any silicone outside the joints: the panel adhesive does not stick to it. Wait 48 hours before fitting the drivers and the printed panels. The back is screwed on a gasket (10 screws 4×40) and stays removable.

### 3D printed cladding

![Speakers and subwoofer with the printed cladding](images/rifiniture.png)

![Subwoofer from below, with the TPU feet](images/subwoofer_sotto.png)

Every face is covered with 3D printed parts, so no wood is visible: 1.6 mm **black panels**, **green corners and profiles on every edge**, two-colour labels, black port flange, TPU feet. Glue the parts to the wood with **black** MS polymer adhesive: it hides the wood in the 0.3 mm gaps between them. Put a strip of 15 mm black insulating tape on the body, 20 mm from its back edge. The **drivers stay in plain view**: their flange sits in the panel hole and they come out without touching the panel. On the back, glue panel, corners and profiles **only to the back board**, so it still comes off in one piece.

| Group | Filament | Time |
|---|---|---|
| Black: all the panels (`copertura_*`) and the port flange | 2590 g PETG | 84 h |
| Green: 24 corners and 52 profiles | 805 g PETG | 31 h |
| Two colours: 3 labels | 47 g PETG | 2 h |
| 12 feet, 60 × 15 mm (3 perimeters, 20 % gyroid, to damp vibration) | 156 g TPU | 13 h |

About 131 hours in total, no supports (from trial slicing). The largest panel is 330.4×330.4 mm: **a large bed is needed**. The number of copies of each part is in the cladding guide (`docs/guida_rifiniture.html`). The two-colour 3MF file of the labels opens in Anycubic Slicer Next with both colours assigned; the separate STL parts are included as a fallback.

## Software

Volumio with an I2S DAC output (HiFiBerry DAC / R-Pi DAC), **Software** mixer, **MPD OLED** plugin for the display, **GPIO Buttons** plugin for the music buttons. Do not use the plugin's example pins: GPIO18 is used by the DAC, GPIO3 by the display.

### Shutdown and reboot buttons

The plugin does not handle long presses or reboot, so `raspberry/` contains a small Python service (standard library only). Hold the **red** button (GPIO12) for 2 seconds to shut down, the **yellow** one (GPIO13) for 2 seconds to reboot. Short presses, both buttons together, or a button held at power-on do nothing.

> Checked in simulation on a PC (32 tests passed). Do the dry run of step 3 before installing it.

1. Enable SSH on `volumio.local/dev`.
2. Copy the `raspberry` folder to `/home/volumio/pulsanti` with `scp`.
3. Dry run, nothing is shut down: `sudo python3 pulsanti_volumio.py --prova`
4. Install: `sudo bash installa.sh`, then reboot once.

Do **not** assign GPIO12 and GPIO13 in the GPIO Buttons plugin. Full instructions are in `raspberry/LEGGIMI.md` (Italian).

## Files

| Folder | Content |
|---|---|
| `enclosure/` | STL, two-colour 3MF, STEP, FreeCAD model, print instructions (`stampa.md`, Italian) |
| `speakers/`, `subwoofer/` | cut plans, dimensioned drawings, 1:1 templates, CAD models |
| `trims/` | printed cladding: panels, profiles, corners, labels, port flange, feet (STL, STEP, FreeCAD, two-colour 3MF of the labels) |
| `raspberry/` | Python service for the shutdown and reboot buttons |
| `docs/` | assembly and wiring guides (in Italian: download and open in the browser) |
| `images/` | renders and wiring diagrams |
| `downloads/` | everything in two zip files |

File names are in Italian (`frontale` = front, `retro` = back, `solaio` = middle floor, `coperchio` = top, `supporto` = support, `schermo` = light shield, `corpo` = middle shell, `copertura` = cover panel, `angolare` = corner, `profilo` = edge profile, `fianco` = side, `fronte` = front, `sopra` = top, `sotto` = bottom, `alto` / `basso` = upper / lower).

Volumio is a trademark of its owner. This is an independent project, not affiliated with or endorsed by Volumio.

Last modified: 24/12/2026

## License

- Code: [MIT](LICENSE)
- 3D models, drawings, diagrams, guides and images: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

---

**Author:** Massimiliano Sandrin - **[eMGi.it](https://www.emgi.it)** · Questions and comments below the article on the website.
