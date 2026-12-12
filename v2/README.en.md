[← All versions](../README.en.md) · [Українська](README.md) · **English** · [Budget V3](../v3/README.en.md)

# V2 · Single-box UPS

**Choose 10 Ah for the router alone. For a router plus fibre terminal, I recommend 15 Ah.** The battery, charger and automatic transfer circuit share a wall enclosure. Two cables leave the box, one to the outlet and one to the router. Add a separate lead for the optical network terminal (ONT) when it arrives.

![V2 with and without the cover. Supply above the battery with separate cable exits](assets/compact.png)

[Installation and test sheet](CHECKLIST.en.md) · [12 V diagram](assets/dc.svg) · [Blender model](assets/compact.glb) · [Interior photo][inside]

The render shows two views of one unit. The lettering, guards and glands illustrate a possible finish. Use the actual hardware and manual to locate mounting holes and terminals.

## Cost and runtime

| Battery | Router only, 12 W | Router + ONT, 17 W total | 20% to 90% at 5 A |
|---|---:|---:|---:|
| [10 Ah, 128 Wh][ten] | **₴4,100** · 7.6 h | **₴4,262** · 5.5 h | at least 1 h 24 min |
| [15 Ah, 190 Wh][fifteen] | **₴4,900** · 11.3 h | **₴5,062** · 8.1 h | at least 2 h 6 min |

These estimates assume a new battery. The design has yet to be bench-tested. **The 10 Ah option leaves little margin with an ONT.** At 20 W combined load, it lasts an estimated 4.7 hours. At 80% battery health and 17 W load, expect 4.4 hours for the smaller pack and 6.5 hours for the larger one.

<details>
<summary>Check the calculation for your load</summary>

Divide usable energy by battery draw. For comparison with V1 we assume 85% usable energy, 90% efficiency and 1 W UPS overhead. For example, 128 × 0.85 / (17 / 0.90 + 1) ≈ 5.47 hours. Measure losses and cutoff behaviour. The 10 Ah battery can sustain 21.76 W on average at the battery for five hours under these assumptions.

The manufacturer lists 5 A charging. Times in the table use capacity × 0.7 / 5. Charging current may drop while powering the router and towards full charge. A five-hour outage at 17 W uses about 99 Wh, roughly 1.6 hours to replenish at 5 A plus losses and taper.

</details>

## Parts in Ukraine

| [UPS][de] | [Battery][ten] | [Layout][inside] |
|:---:|:---:|:---:|
| ![White DE1260][case] | ![Digital Energy 10 Ah][pack] | ![Open DE1260][inside] |

Photos by Digital Energy. Prices as of 12 December 2026 exclude installation, tools, delivery and network devices.

| Item | Quantity | Cost |
|---|---:|---:|
| [Digital Energy DE1260][de] in a 240 × 240 × 80 mm plastic enclosure, regulated 12 V, 60 W, up to 5 A charging | 1 | ₴1,810 |
| [Digital Energy 12.8 V 10 Ah LiFePO₄ with BMS][ten], 151 × 65 × 94 mm | 1 | ₴1,960 |
| Lead with a [plug][plug] matched to the BE400, rated at least 3 A | 1 | ~₴80 |
| [Holders][holder] and [DC fuses][fuse] for the battery and router branch as needed | set | ~₴164 |
| [Glands][gland], terminations, markings, mounting hardware and mains cord if needed | allowance | ~₴86 |
| **Total for router** | | **₴4,100** |

[Digital Energy on Prom][prom] listed the UPS at ₴1,710. If the terms match, deduct ₴100. The 15 Ah battery costs ₴2,760 with the same listed dimensions. Allow ₴162 for a second protected 12 V lead for an ONT.

**Before paying, ask the supplier to confirm the build.** Here is a message you can use.

> Can you install the 10 or 15 Ah Digital Energy pack in the DE1260 with protected terminals and the lid closed? I need regulated 12 V on mains and battery, up to 2.5 A for the router and 0.5 A for an ONT simultaneously. What charging current remains under load? Which fuses and cables are included? Can you quote an assembled, tested unit with two separate outputs?

## Assembly and testing

> [!WARNING]
> The 230 V terminals sit near the 12 V output. Have the supplier or a qualified electrician assemble the unit. Isolate mains and disconnect the battery before modifications. The battery terminals remain live during outages.

![Separate branches from the regulated DE1260 output to the BE400 and an optional ONT](assets/dc.svg)

**F1 and F2** are positive branch fuses. **P1 and P2** mark the cable ends where voltage is measured. Solid dots indicate junctions. Dashed lines show the future ONT branch. This diagram covers the 12 V output only. Check each plug's polarity against that device's original adapter.

1. **Check the plug.** [The BE400 requires 12 V DC, 2.5 A][router]. Verify the label, polarity, bore, outer diameter and insertion length of the original plug. Keep the stock cable intact. Borrow calipers and a multimeter if needed.
2. **Plan the installation.** Have the installer check clearance including terminals, secure the pack and insulate the contacts. Route mains and low-voltage cables separately with strain relief. The lid must close without pressing on the leads. Keep the side vents clear.
3. **Separate the branches.** Have the installer verify protection near battery positive per the UPS manual. Feed each device with its own protected pair from the regulated output. Check wire size, inrush and fuse interrupt rating. Never power the router from the battery terminals.
4. **Test before connecting the router.** Ask the installer to measure voltage and polarity at the plug with a dummy load up to 2.5 A, on mains, on battery and during changeover. The project target is 11.7–12.3 V. Stop if the voltage follows the battery charge voltage or spikes occur.
5. **Mount the completed unit.** Choose a dry spot near the router and use the manufacturer's mounting instructions. After the tests, unplug the original adapter and connect the BE400 to the new supply. Never charge below 0 °C.
6. **Verify uptime.** With the cover closed, cycle mains ten times using the normal external switch. Check router uptime and ping the local gateway. Then run for 5–6 hours off-grid under typical load. Record runtime, reboots and refill time after power returns. Stop if the enclosure overheats or you notice unusual odours.

Give the installer the [fit checklist, cable selection examples and test log](CHECKLIST.en.md).

**While waiting for the ONT**, ask the installer to simulate a 5 W load on the second output. Check the actual terminal's voltage and plug before connecting it. A 5 or 9 V ONT needs a separate converter. Connect ONT Ethernet to WAN. Target five hours or more without a reboot. Repeat the test after changes. For heavier PoE loads see [V1](../v1/README.en.md).

## Enclosures, printing and alternatives

- **3D printing is optional.** Download the [12V](assets/12V.stl) and [ONT](assets/ONT.stl) cable tags. Each measures 36 × 12 × 2.6 mm. Print flat side down at 0.2 mm layer height without supports. Attach outside the enclosure using soft ties through the 2.5 × 4.5 mm slots. Use for identification only.
- **The ₴5,400 bundle.** The quoted price combines a ₴1,710 UPS with a ₴3,690 20 Ah battery. Allow about ₴5,730 including accessories. The [manufacturer's 20 Ah model][twenty] measures 175 × 72 × 150 mm. The cabinet is 80 mm deep externally. Before ordering for a single enclosure, ask for the internal bay dimensions and a photo of this exact combination with its lid closed.
- **Metal enclosure.** The [Trinix PSU-1210LED(M) LiFePO₄][tri] ([photo][steel]) has a lock and measures 295 × 195 × 90 mm. Its [manual][manual] specifies 2 A charging, 14.4 V on mains in LiFePO₄ mode and battery voltage during outages. **Never connect the BE400 directly.** Use a verified [8–40 to 12 V, 5 A regulator][reg]. Budget ₴2,768 + ₴1,960 + ₴819 + ₴450 ≈ **₴6,000** with the 10 Ah battery. Before purchase confirm clearance for the 74 × 74 × 32 mm regulator, charging profile and cooling. Have an electrician check [protective bonding of enclosure and door][pe], cable protection at metal edges and operation under load. This separate configuration has not been fit-tested.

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
[pe]: https://www.rittal.com/imf/none/3_8078/1301000_Protective_conductor_brochure_EN/
