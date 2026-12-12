[← All versions](../README.en.md) · [Українська](README.md) · **English** · [Budget V3](../v3/README.en.md)

# V2 · Single-box UPS

**Choose 10 Ah for a 12 W router. For a router plus optical network terminal (ONT), I recommend 15 Ah.** The [Digital Energy DE1260][de] wall unit includes a charger and automatic transfer circuit. Buy the battery separately.

**This design is still at the planning stage.** Before ordering, verify that the cover closes over the selected pack and leads. Five-hour uptime and charging speed still need physical testing.

![V2 with and without the cover. Supply above the battery with separate cable exits](assets/compact.png)

[Installation and test sheet](CHECKLIST.en.md) · [12 V diagram](assets/dc.svg) · [Blender model](assets/compact.glb) · [Interior photo][inside]

Both views show the same device. Use the actual enclosure to locate mounting holes and terminals.

## Cost and runtime

| Battery | Router only, 12 W | Router + ONT, 17 W total | 20% to 90% at 5 A | Delivery |
|---|---:|---:|---:|---:|
| [10 Ah, 128 Wh][ten] | **₴4,100** · 7.6 h | **₴4,262** · 5.5 h | at least 1 h 24 min | ₴160 |
| [15 Ah, 190 Wh][fifteen] | **₴4,900** · 11.3 h | **₴5,062** · 8.1 h | at least 2 h 6 min | ₴160 |

**With delivery** budget ₴4,260 or ₴5,060 for the router alone, **₴4,422 or ₴5,222** with the ONT lead (10 or 15 Ah respectively). The [₴160 allowance](https://novaposhta.ua/send/from-branch/) assumes a single Digital Energy parcel up to 10 kg and local pickup of accessories. Confirm one shipment before paying. A second seller can wipe out the ₴100 discount on Prom.

**Will it last five hours?** Measure average power at the router and ONT’s 12 V inputs over an hour of normal use. At 20 W combined the smaller pack gives just 4.7 hours. At 17 W and 80% of initial capacity, expect 4.4 hours on 10 Ah and 6.5 hours on 15 Ah.

<details>
<summary>Five-hour load limits and calculation</summary>

| Combined device load | 10 Ah | 15 Ah |
|---|---:|---:|
| New battery | up to 18.6 W | up to 28.1 W |
| 80% capacity remaining | up to 14.7 W | up to 22.3 W |

Limits are rounded down to 0.1 W. Assume 85% usable energy, 90% efficiency and 1 W UPS overhead. Runtime in hours = rated Wh × remaining capacity fraction × 0.85 / (load in watts / 0.90 + 1). For example, 128 × 0.85 / (17 / 0.90 + 1) ≈ 5.47 hours.

The rated 5 A charging current and 60 W output may be unavailable simultaneously. Time from 20% to 90% = capacity in Ah × 0.7 / average charge current. If the 15 Ah battery receives an average of 3 A while powering the load, that stage takes 3 h 30 min.

</details>

<a name="market"></a>

### Ready-made alternative in Ukraine

[SEVEN UPS-7967M metal kit with an 8 Ah battery](https://seven-systems.ua/systema-kontroliu-ta-upravlinnia-dostupom-skud-ua/bloky-zhyvlennia-ua/dzherela-bezperebiinoho-zhyvlennia-dbzh-bbzh-ta-akb/bespereboynoe-pitanie-ibp-v-metallicheskom-korpuse-12v-3a-s-akb-lifepo4-102-4-vtch) was in stock on 12 December 2026 for **₴3,588** plus an estimated ₴155 delivery. The kit includes a splitter and 2 A charging. It is worth considering for a light load. Confirm regulated 12 V on both mains and battery before connecting the BE400. The 3 A output leaves no margin at the assumed 2.5 A + 0.5 A ratings.

At 17 W, 102.4 Wh gives about **4.4 h** using the same assumptions. V2 lets you pick 128 or 190 Wh and recharge at up to 5 A. For short intervals between outages, check the charging current with both devices running.

## Parts in Ukraine

| [UPS][de] | [Battery][ten] | [Layout][inside] |
|:---:|:---:|:---:|
| ![White DE1260][case] | ![Digital Energy 10 Ah][pack] | ![Open DE1260][inside] |

Photos by Digital Energy. Prices as of 12 December 2026 exclude installation, tools and network devices.

| Item | Quantity | Cost | Delivery |
|---|---:|---:|---:|
| [Digital Energy DE1260][de] in a 240 × 240 × 80 mm plastic enclosure, regulated 12 V, 60 W, up to 5 A charging | 1 | ₴1,810 | ₴160 |
| [Digital Energy 12.8 V 10 Ah LiFePO₄ with BMS][ten], 151 × 65 × 94 mm | 1 | ₴1,960 | Included |
| Lead with a [plug][plug] matched to the BE400, rated at least 3 A | 1 | ~₴80 | ₴0 |
| [Holders][holder] and [DC fuses][fuse] for the battery and router branch as needed | set | ~₴164 | ₴0 |
| [Glands][gland], terminations, markings, mounting hardware and mains cord if needed | allowance | ~₴86 | ₴0 |
| **Total for router** | | **₴4,100** | **₴160** |

[Digital Energy on Prom][prom] listed the UPS at ₴1,710. If the terms match, deduct ₴100. The 15 Ah battery costs ₴2,760 with the same listed dimensions. Allow ₴162 for a second protected 12 V lead for an ONT.

**Before paying, ask the supplier to confirm the build.** Here is a message you can use.

> Can you quote an assembled DE1260 with a 10 or 15 Ah Digital Energy pack? Please include photos of the terminals and leads fitted, and the closed lid. I need regulated 12 V on mains and battery, up to 2.5 A for the router plus 0.5 A for a future ONT. Can you supply one protected output now and leave space for another? What charge current remains under a 17 W load? Can you ship the complete order as one parcel? Please quote delivery to a Nova Poshta branch separately.

## Assembly and testing

> [!WARNING]
> The 230 V terminals sit near the 12 V output. Have the supplier or a qualified electrician assemble the unit. Isolate mains and disconnect the battery before modifications. The battery terminals remain live during outages.

![Separate branches from the regulated DE1260 output to the BE400 and an optional ONT](assets/dc.svg)

**F1 and F2** are positive branch fuses. **P1 and P2** mark the cable ends where voltage is measured. Solid dots indicate junctions. Dashed lines show the future ONT branch. This diagram covers the 12 V output only. Check each plug's polarity against that device's original adapter.

1. **Now.** Check the [BE400’s 12 V, 2.5 A rating][router], plug dimensions and polarity. Keep the original adapter intact. Order P1 only with a blanked entry for P2.
2. **At the workshop.** Share the [installation and test sheet](CHECKLIST.en.md). Ask the installer to check polarity and loaded voltage at the plug on both sources and during changeover. Never power the router directly from the battery.
3. **At home.** Mount the completed enclosure in a dry spot with clear vents. Unplug the original adapter and connect the verified P1 lead. Run ten transfer cycles with the external switch and a five-hour outage test from a full charge. Confirm automatic charging on mains return. Never charge the pack below 0 °C.
4. **When the ONT arrives.** Check voltage, current and plug. Have the installer add a separate protected P2 branch for a 12 V device. A 5 or 9 V terminal needs its own converter. Connect ONT Ethernet to WAN and repeat the test with both devices. For PoE see [V1](../v1/README.en.md).

## Enclosures, printing and alternatives

- **3D printing is optional.** Download the [12V](assets/12V.stl) and [ONT](assets/ONT.stl) cable tags. Each measures 36 × 12 × 2.6 mm. Print flat side down at 0.2 mm layer height without supports. Attach outside the enclosure using soft ties through the 2.5 × 4.5 mm slots. Use for identification only.
- **The ₴5,400 bundle.** The quoted price combines a ₴1,710 UPS with a ₴3,690 20 Ah battery. Allow about ₴5,730 including accessories. The [manufacturer's 20 Ah model][twenty] measures 175 × 72 × 150 mm. The cabinet is 80 mm deep externally. Before ordering for a single enclosure, ask for the internal bay dimensions and a photo of this exact combination with its lid closed.
- **Metal enclosure.** A [Trinix PSU-1210LED(M) LiFePO₄][tri] ([photo][steel]) with a 10 Ah pack, [regulator][reg] and accessories costs about **₴6,000**. Its [manual][manual] specifies 14.4 V on mains in LiFePO₄ mode and battery voltage during outages. **Never connect the BE400 directly.** Check [component fit and charging limits](CHECKLIST.en.md#metal) before ordering.

[de]: https://digitalenergy.com.ua/produktsiia/bbzh/bbzh-de1260
[prom]: https://prom.ua/ua/p2956661859-blok-besperebojnogo-pitaniya.html
[ten]: https://digitalenergy.com.ua/produktsiia/akumuliatory-lifepo4/akumuliator-lifepo4-12v-10ah
[fifteen]: https://digitalenergy.com.ua/produktsiia/akumuliatory-lifepo4/akumuliator-lifepo4-12v-15ah
[twenty]: https://digitalenergy.com.ua/produktsiia/akumuliatory-lifepo4/akumuliator-lifepo4-12v-20ah
[tri]: https://trinix.ua/product/dzherelo-bezperebijnogo-zhyvlennya-trinix-psu-1210ledm-lifepo4/
[manual]: https://trinix.ua/wp-content/uploads/psu1210_led_m_manual_ua.pdf
[reg]: https://koo.od.ua/stabilizator-napruhy-dc-dc-8-40v-12v-5a-ip66-74kh74kh32-mm/
[router]: https://www.tp-link.com/de/home-networking/wifi-router/archer-be400/
[plug]: https://bms.com.ua/uk/20-connector
[holder]: https://gs.kh.ua/trymach-zapobizhnyka-standart-vynosnoy-30a
[fuse]: https://e-comps.com.ua/uk/zapobijniki-avtomobilni-standartni/littelfuse/
[gland]: https://tfx.com.ua/kabjelni-vvod-pg-mg-gjermovvod-saln-k/kabel-nyj-vvid-pg
[case]: https://digitalenergy.com.ua/images/1_de/products/DE1260/de1260_01.webp
[inside]: https://digitalenergy.com.ua/images/1_de/products/DE1260/de1260_03.webp
[pack]: https://digitalenergy.com.ua/images/1_de/products/10/akb_10_01.webp
[steel]: https://trinix.ua/wp-content/uploads/47509d5e-f9d4-11ef-a243-00155d8a3501_0a405f51-210c-11f0-a244-00155d8a3501.jpeg
