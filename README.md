<img src="assets/icon.svg" width="56" height="56" alt="">

# TP-Link Archer BE400 (BE6500) DC UPS

Build the **router-only version first**. It uses a 20 Ah LiFePO₄ battery, a DC UPS with a 6 A charger, a 12 V regulator and two lever connectors. No custom PCB, soldered cell pack, PoE switch or firmware is required. Leave the spare ports empty until you know which optical network terminal (ONT) your provider supplies.

The goal is **at least five uninterrupted hours** with the router and a future basic ONT. This design has not been bench-tested. All runtimes and charging times are estimates.

| Stage | What changes | Estimated parts total | Estimated runtime |
|---|---|---:|---:|
| 1. Router only | BE400 drawing 12 W | ₴8,369 | 15.2 h |
| 2. Add an ONT | A 5 W terminal on its own fused lead | ₴8,531 | 10.9 h |
| 3. Optional PoE | One 8 W device and a powered switch | ₴10,764 | 6.5 h |

These totals cover the backup system and its leads. They exclude the router, ONT, PoE endpoint, delivery, tools and installer labour. The third stage assumes you retain the 20 Ah pack. [Check the upgrade limits](#poe-upgrade-plan) before spending money on PoE.

## Stage 1 shopping list

Ukrainian prices checked on 12 December 2026. The first three product pages showed stock. Small parts are budget allowances unless priced individually. Check delivery, order minimums and the items below before ordering.

| Part | Quantity | Line total |
|---|---:|---:|
| [BestEn DC UPS 12V 12A Smart, DEPS 289136](https://deps.ua/ua/katalog/power-systems-lightning-protection/48996.html) with selectable 2/4/6 A charging | 1 | ₴1,714.74 |
| [Ritar R-LFP12.8V20Ah, DEPS 282531](https://deps.ua/ua/katalog/accumulators-batteries/48270.html), 12.8 V, 256 Wh, integrated battery management system (BMS) | 1 | ₴3,837.98 |
| [8–40 V input to 12 V, 10 A buck-boost converter](https://prom.ua/ua/p2135651137-universalnyj-modul-preobrazovatelstabilizatorkonverter.html), subject to bench checks | 1 | ₴1,259.98 |
| [WAGO 221-415 five-port lever connectors](https://www.sferaline.ua/p/klema-5-kh-providna-kh-4mm-kv-z-natysknym-vazhelem-wago/), one per polarity | 2 | ₴63.70 |
| [Covered inline DC fuse holders](https://gs.kh.ua/trymach-zapobizhnyka-standart-vynosnoy-30a) | 3 | ₴186 |
| [DC fuses and spares](https://e-comps.com.ua/uk/zapobijniki-avtomobilni-standartni/littelfuse/) for battery, load and router branches | 1 set | ₴100 |
| [M5 rings](https://www.voron.ua/uk/catalog/044929--nakonechnik-rvl2-5-blue) and [insulated mating tabs](https://radiodetali.com.ua/ua/product/klemma-mdd2-250-63x08mm-65768) if required by the battery harness | 2 of each | ₴24 |
| [Red and black flexible copper wire](https://epicentrk.ua/ua/shop/kabel-i-provod/fs/material-zhyly-mid/marka-pv/), [terminations](https://www.sferaline.ua/c/nakonechnyky-vtulkovi-nshvi/), insulation and labels | 1 set | ₴300 |
| Router lead rated at least 3 A, matched to the original adapter | 1 | ₴80 |
| [DC junction box](https://tfx.com.ua/korobk-rozpodilchi/), [strain relief](https://tfx.com.ua/kabjelni-vvod-pg-mg-gjermovvod-saln-k/kabel-nyj-vvid-pg) and mounting hardware | 1 set | ₴203 |
| [Guarded DIN enclosure with rail](https://allo.ua/ua/raspredelitel-nye-schity-i-shkafy/obschee_kolichestvo_moduley-12_sht/), size chosen by installer | 1 | ₴600 |
| **Stage 1 total** | | **₴8,369.40** |

### Check compatibility first

- **Router.** [TP-Link specifies 12 V DC, 2.5 A](https://www.tp-link.com/de/home-networking/wifi-router/archer-be400/). Read the label on your unit and measure the original plug's outside diameter, centre pin, insertion length and polarity. [5.5 × 2.1 mm](https://voron.ua/uk/catalog/046310--shteker-pitaniya-5521mm-l14mm-metal-zhivlennyagtran) and [5.5 × 2.5 mm](https://www.voron.ua/uk/catalog/038966--shteker-pitaniya-5525mm-l14mm-hm-070-metal) are examples to compare. Fit and current ratings remain unverified. Keep the original adapter intact for fallback.
- **Battery and charger.** Check the label for 20 Ah and 256 Wh. One DEPS bullet incorrectly says 153.6 Wh. The [Ritar datasheet](https://deps.ua/downloads/Documentation/Ritar/R-LFP12.8V20Ah/Ritar_R-LFP12.8V20Ah_Datasheet_EN.pdf) gives 256 Wh, a 10 A recommended charge current, 14.6 V charging and an 11.2 V discharge endpoint. Confirm that this pack revision accepts the BestEn's **14.4 V** charging and standby behaviour. Confirm the supplied F2 harness can mate with insulated adapters to the M5 battery studs. If these checks fail, pause the purchase.
- **Regulator.** The BestEn output can reach 14.4 V and the battery can fall below 12 V. The converter must both step down and step up. Its 10 A rating leaves capacity for an upgrade. The generic listing does not establish continuous output, ripple or independent overvoltage protection. Require documented protection and verify the unit before using it. **Never connect the BE400 directly to BAT or LOAD.**

## Wiring and assembly

> [!WARNING]
> Have a qualified electrician install the 230 V supply in a suitable guarded DIN enclosure with isolation, protection and earthing as required. The diagram covers the DC side only. Isolate AC and disconnect the battery before modifying any wiring. The battery remains live during a blackout.

```text
Ritar 20 Ah                       BestEn 12 A Smart
  +  -------- FB 10 A ----------- BAT+     LOAD+ ---- FL 5 A ---- regulator IN+
  -  --------------------------- BAT-     LOAD- ---------------- regulator IN-

Regulator OUT+ 12 V ---- [WAGO A  +12 V] ---- FR 3 A ---- router positive
Regulator OUT-      ---- [WAGO B  return] --------------- router negative

Stage 2 only
WAGO A spare port --------------------------- FO 1 A ---- ONT positive
WAGO B spare port --------------------------------------- ONT negative
```

The BAT pair carries current in both directions during charging and backup. **Each [WAGO connector](https://www.wago.com/global/installation-terminal-blocks-and-connectors/splicing-connector-with-levers/p/221-415) joins all its ports together.** Keep positive and return in separate connectors. Label the two bodies before inserting any conductor. Each output has its own positive fuse. Leave unused ports closed with no exposed wires.

1. **Prepare the enclosure.** Secure the battery separately and cover its terminals. Provide ventilation for the regulator and UPS. Keep DC wiring physically separate from mains. Use short flexible copper pairs, preferably under 0.5 m one way. Start with 2.5 mm² for the battery and supply and 1.5 mm² for the device leads. Check cable ratings, termination sizes and voltage drop.
2. **Have the installer prepare protection.** FB, FL, FR and FO are preliminary fuse selections. Fit FB as close to battery positive as practical, FL at LOAD+, and branch fuses at WAGO A. Verify DC voltage and interrupt ratings against available fault current, cable size, inrush and converter current limiting. The generic holders need verification too. See [battery fuse placement guidance](https://www.victronenergy.com/media/pg/Lithium_SuperPack_NG/en/installation.html). Do not increase a fuse rating to solve a trip.
3. **Prepare the DC leads with all sources isolated.** Leave fuses out. With the cables disconnected from the modules, test each conductor for continuity and check for shorts between positive and return. Connect the regulator's input pair to the protected LOAD output and its output pair to A and B. Run the router lead through FR as drawn. Do not bridge converter input and output returns unless the manufacturer specifies it.
4. **Commission the supply.** Keep the router disconnected. Have the installer check polarity, fit the verified fuses and follow the manufacturer's connection sequence for the battery and mains. Confirm the LiFePO₄ setting, 14.4 V and 6 A before charging. The 12 A designation is the supply rating. Maximum selectable battery charge current is 6 A. Never charge below 0 °C.
5. **Test with a dummy load first.** Follow the checks below. Only connect the router after voltage, polarity and transfer tests pass. Disconnect the original adapter before connecting the UPS lead. To revert, remove the UPS lead before reconnecting the original adapter.

## Commissioning checklist

Use a multimeter, a DC watt-hour meter and a suitable electronic load. Have the installer use a current-limited bench supply and oscilloscope for regulator and transient tests. The voltage range below is a conservative project target. Respect tighter equipment limits.

- [ ] **Regulation.** Test the converter separately at 11.2, 12.0, 12.8 and 14.4 V input. Check startup, ripple and load steps up to 2.5 A at the router plug. Target 11.7–12.3 V with correct polarity. Reject any dropout, unsafe spikes or excessive heat.
- [ ] **Temperature.** Run a one-hour dummy-load test with the enclosure in its installed position. Inspect the regulator, connectors, fuses and leads against their temperature ratings.
- [ ] **Switchover.** Cycle AC off and on ten times using the enclosed supply's normal isolation control. Test once with a partly discharged pack. Verify uninterrupted output, then repeat with the router. Check uptime and continuous pings to the local gateway. Do not assume a specific changeover time.
- [ ] **Endurance.** Start full, run normal network traffic and log battery Wh and uptime for six hours. Simulate the future ONT with a separately fused 5 W load, about 0.42 A at 12 V. Pass only after five hours with no resets. Internet service also depends on the provider's upstream backup.
- [ ] **Recovery.** Restore mains, verify automatic recovery and measure actual net battery current and time to refill while the router runs. Test low-voltage recovery with the installer's simulator or the manufacturer's procedure. Avoid intentionally deep-discharging the battery.

| Test record | Measured value |
|---|---|
| Plug dimensions, polarity, minimum and maximum voltage | |
| Uptime after ten transfer cycles | |
| Battery Wh after five hours and observed resets | |
| Highest temperature and location | |
| Net charge current and time to restore the used energy | |

## Stage 2 · Add the ONT

Wait for the ISP's actual device. For a **12 V, 0.5 A** optical terminal, budget ₴62 for a holder, ₴20 for its 1 A fuse and ₴80 for a matching lead. With both sources isolated, connect the optional FO branch in the diagram. Verify voltage and plug polarity before connection. Connect ONT Ethernet directly to the Archer WAN port and repeat the tests.

If the terminal needs 5 V or 9 V, give it its own correctly rated regulator. For a larger 12 V terminal, recalculate fuse, leads and load before adding it. Never assume the ONT and router use the same connector.

## Runtime and recharge

[TP-Link reports 9.1 W at idle](https://www.tp-link.com/us/landing/tp-link-sne-energy-information-2025/). The model assumes 12 W in normal use and reserves capacity for higher consumption. The router adapter's 30 W rating is a sizing limit.

```text
Usable energy    = 12.8 V × 20 Ah × 85% = 217.6 Wh when new
Switch input W   = 0 without PoE, otherwise 3 W + endpoint W / 0.85
Battery draw     = (router W + ONT W + optional switch input W) / 0.90 + 1 W
Estimated hours  = usable energy / battery draw
```

The 85% usable fraction, 90% conversion efficiency and 1 W UPS overhead are assumptions. The router and basic ONT together draw an estimated 19.9 W from the battery. A five-hour outage consumes about 99 Wh. At a measured 6 A net charge current, replacing that energy takes about **1.3 hours of bulk charging**, plus losses and taper. Charging from 20% to 90% needs at least 2.3 hours at 6 A versus 7 hours at 2 A.

For five hours, keep average battery-side power below **43.5 W** with a new pack or **34.8 W** at 80% battery health. Measure in the battery lead while mains is off. A USB disk or busy Wi-Fi can materially change the result.

## PoE upgrade plan

**Decide after measuring the installed system.** Keep the battery, UPS, regulator and both connectors if they pass the new load tests. The first decision is the endpoint's required PoE standard, peak watts and data rate.

1. **Choose the switch.** For one small 8 W camera, the [SEVEN PS204D-12V](https://seven-systems.ua/merezheve-obladnannia-ta-poe-ua/oblachno-upravlyaemyy-6-portovyy-poe-kommutator-seven-ps204d-12v-cloud-poe-4-up-2) was listed at ₴1,871. It provides active IEEE 802.3af/at power. Its detailed specs list **100 Mb/s** on both uplinks and powered ports. For a fast access point, choose a DC-powered active injector or switch with the required gigabit or 2.5 Gb/s speed instead. An AC-only injector cannot use this 12 V rail.
2. **Check power before adding a branch.** SEVEN calls for a 12 V, 5 A supply. Have the installer verify the regulator at low battery voltage, simultaneous charging, the combined load, FL protection, connector ratings and startup current. The original 5 A input fuse was sized for the first stages. Redesign that branch if needed. Do not assume the full switch PoE budget is available.
3. **Connect only after isolation.** Run a new fused pair from A and B to the switch's 12 V DC input. A preliminary 5 A branch fuse and a lead rated at least 5 A need confirmation. Connect a router LAN port to the switch's unpowered uplink, then a powered port to the compatible endpoint. Keep the ONT on WAN. Never apply passive PoE to the Archer.
4. **Retest under maximum expected activity.** Include camera night lighting or busy access-point traffic. Repeat the outage, thermal and recharge tests. Record battery Wh and verify that the PoE link survives each transition.

Allow **₴2,233 extra** for the SEVEN switch, ₴62 holder, ₴40 fuses, ₴130 lead and ₴130 short copper [patch cables](https://net-server.com.ua/patch-kordy-utp/). Reuse suitable cables. Extra wiring changes or long runs cost more.

| Combined loads with PoE | Battery draw | 20 Ah new | 30 Ah new |
|---|---:|---:|---:|
| 12 W router + 5 W ONT + 8 W endpoint | 33.7 W | 6.5 h | 9.7 h |
| 17 W router + 6 W ONT + 12 W endpoint | 45.6 W | 4.8 h | 7.2 h |

These estimates include 3 W switch overhead and 85% PoE efficiency. At 80% battery health the lighter case gives just 5.2 hours on 20 Ah. If peak use is sustained or the five-hour test fails, consider the [Ritar 30 Ah pack](https://mar.net.ua/ua/p2613172648-lifepo4-akkumulyator-ritar.html) at ₴5,572 and [M6 rings](https://voron.ua/catalog/023406--nakonechnik_rv2-6). Check the case, protection and charging profile again. Replace the pack. Do not parallel different capacities. The upgrade costs about ₴5,584 if you already bought the 20 Ah battery. For a new build the price difference between the packs is about ₴1,734.

## Ukrainian DIY references

- [Іван RIO, wiring overview at 02:05](https://www.youtube.com/watch?v=M09RYO-aPhc&t=125s) and [one-hour heat check](https://www.youtube.com/watch?v=M09RYO-aPhc&t=830s). The compact layout and temperature check are useful. The listed 15 W module is undersized for the BE400's full rating.
- [Іван RIO, charger selection](https://www.youtube.com/watch?v=WIUUhlpKOao&t=114s) and [LiFePO₄ compatibility](https://www.youtube.com/watch?v=KHaZNwg57pw&t=185s). This build uses a complete protected pack and a dedicated lithium charge setting.
- [Галік Продакшин, USB boost approach](https://www.youtube.com/watch?v=DVpP-Chsml0). A reference for small loads. Check power limits before reusing USB hardware.

The reference notes use public descriptions, parts lists and chapters. The runtime figures above come from the stated model and still require testing.
