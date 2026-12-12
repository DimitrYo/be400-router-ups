# V4 · Design a 12 V distribution board from scratch

[← All versions](../README.en.md) · [Українська](README.md) · **English**

**V4** is a learning project for the Archer BE400, a fibre terminal (ONT) and one PoE device. **Rev A** is the first revision of its board. Start with the board alone for **about ₴1,415** in parts and shipping. Assembly and bench testing are extra.

![Rev A seen from the component side with J1 at the top and J2–J4 at the bottom](board.svg)

*KiCad illustration. For a 1:1 fit check, use `output/front.svg` from the full ZIP and check the 88 mm spacing between mounting hole centres.*

[KiCad project and engineering files ZIP](BE400-RevA.zip) · [Fabrication files for a quote ZIP](BE400-A-fab.zip) · [Assembly BOM](assembly.csv) · [Purchases and delivery](parts-UA.csv) · [Test log](test-log.csv)

> [!IMPORTANT]
> Untested prototype. The archived KiCad ERC and DRC reports show no errors. Temperature, current capacity, switchover and runtime have yet to be measured. Feed J1 with **regulated 12 V DC only**. Keep battery voltage, mains and PoE voltage off this board.

## What you design

The custom work covers the schematic, footprints, two-layer layout and three voltage indicators. A BestEn module charges the battery and switches sources, a converter regulates 12 V, and a separate switch supplies PoE over Ethernet. For one home installation choose [V2](../v2/README.en.md). V4 is useful for learning or building several units with identical wiring. The board itself adds no runtime.

| Connector | Function | Check |
|---|---|---|
| J1 · IN | Regulated 12 V input | No onboard reverse-polarity protection or independent overvoltage cutoff |
| J2 · BE400 | Router power | [TP-Link](https://www.tp-link.com/de/home-networking/wifi-router/archer-be400/) lists 12 V, 2.5 A. Match plug and polarity to the original adapter |
| J3 · ONT | Future 12 V terminal | Leave empty until the model is known. A 5 V or 9 V terminal needs a different supply |
| J4 · SWITCH | 12 V supply for the external switch | The switch supplies PoE via Ethernet. The example uses one 8 W endpoint |

**6 A total** is a design limit for the whole board. The individual ratings do not add up to a usable total. LEDs sense voltage before the external output fuses. Check voltage at the device plug separately.

## What you need in Ukraine

| Stage | Equipment or service |
|---|---|
| Design | Computer, [KiCad 9](https://www.kicad.org/download/), callipers, sample parts and a 1:1 paper template. No 3D printer or home etching required |
| Fabrication | Gerber and Excellon files from the [small ZIP](BE400-A-fab.zip). Request pricing for one board and the minimum batch |
| Home assembly | Through-hole soldering skills, soldering station, solder, flux, [local fume extraction](https://www.hse.gov.uk/asthma/solderers.htm), eye protection, side cutters and a multimeter. Use a stripper, crimper and matching terminals for wiring |
| Contract assembly | [This Ukrainian THT shop](https://payka.smd.com.ua/) advertises single prototypes. Supply the [13-part assembly BOM](assembly.csv) and assembly drawing. Ask about hand soldering, testing and whether placement coordinates are required |
| Bench testing | Current-limited lab supply, electronic load, DC watt-hour meter, temperature probe and oscilloscope for brief voltage dips. Consider paying a lab to test a single prototype |
| Full build | Protected battery with BMS, UPS, regulator, external DC fuses, wiring and closed enclosures. Have a qualified electrician install the mains section and verify protection |

### Where to order

- [Craft Electronics](https://craft-electronics.com.ua/ua/p869869376-izgotovlenie-pechatnyh-plat.html) lists a 16–21 day option with plated holes, solder mask and silkscreen. Its express process omits mask and silkscreen.
- [PCB24](https://pcb24.com.ua/) accepts Gerber and Excellon. Its published thickness options go up to 1.5 mm. Rev A specifies **1.6 mm**. Confirm thickness, copper and filenames before paying. KiCad’s default export names differ from the shop’s convention. Recheck any design changes.

**Quote request** · [Ukrainian version for local suppliers](README.md#quote)

> Please quote one Rev A prototype and your minimum batch. Size 96 × 56 mm, 1.6 mm FR-4, two layers, 35 µm finished copper per side. Solder mask on both sides, front silkscreen, 26 plated holes and four 3.4 mm non-plated mounting holes. Please review manufacturability and confirm finished hole diameters, layer naming, lead time, price including VAT and Nova Poshta delivery. Quote assembly of 13 through-hole components and bench testing separately if available.

## Budget

Estimates for 12 December 2026. Choose one row. The full build includes the board.

| Scope | Parts | Delivery | Total |
|---|---:|---:|---:|
| Practice board | ₴1,230.02 | ₴185 | **₴1,415.02** |
| Full V4 with 30 Ah battery and PoE switch | ₴14,188.68 | ₴565 | **₴14,753.68** |

**Board.** Allow ₴650 for fabrication pending a quote and ₴580.02 for parts including minimum orders. Filter the [shopping list](parts-UA.csv) to `PCB`. Fit one F2 even though [Radiomag](https://www.rcscomponents.kiev.ua/product/zapobizhnyk-shcho-samovidnovliuietsia-30r135uu_160384.html) sells five minimum. [F1](https://prom.ua/ua/p3197975877-ruef400-predohranitel-polimernyj.html) and [F3](https://prom.ua/ua/p3197980567-ruef600-predohranitel-polimernyj.html) share a ₴500 seller minimum. Three resistors are budgeted locally. [Voron](https://voron.ua/uk/catalog/001666--rezistor_33k_025w_cfr_5) lists a 100-piece tier.

**System.** The four modules cost about ₴10,947.66 together. They are [BestEn 12 A Smart](https://deps.ua/ua/katalog/power-systems-lightning-protection/48996.html), [Ritar 12.8 V 30 Ah](https://deps.ua/ua/katalog/accumulators-batteries/48404.html), a [DC/DC converter](https://prom.ua/ua/p2135651137-universalnyj-modul-preobrazovatelstabilizatorkonverter.html) and [SEVEN PS204D-12V](https://seven-systems.ua/merezheve-obladnannia-ta-poe-ua/oblachno-upravlyaemyy-6-portovyy-poe-kommutator-seven-ps204d-12v-cloud-poe-4-up-2). Wiring, protection and enclosures add ₴2,011. The original ZIP retains historical prices. Use the V4 shopping list for purchases. Tools, labour, router, ONT and camera are extra.

**Delivery.** [Nova Poshta branch rates](https://novaposhta.ua/send/from-branch/) with a margin for declared value. Allow ₴95 for the PCB and ₴90 for F1 and F3 together. Add ₴180 for one combined DEPS parcel up to 10 kg and ₴100 each for the converter and switch. Collect other parts locally. Confirm chargeable weight, combined battery shipping and fees.

## From schematic to prototype

1. **Schematic.** Extract the [full ZIP](BE400-RevA.zip) into a separate folder. Open `hardware/BE400.kicad_pro` with its libraries. To recreate it, start a new project and draw the J2 branch. J1 positive feeds J2 positive through F1. After F1, R1 and D1 form a series indicator path to the common return, parallel to the load. Repeat for J3 and J4 with the specified values.
2. **Layout.** J1 sits at the top and three outputs at the bottom. Mounting holes are spaced 88 × 48 mm. Positive traces run on top, returns on the bottom. Print at 1:1. Check lead pitch, PTC height, screw access and cable clearance. Use insulating M3 spacers.
3. **Preflight.** Run schematic ERC and board DRC and check connectivity. Inspect the outline, copper layers, masks, front legend and both drill files in Gerber Viewer. The [small ZIP](BE400-A-fab.zip) matches only the original Rev A. Export a new package after changes. The archived `tools/design.py` overwrites the design files.
4. **Assembly.** With power disconnected, fit R1–R3, D1–D3 with cathodes on the square K pads, F1–F3, then J1–J4 with wire openings facing out. Inspect joints, polarity and shorts. [Resettable PTCs](https://www.littelfuse.com/assetdocs/littelfuse-ptc-radial-leaded-ruef-datasheet?assetguid=2139d828-f887-4a2a-9b25-01ddf761ab3a) are temperature-dependent. Retain external fuses sized for the wires and source.
5. **Bench.** Leave the router and battery disconnected. Power the board with a current-limited lab supply. Measure each plug unloaded and with a dummy load. Record voltage drop and temperatures. Stop here for the board-only exercise.
6. **Full build.** Have the installer check charging against the [battery specifications](https://deps.ua/downloads/Documentation/Ritar/R-LFP12.8V30AH/Ritar_R-LFP12.8V30AH_Datasheet_EN.pdf), protection at the battery, stable 12 V across the converter input range and switchover under load. Test ten mains loss and restoration cycles and a run longer than five hours without reboots. Use a 5 W dummy load for a future ONT. Fill in the [test log](test-log.csv).

**Expected results.** A new 384 Wh pack gives an estimated 16.4 h at 17 W with the switch disconnected, or 9.7 h with the switch and one 8 W PoE device. The latter assumes 85% accessible energy and a battery draw of `(17 + 3 + 8 / 0.85) / 0.90 + 1 ≈ 33.7 W`. Allow at least 3.5 h to charge from 20% to 90% at a sustained 6 A.
