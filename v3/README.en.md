[← All versions](../README.en.md) · [Українська](README.md) · **English** · [V1](../v1/README.en.md) · [V2](../v2/README.en.md)

# V3 · UPS with a 3D-printed case

**Budget ₴2,375 for the BE400 alone or ₴2,990 to cover a future optical network terminal (ONT).** Both builds use the same enclosure. Only low voltage enters the case. The mains adapter stays outside.

![V3 enclosure with the vents above the UPS board](assets/hero.png)

[Download the GLB model](assets/v3.glb) · [Download all STLs as ZIP](assets/V3-print.zip) · [Print files](print/) · [Wiring diagram](assets/power.svg)

| Battery | Target cost | Router at 12 W | Router + ONT at 17 W |
|---|---:|---:|---:|
| [3S2P, 10 Ah, 108 Wh][small] | ₴2,375 | 6.4 h | 4.6 h |
| [3S3P, 15 Ah, 162 Wh][pack] | ₴2,990 | 9.6 h | 6.9 h |

This is **a prototype for testing**. Electronics, temperatures and fit have yet to be physically tested. Costs depend on the protected battery quote and home printing. Runtimes are estimates. Choose 15 Ah for the five-hour target with a future ONT.

> [!IMPORTANT]
> [Arduino.ua][ups] specifies **11–13 V** and **36 W maximum** for the ASC285. [TP-Link][tp] specifies 12 V, 2.5 A. Compatibility across the full range remains unconfirmed. Test with a dummy load first. Stop if voltage is unstable or outside the allowed range. The budget excludes any additional regulator.

**Charging is limited to 0.5 A.** Going from 20% to 90% takes at least 14 hours for 10 Ah or 21 hours for 15 Ah. If mains returns for just a few hours between outages, consider [V2 with up to 5 A charging](../v2/README.en.md).

## 1. Ukraine parts budget

Prices checked on 12 December 2026. The first three lines are seller prices. Other entries are spending limits for a self-build. Both budgets allow for two output leads. Leave the second disconnected until the ONT arrives.

| Part | Cost for 15 Ah |
|---|---:|
| [LiTek Samsung 50S 3S3P, code 10098][pack], base price **without a protection board** | ₴1,845 |
| [ASC285 UPS board][ups], 12 V input, 3S battery, [photo][photo] | ₴179 |
| [12 V / 5 A external supply with cord][psu], 5.5 × 2.5 mm plug | ₴326 |
| Workshop allowance for [3S protection and balancing][bms], insulation and leads | up to ₴250 |
| [Input socket and leads][connectors] for router and ONT | up to ₴120 |
| [DC fuses][fuses], holders and wire | up to ₴85 |
| [Glands][glands], blanking plug, screws, straps, feet and board mounting | up to ₴60 |
| Home printing from existing [PETG][pet] including electricity | up to ₴125 |
| **Total** | **₴2,990** |

For the smaller model substitute [LiTek 10097][small] at ₴1,230. Shipping, tools and electronics assembly labour are extra. If buying a full spool from ₴350, recalculate the cash outlay. The larger build will exceed ₴3,000. Obtain a separate quote for outsourced printing.

**Get the battery quote first.** With other costs as listed, the complete protected battery including assembly must cost **₴2,105 or less** to stay within ₴3,000. LiTek offers custom builds. Here is a request for the workshop.

> Please quote an insulated 3S3P Li-ion module rated at 10.8 V, 15 Ah, 12.6 V fully charged. Maximum size including BMS is 82 × 82 × 82 mm, with flexible leads exiting towards the board. Include balancing, per-group overcharge and deep discharge protection, short-circuit, overload and temperature protection, a protected common port for charging and discharging, and a continuous rating of at least 6 A. Confirm ASC285 compatibility, cutoffs, polarity, a drawing showing cable exit and the total price before printing.

If the quote exceeds the limit, use the smaller pack for the router alone or revise the budget. **Keep the BMS and fuses.** [Avoid loose lithium cells][safety]. The unprotected LiTek base pack cannot be connected directly. Use only a complete protected battery whose manufacturer approves charging from the ASC285.

## 2. Printing and fit

![Protected battery with two straps on the left, board compartment on the right](assets/inside.png)

The closed case measures **176 × 114 × 96.4 mm** excluding feet, screws and leads. Allow at least 190 × 130 mm on the bed including brim. The board, protected pack and wiring in the model are illustrative. Identify terminals on the actual board. Import the GLB in Blender via File → Import → glTF 2.0. Hide objects prefixed with `Lid ` to see inside.

| File | Use |
|---|---|
| [coupon.stl](print/coupon.stl) | Print this 42 × 15 × 23 mm sample first. Check gland fit, screw engagement and bridging over the hole. |
| [base.stl](print/base.stl) | Print bottom down. Three Ø12.6 mm holes in the rear wall accept M12 glands. |
| [lid.stl](print/lid.stl) | Print flat. Position the vents above the board. |
| [carrier.stl](print/carrier.stl) | Removable 50 × 74 mm mounting plate. Adapt the mounts to the actual board. |
| [label.svg](print/label.svg) | 55 × 27 mm label. Print on paper or film at 100% scale. |
| [case.py](print/case.py) | Parametric STL source. Regenerate with Python 3.11, manifold3d 4 and trimesh 5. |

1. Start with a 0.4 mm nozzle, 0.2 mm layers, 3 walls, 4 top and bottom layers and 15–20% infill. Inspect the coupon for overhangs and add local supports if needed.
2. Check the layer preview and mass in the slicer. The four parts have a combined solid volume of about 248 cm³. For example, 300 g of PETG at ₴350/kg costs ₴105, leaving ₴20 for electricity. Keep vents clear. Printed PETG has no verified fire rating here.
3. Test eight 3 × 10 mm pan-head screws for plastic. The posts have Ø2.5 mm pilots, the lid and carrier have Ø3.5 mm clearance holes. Test tightening on the coupon to avoid splitting posts.
4. Deburr before installing electronics. Add four feet at least 4 mm tall. Feed two 10 mm soft straps through the 3 × 13 mm slots. Use a 2 mm insulating pad under the battery and insulating stops for the smaller pack. Avoid compressing the battery.
5. Dry-fit the board on the carrier. Use insulated edge clips with at least 5 mm clearance beneath the PCB. Do not drill the PCB. Check access to pads and room for cables. Fit the carrier to the four posts. Nothing should shift when tilted.

## 3. Wiring and verification

![Adapter to IN, protected battery through FB, separate FR and FO outputs](assets/power.svg)

**Tools.** For the shell, use calipers, a screwdriver and a deburring tool. For electronics, use a multimeter, wire stripper, soldering station, heat shrink and appropriate crimpers. Have a workshop assemble and bench-test the electronics if inexperienced.

1. With all sources disconnected, label rear exits **IN / BE400 / ONT**. Use an input lead with a 5.5 × 2.5 mm socket. Check BE400 plug dimensions and polarity against the original adapter and use a lead rated at least 3 A. Blank the third hole until you have an ONT.
2. Have the technician verify ASC285 markings and solder the leads with the pack disconnected. Adapter input goes to IN±. Each load gets its own pair from OUT±. Fit FB near battery positive, FR and FO on the positive outputs. Select fuse currents and interrupt ratings based on wire size, startup current, BMS and board characteristics.
3. Test cable continuity and polarity. Connect the protected battery port to B± last per the board instructions. Do not modify jumpers to speed up charging. Keep mains outside the enclosure.
4. Before connecting devices, have the workshop verify charge current and termination, simulate low voltage cutoff, measure plug voltages under load and scope transfer transients. Test on mains and battery at several charge levels. The 11.7–12.3 V target is a project criterion. Also observe the device manufacturers’ limits.
5. Run a one-hour thermal test with the cover on at the highest expected load. The combined 2.5 + 0.5 A nameplate ratings at 12 V equal the advertised 36 W maximum. Avoid relying on this continuously. Choose V2 if peaks approach 36 W. This wiring does not support a 5 V or 9 V ONT.
6. Only after passing the tests, unplug the original adapter and connect the devices. Cycle the adapter's mains input ten times. Then run off-grid for 5–6 hours starting full. Record uptime, energy drawn in Wh and refill time. Stop if there is excessive heat, odour or unstable voltage.

<details>
<summary>Runtime assumptions</summary>

Use 85% of nominal energy. Battery draw equals combined load watts / 0.90 + 1 W. For 162 Wh and 17 W this gives 137.7 / 19.89 ≈ 6.9 hours. At 80% battery health this drops to 5.5 hours. Five hours at 17 W uses roughly 99 Wh. At 10.8 V and 0.5 A this takes about 18.4 hours to restore plus losses and taper. Simulate a future ONT with a separate fused 5 W dummy load.

</details>

[ups]: https://arduino.ua/prod7374-modyl-rezervnogo-jivlennyazaryadki-12v36vt-vid-batarei-3s-lipo
[pack]: https://litek.com.ua/product/akumulyatorna-zbirka-3s3p-samsung-50s-15000-mah
[small]: https://litek.com.ua/product/akumulyatorna-zbirka-3s2p-samsung-50s-10000-mah
[pet]: https://drugarnya.com.ua/filament/petg/
[psu]: https://arduino.ua/prod2284-impylsnii-blok-pitaniya-12v-5a
[bms]: https://arduino.ua/cat506-3s
[safety]: https://www.samsungsdi.com/business/isi.html
[tp]: https://www.tp-link.com/de/home-networking/wifi-router/archer-be400/
[photo]: https://arduino.ua/products_pictures/asc285/large_asc285_1.jpg
[fuses]: https://e-comps.com.ua/uk/zapobijniki-avtomobilni-standartni/littelfuse/
[glands]: https://tfx.com.ua/kabjelni-vvod-pg-mg-gjermovvod-saln-k/kabel-nyj-vvid-pg
[connectors]: https://bms.com.ua/uk/20-connector
