[← All versions](../README.en.md) · [Українська](README.md) · **English** · [V1](../v1/README.en.md) · [V2](../v2/README.en.md)

# V3 · UPS with a 3D-printed case

**Allow ₴2,575 delivered for the BE400 alone or ₴3,190 for the router and a future optical network terminal (ONT).** Both builds use the same enclosure. Only low voltage enters the case. The mains adapter stays outside.

![V3 enclosure with the vents above the UPS board](assets/hero.png)

[Download the GLB model](assets/v3.glb) · [Download all STLs as ZIP](assets/V3-print.zip) · [Print files](print/) · [Wiring diagram](assets/power.svg)

| Battery | Parts | Router at 12 W | Router + ONT at 17 W | Delivery |
|---|---:|---:|---:|---:|
| [3S2P, 10 Ah, 108 Wh][small] | ₴2,375 | 6.4 h | 4.6 h | ₴200 |
| [3S3P, 15 Ah, 162 Wh][pack] | ₴2,990 | 9.6 h | 6.9 h | ₴200 |

This **prototype has yet to be physically tested**. Costs depend on the protected battery quote and home printing. Runtimes are estimates. Choose 15 Ah for five hours with a future ONT at 17 W combined. **V3 has no PoE output.**

**Before buying parts**, use a DC wattmeter between the original adapter and the BE400 during active Wi-Fi use. Allow 5 W for a future ONT. Under the assumptions below, the estimated average load limits for five hours are 15.6 W with a new 10 Ah battery and 23.9 W with a new 15 Ah battery. Allow for battery ageing.

> [!IMPORTANT]
> [Arduino.ua][ups] specifies **11–13 V** and **36 W maximum** for the ASC285. [TP-Link][tp] specifies 12 V, 2.5 A. Compatibility across the full range remains unconfirmed. Test with a dummy load first. Stop if voltage is unstable or outside the allowed range. The budget excludes any additional regulator.

**Charging is limited to 0.5 A.** Going from 20% to 90% takes at least 14 hours for 10 Ah or 21 hours for 15 Ah. If mains returns for just a few hours between outages, consider [V2 with up to 5 A charging](../v2/README.en.md).

<a name="market"></a>

### Ready-made alternatives in Ukraine

Both listings showed stock on 12 December 2026.

- [WGP UPS103C, 42-00317](https://ipstore.com.ua/mini-ups-wgp-ups103c-20000mah-5v-12v-dlya-routera) costs **₴3,219** plus about ₴110 delivery. Each 12 V output is limited to 1 A. This is below the BE400’s 2.5 A rating, even though the included adapter is rated 3 A. Skip this model for the BE400.
- [BattZone 36 W, black](https://hard.rozetka.com.ua/ua/618045812/p618045812/) costs **₴3,999** plus about ₴110 delivery. It is simpler for the router alone if the seller confirms continuous 12 V / 3 A, correct polarity and plug fit. The splitter shares a single output. The second DC socket supplies 9 V. Ask for measured energy at 12 V under a 17 W load. Five hours requires **85 Wh at the outputs**.

V3 gives you a choice of battery, a printable case and separately fused leads. The trade-offs are slow charging, assembly and bench testing. If you cannot verify the voltage range, choose [V2](../v2/README.en.md).

## 1. Ukraine parts budget

Prices checked on 12 December 2026. The first three lines are seller prices. Other entries are spending limits for a self-build. Both budgets allow for two output leads. Leave the second disconnected until the ONT arrives.

| Part | Cost for 15 Ah | Delivery |
|---|---:|---:|
| [LiTek Samsung 50S 3S3P, code 10098][pack], base price **without a protection board** | ₴1,845 | ₴105 |
| [ASC285 UPS board][ups], 12 V input, 3S battery, [photo][photo] | ₴179 | ₴95 |
| [12 V / 5 A external supply with cord][psu], 5.5 × 2.5 mm plug | ₴326 | Shared parcel |
| Workshop allowance for [3S protection and balancing][bms], insulation and leads | up to ₴250 | Shared parcel |
| [Input socket and leads][connectors] for router and ONT | up to ₴120 | ₴0 |
| [DC fuses][fuses], holders and wire | up to ₴85 | ₴0 |
| [Glands][glands], blanking plug, screws, straps, feet and board mounting | up to ₴60 | ₴0 |
| Home printing from existing [PETG][pet] including electricity | up to ₴125 | ₴0 |
| **Total** | **₴2,990** | **₴200** |

**Delivery** assumes two [Nova Poshta parcels](https://novaposhta.ua/send/from-branch/) up to 2 kg each. Allow ₴105 for the finished protected pack from [LiTek](https://litek.com.ua/delivery) and ₴95 for the board and adapter together from [Arduino.ua](https://arduino.ua/inf3-oplata-i-dostavka). Collect hardware locally. With free pickup the 15 Ah build leaves ₴10 of the ₴3,000 budget. With both parcels it runs ₴190 over.

For the smaller model substitute [LiTek 10097][small] at ₴1,230. Tools and electronics assembly labour are extra. If buying a full spool from ₴350, recalculate the cash outlay. The larger build will exceed ₴3,000. Obtain a separate quote for outsourced printing.

**Get the battery quote first.** With other costs as listed, the complete protected battery including assembly must cost **at most ₴2,105** with free pickup or **₴1,905** with ₴200 shipping to stay within ₴3,000. The latter leaves only ₴60 for protection and assembly. If the quote is higher, increase the budget. Battery protection is essential. LiTek offers custom builds. Here is a request for the workshop.

> Please quote an insulated 3S3P Li-ion module rated at 10.8 V, 15 Ah, 12.6 V fully charged. Maximum size including BMS is 82 × 82 × 82 mm, with flexible leads exiting towards the board. Include balancing, per-group overcharge and deep discharge protection, short-circuit, overload and temperature protection, a protected common port for charging and discharging, and a continuous rating of at least 6 A. Confirm ASC285 compatibility, cutoffs, polarity, a drawing showing cable exit and the total price before printing. Can you ship the complete order as one parcel? Please quote delivery to a Nova Poshta branch separately.

For the smaller pack specify **3S2P, 10 Ah** and keep the same protection requirements. [LiTek][pack] sells the base pack without a BMS. [Samsung SDI][safety] requires a protected pack and constant-current, constant-voltage (CC/CV) charging. Order a complete module only after its manufacturer confirms ASC285 compatibility and conditions for long-term UPS use. Until then, keep the prototype off continuous power.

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
3. Use eight 3 × 10 mm pan-head screws for plastic, four each for the lid and carrier. Test tightening on the coupon to avoid splitting posts.
4. Deburr before installing electronics. Add four feet at least 4 mm tall. Feed two 10 mm soft straps through the 3 × 13 mm slots. Use a 2 mm insulating pad under the battery and insulating stops for the smaller pack. Avoid compressing the battery.
5. Dry-fit the board on the carrier. Use insulated edge clips with at least 5 mm clearance beneath the PCB. Do not drill the PCB. Check access to pads and room for cables. Fit the carrier to the four posts. Nothing should shift when tilted.

<details>
<summary>Fit checks before wiring</summary>

| Part | What to check |
|---|---|
| Cable glands | Use two M12 glands with nuts and one blanking plug, or three glands with an ONT. Hole centres are 21 mm apart and 52 mm above the outside base surface. The wall is 2 mm thick. Check that adjacent nuts fit and that each gland grips the cable jacket. |
| Mounts | The posts have Ø2.5 mm pilots. The lid and carrier have Ø3.5 mm clearance holes on 160 × 98 mm and 40 × 64 mm centres respectively. The latter pattern attaches the carrier to the case. PCB holes may differ. |
| Battery | Try an 82 × 82 × 82 mm dummy block on a 2 mm pad. This leaves 7.6 mm for straps and clearance below the lid. Route leads around the rear end of the divider without tension. The lid should sit flat without pressure. |

To change dimensions, run `python case.py` in a copy of `print`. It overwrites the four STLs and checks for interference with the base. The GLB and ZIP represent the original design.

</details>

## 3. Wiring and verification

![Adapter to IN, protected battery through FB, separate FR and FO outputs](assets/power.svg)

**Tools.** For the shell, use calipers, a screwdriver and a deburring tool. For electronics, use a multimeter, wire stripper, soldering station, heat shrink and appropriate crimpers. Have a workshop assemble and bench-test the electronics if inexperienced.

1. With all sources disconnected, label rear exits **IN / BE400 / ONT**. Use an input lead with a 5.5 × 2.5 mm socket. Check BE400 plug dimensions and polarity against the original adapter and use a lead rated at least 3 A. Blank the third hole until you have an ONT.
2. Have the technician verify ASC285 markings and solder the leads with the pack disconnected. Adapter input goes to IN±. Each load gets its own pair from OUT±. Fit FB near battery positive, FR and FO on the positive outputs. Select fuse currents and interrupt ratings based on wire size, startup current, BMS and board characteristics.
3. Test cable continuity and polarity. Connect the two protected battery leads to B± last. The [ASC285 instructions][ups] call for 20 AWG or thicker conductors. Match the wire size to fuse FB. Do not modify jumpers to speed up charging. Keep mains outside the enclosure.

## 4. Verifying five hours of runtime

**Start without the router.** Have the workshop verify charge current and termination, simulate low-voltage cutoff and check transfer transients with an oscilloscope. Measure voltage at the plugs. The project target is 11.7–12.3 V. If manufacturer limits are unknown or exceeded, keep the devices disconnected.

| Stage | Procedure and measurements |
|---|---|
| Load | Set an electronic load on FR to 12 W. Add 5 W on FO to simulate the ONT. Record minimum and maximum plug voltages during mains loss and recovery at different battery charge levels. |
| Temperature | With the lid closed at maximum expected load, test for one hour on battery and one hour on mains while charging. Log board and battery temperatures every 15 minutes. Stop for temperatures outside component limits, odour or unstable voltage. |
| Transfer | Only after passing the bench tests, connect the BE400. Cycle the adapter’s mains supply ten times. Verify that the router uptime counter never resets. |
| Runtime | Start fully charged. Keep the 5 W load on FO if simulating an ONT. Record average power, output Wh and recharge time. Aim for over five hours without a reboot. Repeat with the actual ONT once installed. |

**Power limit.** The diagram uses a 12 V, 0.5 A ONT as an example. Combined with the BE400’s 2.5 A rating, this reaches the board’s full 36 W maximum. Choose [V2](../v2/README.en.md) if peaks approach 36 W. This wiring does not support a 5 V or 9 V ONT.

<details>
<summary>Runtime assumptions</summary>

Assume 85% of nominal energy is usable. Battery draw equals combined load watts / 0.90 + 1 W. For 162 Wh and 17 W this gives 137.7 / 19.89 ≈ 6.9 hours. At 80% battery health this drops to 5.5 hours. Five hours at 17 W uses roughly 99 Wh. At 10.8 V and 0.5 A this takes about 18.4 hours to restore plus losses and taper.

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
