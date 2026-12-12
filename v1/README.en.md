# V1 · 256 Wh UPS in one enclosure

[← All versions](../README.en.md) · [Українська](README.md) · **English** · [V2](../v2/README.en.md) · [3D-printed V3](../v3/README.en.md)

![White V1 desktop enclosure with lower 12 V panel](assets/hero.png)

**Estimated runtime for the router and optical network terminal (ONT) is 10.9 hours.** Start with the ROUTER output. Add a second branch when the ONT arrives. Reserve the third position to power an external PoE switch.

[Download the GLB model](assets/v1.glb) · [Inside view](assets/inside.png) · [Port panel](assets/ports.svg) · [12 V diagram](assets/wiring.svg)

**For the workshop** — [materials, fasteners and acceptance tests](workshop.en.md) · [A4 template](assets/panel-fit.svg) · [DXF blank](assets/insert-blank.dxf) · [STL mock-up](assets/insert-blank.stl).

## Budget and runtime

| Load | Base build | Desktop enclosure shown | Runtime | Delivery |
|---|---:|---:|---:|---:|
| Router at 12 W | ₴8,369 | ₴10,369–11,869 | 15.2 h | ₴270 |
| Router + ONT, 17 W combined | ₴8,531 | **₴10,531–12,031** | **10.9 h** | ₴270 |
| Router + ONT + switch and 8 W camera | ₴10,764 | ₴12,764–14,264 | 6.5 h | ₴370 |

**With delivery**, the desktop version with ONT comes to **₴10,801–12,301**. Allow ₴170 for one DEPS parcel up to 10 kg with the battery and UPS, plus ₴100 for the converter up to 2 kg. Collect the cabinet and small parts locally. Add ₴100 for a separate switch parcel. Apply the [delivery allowance](https://novaposhta.ua/send/from-branch/) once to either configuration. Confirm that DEPS can combine both items.

Both estimates in each row include leads and protection. The base build uses separately mounted DIN and 12 V boxes. The desktop version places both inside one steel cabinet. You can build either version without a 3D printer.

**Target at least five hours without a reboot.** This design has yet to be bench-tested. Internet access also depends on the provider's upstream backup.

<a name="market"></a>

### Ready-made alternative in Ukraine

[EcoFlow RIVER 3 UPS, 245 Wh, 300 W](https://lifovolt.com/uk/product/zariadna-stantsiia-ecoflow-river-3-ups-245-vt-hod-300-vt-40525/) was in stock at Lifovolt on 12 December 2026 for **₴15,999**. Allow ₴215 for delivery. Choose it to run the original adapters or other AC equipment without commissioning a cabinet. Test switchover and low-load shutdown with both adapters. The DC runtime estimate above does not cover inverter losses.

Choose V1 for a replaceable 256 Wh battery and separately protected 12 V branches for the router, ONT and future PoE switch. Compare the electrician’s quote with the station price before ordering. If you only need two outputs, [V2](../v2/README.en.md) costs less.

## 1. Parts in Ukraine

| [01 · Ritar](https://deps.ua/ua/katalog/accumulators-batteries/48270.html) | [02 · BestEn](https://deps.ua/ua/katalog/power-systems-lightning-protection/48996.html) | [03 · DC/DC](https://prom.ua/ua/p2135651137-universalnyj-modul-preobrazovatelstabilizatorkonverter.html) | [03 · WAGO](https://www.sferaline.ua/p/klema-5-kh-providna-kh-4mm-kv-z-natysknym-vazhelem-wago/) |
|:---:|:---:|:---:|:---:|
| [<img src="https://deps.ua/components/com_jshopping/files/img_products/wm_MzMwMzg_48270_1731673236983715124.jpg.webp" alt="Ritar 20 Ah" width="154">](https://deps.ua/ua/katalog/accumulators-batteries/48270.html) | [<img src="https://deps.ua/components/com_jshopping/files/img_products/wm_MzU2NTY_48996_1784122857103.png.webp" alt="BestEn DC UPS" width="154">](https://deps.ua/ua/katalog/power-systems-lightning-protection/48996.html) | [<img src="https://images.prom.ua/3539466730_w700_h500_universalnyj-modul-preobrazovatelstabilizatorkonverter.jpg" alt="DC/DC 12 V" width="154">](https://prom.ua/ua/p2135651137-universalnyj-modul-preobrazovatelstabilizatorkonverter.html) | [<img src="https://www.sferaline.ua/image/catalog/products/elektromontazhne-ustatkuvannya/4185/klema-5-kh-providna-kh-4mm-kv-z-natysknym-vazhelem-wago-v2.jpg" alt="WAGO 221-415" width="154">](https://www.sferaline.ua/p/klema-5-kh-providna-kh-4mm-kv-z-natysknym-vazhelem-wago/) |
| LiFePO₄ with BMS, 12.8 V, 20 Ah | DC UPS 12V 12A Smart, up to 6 A charging | 8–40 → 12 V, advertised 10 A | Two 221-415 connectors |
| ₴3,837.98 | ₴1,714.74 | ₴1,259.98 | ₴63.70 |

Product photos from DEPS, Prom.ua and Sferaline. Click a name to open its listing.

The **[shopping list CSV](parts.csv)** includes quantities, unit prices, totals and supplier links by group. For a router in the desktop cabinet select `BASE` and `DESK`. Add `ONT` and `POE` as needed. Sum the `Total_min_UAH` and `Total_max_UAH` columns. Add `Delivery_UAH` once per selected row. A zero means pickup or a shared parcel.

| Group | Contents | Cost | Delivery |
|---|---|---:|---:|
| BASE | Pictured parts at ₴6,876.40 and the hardware below at ₴1,493 | ₴8,369.40 | ₴270 |
| DESK | Folded and painted cabinet at ₴1,500–2,700 and panel with fittings at ₴500–800 | +₴2,000–3,500 | +₴0 |
| ONT | FO holder, fuse and lead for a 12 V terminal | +₴162 | +₴0 |
| POE | Switch, AUX protection, power lead and patch cables | +₴2,233 | +₴100 |

The panel budget includes three [jacks at ₴25 each](https://rozetka.com.ua/ua/616306184/p616306184/). Hold two in reserve until the ONT and switch arrive. The remaining ₴425–725 covers the insert, extra glands, fasteners and protective bonding hardware. Quote upgrade labour and any replacement jacks separately.

Estimates as of 12 December 2026. Overview totals are rounded to the nearest hryvnia. The router, ONT, camera, tools, electrician's labour and extra mains hardware are excluded. Confirm the cabinet price with a fabricator.

<details>
<summary><strong>What the ₴1,493 hardware allowance in BASE covers</strong></summary>

| Item | Budget | Delivery |
|---|---:|---:|
| 3 [covered inline fuse holders](https://gs.kh.ua/trymach-zapobizhnyka-standart-vynosnoy-30a) | ₴186 | ₴0 |
| [DC fuses](https://e-comps.com.ua/uk/zapobijniki-avtomobilni-standartni/littelfuse/) FB, FL, FR and spares | ₴100 | ₴0 |
| 2 [M5 rings](https://www.voron.ua/uk/catalog/044929--nakonechnik-rvl2-5-blue) and 2 [insulated tabs](https://radiodetali.com.ua/ua/product/klemma-mdd2-250-63x08mm-65768) to mate with the F2 harness if needed | ₴24 | ₴0 |
| Red and black [copper wire](https://epicentrk.ua/ua/shop/kabel-i-provod/fs/material-zhyly-mid/marka-pv/), [terminations](https://www.sferaline.ua/c/nakonechnyky-vtulkovi-nshvi/), heat shrink, ties and labels | ₴300 | ₴0 |
| One lead rated at least 3 A. Choose bare ends on the UPS side for BASE or plugs at both ends for DESK | ₴80 | ₴0 |
| [12 V junction box](https://tfx.com.ua/korobk-rozpodilchi/), [cable glands](https://tfx.com.ua/kabjelni-vvod-pg-mg-gjermovvod-saln-k/kabel-nyj-vvid-pg) and mounting hardware | ₴203 | ₴0 |
| [Guarded DIN enclosure with rail](https://allo.ua/ua/raspredelitel-nye-schity-i-shkafy/obschee_kolichestvo_moduley-12_sht/) sized to fit the UPS | ₴600 | ₴0 |

The base build assumes an existing sturdy shelf and mounting surface. A later move to DESK may require a new detachable lead.

</details>

### Three checks before ordering

1. **Router.** [TP-Link specifies 12 V, 2.5 A](https://www.tp-link.com/de/home-networking/wifi-router/archer-be400/). Confirm the label on your unit. Check the original plug's outer diameter, bore, length and polarity. [5.5 × 2.1 mm](https://voron.ua/uk/catalog/046310--shteker-pitaniya-5521mm-l14mm-metal-zhivlennyagtran) and [5.5 × 2.5 mm](https://www.voron.ua/uk/catalog/038966--shteker-pitaniya-5525mm-l14mm-hm-070-metal) are examples to compare. Keep the original adapter intact.
2. **Charging.** The [Ritar datasheet](https://deps.ua/downloads/Documentation/Ritar/R-LFP12.8V20Ah/Ritar_R-LFP12.8V20Ah_Datasheet_EN.pdf) lists 256 Wh and 14.6 V charging. BestEn supplies 14.4 V in LiFePO₄ mode. Before ordering, confirm this pack revision accepts that voltage and the UPS standby behaviour. Check that the supplied F2 harness can be adapted to M5 terminals.
3. **Regulation.** Choose a converter that can both boost and buck. Ask for documented continuous current and output overvoltage protection. Choose another unit if the seller cannot confirm these. **Never connect the router directly to BAT or LOAD.**

## 2. Tools and layout

| Task | What you need |
|---|---|
| Plan the installation | Tape measure, calipers for the plug, marker, labels, screwdrivers, drill and suitable anchors if needed |
| Make the 12 V leads | Safety glasses, side cutters, wire stripper, crimper with matching dies, insulated tools and a heat gun for heat shrink |
| Test at home | Multimeter, preferably a DC energy meter that records Wh, and a laptop to monitor the connection |
| Leave to the electrician | Mains installation and protection, fuse selection and load tests. Bench tools include a current-limited supply, electronic load, oscilloscope and thermometer |

**No crimper?** Order pre-crimped leads. For a single build, borrow test equipment or have a workshop run the tests.

### Cabinet and mounting

![Upper cover and DC box cover removed to show the layout](assets/inside.png)

**01 · Left.** The Ritar battery measures 181 × 77 × 167 mm and sits between stops on the base. Add a purpose-made hold-down bar or mechanically secured strap, terminal boots and access to FB. The front panel must carry no battery load.

**02 · Centre.** Keep the DIN-mounted UPS inside its own guarded enclosure. The model allows approximately 191 × 113 × 222 mm (width × depth × height). Route the rear mains lead directly into the 230 V compartment. Removing the decorative cover must leave no exposed mains contacts.

**03 · Right.** Reserve approximately 188 × 80 × 208 mm for the 12 V box. Secure the regulator, connectors and fuse holders. Allow for a cover, ventilation, access to FL and FR, and enough slack to reach the front panel. Both covers are removed in the inside view.

**For the base build**, use the [open layout](assets/layout.png) ([GLB](assets/layout.glb)) and skip to section 3. For the desktop unit follow these steps. The [wall cabinet alternative](workshop.en.md) has its own mounting layout.

1. **Dry fit.** Make a cardboard mock-up measuring 680 × 300 × 200 mm (width × height × depth, excluding feet and protrusions). Fit the actual hardware with covers, leads and bend radii. Check that the battery can be removed after the lower rail comes off. Enlarge the cabinet if necessary.
2. **Fabrication.** Ask a [sheet-metal enclosure shop](https://craft-electronics.com.ua/ua/p946521703-izgotovlenie-metallicheskih-korpusov.html) for folded steel with a white powder coat, removable upper face and separate dark lower port rail. Supply final dimensions after the dry fit.
3. **Protection.** Have the electrician check [protective bonding of metal parts to PE](https://www.rittal.com/imf/none/3_8078/1301000_Protective_conductor_brochure_EN/), including doors and removable panels, and test protective continuity. Do not rely on hinges or painted joints. Avoid unintended DC negative bonding to the chassis. Separate cable runs, protect all cut edges and fit strain-relieving glands.
4. **Cooling.** Keep low intake and high exhaust vents clear. Vent patterns in the model are illustrative. Size openings and clearances to equipment instructions and thermal tests. Repeat the test with all covers fitted during simultaneous charging and load. Reassess any original IP rating after cutting the cabinet.

### 12 V panel

![Port centres and removable label](assets/ports.svg)

| Position | Fit |
|---|---|
| ROUTER | An isolated socket after FR and a removable DC barrel cable rated ≥3 A. A 5.5 × 2.1 mm, 5 A jack illustrates the size. Insulate any conductive sleeve from the chassis. |
| ONT | Blank until a 12 V terminal is available. Then add a socket behind its own FO fuse. |
| AUX | Blank for a future **12 V** feed to the PoE switch. This port carries neither Ethernet nor PoE. |

Check the jack against the [insert template and drawing](workshop.en.md). SVG circles mark centres. Label voltage and polarity after testing.

**Optional print.** The [STL frame](assets/legend.stl) measures 156 × 14 × 2 mm and holds a [153 × 11 mm paper strip](assets/legend.svg). Print flat with the recess facing up, 0.2 mm layers and no supports. Check dimensions in the slicer, print the strip at 100% and attach the frame below the ports. A self-adhesive label works too. The frame is purely decorative.

In Blender choose **File → Import → glTF 2.0** and hide objects prefixed `COVER`. The GLB simplifies openings, fasteners, leads and partitions. Prepare manufacturing drawings after measuring the hardware.

## 3. Wiring

> [!WARNING]
> Have a qualified electrician install the 230 V supply in a guarded enclosure. Isolate mains and disconnect the battery before changing wiring. Battery terminals stay live during an outage.

![DC wiring with separate fuses and separate positive and negative connectors](assets/wiring.svg)

Dashed lines show the future ONT. Solid lines show the base build. BAT connects to the battery, LOAD is the UPS output, and IN and OUT are the converter input and output. Identify physical terminals from each unit's manual.

1. **Prepare the wire.** Remove the fuses. Keep pairs short, preferably under 0.5 m one way. Start with 2.5 mm² for the battery and DC/DC input, 1.5 mm² for output leads. Have the electrician verify cable size, current ratings and voltage drop.
2. **Make the cables separately.** Thread the glands first. Strip to the connector gauge, crimp the appropriate terminals and tug gently to check retention. With cables disconnected from equipment, check each conductor for continuity and check for shorts between conductors.
3. **Prepare the battery pair.** Positive goes through FB to BAT+, negative to BAT−. [Place FB as close as practical to battery positive](https://www.victronenergy.com/media/pg/Lithium_SuperPack_NG/en/installation.html). Keep the battery disconnected for now.
4. **Wire the DC/DC input.** From LOAD+ go through FL near the UPS to IN+. Connect LOAD− to IN−. Check converter markings. Wire colours alone cannot establish function.
5. **Distribute 12 V.** Connect OUT+ to one [WAGO](https://www.wago.com/global/installation-terminal-blocks-and-connectors/splicing-connector-with-levers/p/221-415) and OUT− to the other. All ports on each connector are common. Route positive through FR and negative directly to the return. Terminate at the router lead for BASE or the ROUTER socket for DESK. Check polarity at the plug near the router. Close unused levers. Keep the router disconnected.
6. **Check protection.** FB 10 A, FL 5 A and FR 3 A are provisional. Have the electrician check holders, DC ratings, interrupt capacity against available fault current, inrush and converter current limiting. Never increase a fuse rating to resolve a trip.
7. **First power-up.** After checking polarity, have the electrician fit the approved fuses, follow the manufacturer's connection order and verify the LiFePO₄, 14.4 V, 6 A settings. Never charge below 0 °C.

## 4. Test before relying on it

The [workshop acceptance record](workshop.en.md) covers plug measurements, protection and load tests.

- [ ] **Before connecting the router.** Have the electrician verify regulation under a dummy load, temperature and switchover. Only after these pass, unplug the original adapter and connect the new lead.
- [ ] **Switchover.** On a Windows laptop, run `ipconfig`, find the default gateway and run `ping -t GATEWAY_ADDRESS` with its address. Cycle mains off and on ten times using the enclosed supply's normal isolation control. Check router uptime after each cycle. Stop ping with Ctrl+C.
- [ ] **Endurance.** Start full and run normal traffic off-grid for 5–6 hours. Log time, Wh used and reboot count. To simulate an ONT, have the installer add a separately fused 5 W load. Pass after at least five hours without a reboot.
- [ ] **Recovery.** Restore mains. Check for automatic charging and time the refill while the router runs. If you notice unusual smells, overheating or faults, stop the test and call the electrician.

<details>
<summary>Runtime and charging calculations</summary>

- [TP-Link reports 9.1 W at idle](https://www.tp-link.com/us/landing/tp-link-sne-energy-information-2025/). The model uses 12 W in operation. Usable energy is 256 × 0.85 = 217.6 Wh. Battery draw equals combined 12 V loads / 0.90 + 1 W for the UPS. For PoE, include 3 W for the switch and camera watts / 0.85 in the combined loads.
- Router plus ONT draw an estimated 19.9 W from the battery, about 99 Wh over five hours. At 6 A net battery current, allow roughly 1.3 hours to restore that energy plus losses and taper. Going from 20% to 90% takes at least 2 h 20 min at 6 A or 7 h at 2 A.

</details>

## 5. Later upgrades

**ONT · +₴162.** Wait for the provider's terminal. For a 12 V, 0.5 A model, add a separate lead with a matching plug, a holder and an approved FO fuse (provisionally 1 A). Isolate both sources and follow the dashed lines. Verify polarity. Connect ONT Ethernet to router WAN. A 5 V or 9 V terminal needs its own converter.

**PoE · +₴2,233.** For an 8 W camera, consider the active [SEVEN PS204D-12V](https://seven-systems.ua/merezheve-obladnannia-ta-poe-ua/oblachno-upravlyaemyy-6-portovyy-poe-kommutator-seven-ps204d-12v-cloud-poe-4-up-2) switch at ₴1,871. The remaining ₴362 covers a holder, fuses, power lead and [patch cables](https://net-server.com.ua/patch-kordy-utp/). It supports IEEE 802.3af/at but is limited to **100 Mb/s**. For a fast access point, choose a model with 1 or 2.5 Gb/s ports.

1. SEVEN requires a 12 V, 5 A supply. Recalculate FL and the new branch protection. Check combined peak load, startup at low battery voltage and simultaneous charging. The base wiring does not cover the full switch rating.
2. Isolate both sources. Run a dedicated pair from the WAGOs with a positive fuse to a verified AUX jack or separate cable. Use this to feed the 12 V switch input. Connect router LAN to the unpowered uplink and the camera to a PoE port. Never apply passive PoE to the Archer.
3. Repeat the tests after each upgrade. Include camera night lighting. With sustained loads of 17 W for the router, 6 W for ONT and 12 W for the camera, expect **4.8 h**. To clear five hours, consider replacing the battery with [Ritar 30 Ah](https://mar.net.ua/ua/p2613172648-lifepo4-akkumulyator-ritar.html) and [M6 rings](https://voron.ua/catalog/023406--nakonechnik_rv2-6), about ₴5,584 together. Estimated runtime is 7.2 h. Recheck charging, protection and mounting. Do not parallel different batteries.

<details>
<summary>Ukrainian videos on related builds</summary>

- Іван RIO — [wiring](https://www.youtube.com/watch?v=M09RYO-aPhc&t=125s), [heat check](https://www.youtube.com/watch?v=M09RYO-aPhc&t=830s), [charger selection](https://www.youtube.com/watch?v=WIUUhlpKOao&t=114s) and [LiFePO₄](https://www.youtube.com/watch?v=KHaZNwg57pw&t=185s).
- Галік Продакшин — [USB power for small loads](https://www.youtube.com/watch?v=DVpP-Chsml0).

These pointers use video descriptions and chapters. The example 15 W module cannot cover the BE400 adapter's full rating.

</details>
