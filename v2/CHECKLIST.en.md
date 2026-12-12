[← V2 guide](README.en.md) · [Українська](CHECKLIST.md) · **English**

# V2 · Installation and test sheet

Share this page with the supplier before ordering. Keep the completed record and photos of the unit’s markings. The enclosure contains 230 V terminals. Leave internal work and electrical tests to a qualified installer. Isolate mains and disconnect the battery before making changes.

## 1. Agree on the build

| Check | Include in the order |
|---|---|
| Plastic [DE1260][de] | Revision, usable battery bay dimensions, output voltage on mains and battery, available output power during charging |
| [10 Ah][ten] or [15 Ah][fifteen] | One protected LiFePO₄ pack with BMS, 151 × 65 × 94 mm. Confirm terminal type, insulating boots and battery restraint |
| P1 · [BE400][router] | 12 V, up to 2.5 A. Lead and plug rated at least 3 A. Length ___ m, outer diameter × bore ___ × ___ mm, insertion length ___ mm, centre polarity ___ |
| P2 · ONT | Model ___, original adapter output ___ V / ___ A, plug ___, polarity ___, lead ___ m. If the model is unknown, leave a blanked cable entry for later |
| Protection and mounting | Check whether the quote includes battery protection, F1, F2, holders, cable glands, mains cord, battery restraint, wall fittings and assembly. Request a total including labour |

**Clearance.** The DE1260 measures 80 mm deep externally. Subtract the 65 mm battery thickness and only 15 mm remains **including the walls, ribs and lid**. Request photos of a dry fit with leads and insulated terminals, plus the lid closed. Check that wires clear the cover, vents remain free and the battery is held independently of the cover. Confirm any modifications with the enclosure manufacturer.

**Power.** A 2.5 A router and a typical 0.5 A ONT together require up to 3 A or 36 W. At 12 V the 60 W rating corresponds to 5 A of output. The separate 5 A charge rating applies to the battery. Ask the supplier to measure actual charging current under load. The battery maker recommends 2–5 A for 10 Ah and 3–7 A for 15 Ah. Maximum charging voltage for both is 14.6 V. Confirm the charging profile and standby behaviour with the supplier.

## 2. Select cables and protection

![Two pairs from the regulated 12 V output with F1 and F2 fuses and test points at plugs P1 and P2](assets/dc.svg)

F1 and F2 protect the positive leads at their source. Both negative wires return to the output negative. Use suitable distribution terminals. Put multiple conductors under one clamp only where the manufacturer permits it. Review [DC protection selection][dc]. Account for the lowest current rating in the branch, startup current, UPS current limiting, DC voltage rating and fuse interrupt capacity. F1 and F2 are position identifiers. Have the installer choose ratings and check the battery circuit protection separately.

**Example for P1.** Voltage drop through both conductors at 20 °C and 2.5 A, excluding connectors and fuse. Distances are one way from the enclosure to the device.

| Flexible copper pair | 0.5 m | 1 m | 2 m |
|---|---:|---:|---:|
| 2 × 0.75 mm² | 0.065 V | 0.130 V | 0.260 V |
| 2 × 1.0 mm² | 0.049 V | 0.098 V | 0.195 V |
| 2 × 1.5 mm² | 0.033 V | 0.067 V | 0.133 V |

Based on the [Eland conductor resistance table, p. 2][cable]. Drop in volts = 2 × one-way metres × amps × resistance in Ω/km / 1000. For P2 at 0.5 A, divide the drops by five.

For up to one metre, try fitting a 2 × 0.75 mm² pair. At two metres and 12.00 V at the supply, that cable leaves 11.74 V before contact losses. Shorten the run or check if the plug accepts larger conductors. Make the final choice based on loaded plug voltage, temperature and cable and connector ratings.

## 3. Accept the completed unit

**Run two distinct tests.** Use a brief 36 W check to assess P1 and P2 together. Run the five-hour test at the actual working load. At a continuous 36 W, the model predicts 2.7 hours for 10 Ah and 3.9 hours for 15 Ah.

1. **Workshop.** Check polarity at each plug before attaching devices. Use electronic loads to test P1 up to 2.5 A, P2 up to 0.5 A for a compatible ONT, then both together. Repeat on mains, on a partly discharged battery and after restoring power. The project target at the plug is 11.7–12.3 V. Observe tighter manufacturer limits where applicable. Check transients with an oscilloscope. Do not connect devices if polarity or voltage is wrong.
2. **Thermal test.** Run under load while charging for an hour with the cover closed. The installer should compare enclosure, fuse holder, terminal and plug temperatures with their ratings. Stop if there is unusual odour, deformation or overheating.
3. **At home.** Connect a laptop by Ethernet. On Windows use `ipconfig` to find the default gateway and run `ping -t GATEWAY_ADDRESS` with that address. Cycle mains ten times using the normal external switch. Check router uptime and ONT status after each cycle. End ping with Ctrl+C.
4. **Endurance.** Start full. Until the ONT arrives the installer can simulate 5 W with a separate 0.42 A load at 12 V. Require five hours of typical traffic with no reboots. Check automatic charging on mains return. If gateway pings stay stable but internet access drops, check the ONT and provider separately.

**Measure the load.** Have the installer fit a correctly rated DC energy meter in each 12 V branch, preserving polarity. Add the Wh recorded on both branches over the same interval and divide by elapsed hours. For example, 6 and 2.5 Wh in 30 minutes give (6 + 2.5) / 0.5 = 17 W. A mains meter includes UPS losses and charging energy, so leave that reading out of the device load calculation.

| Test record | Result |
|---|---|
| Date, battery, ONT fitted / simulated / absent | |
| Time interval, Wh on P1 / P2, combined average watts | |
| F1 / F2 / battery protection, type and rating | |
| P1 polarity and min / max voltage on mains and battery | |
| P2 polarity and min / max voltage on mains and battery | |
| Peak temperature and location | |
| Reboots during ten cycles / hours off-grid / interruptions | |
| Charge current under load and refill time | |

**Accept the build** once it passes voltage, temperature and transfer checks, runs five hours without rebooting, and resumes charging automatically. The result applies only to the tested configuration. Repeat the test when the actual ONT arrives.

<a name="metal"></a>

## Metal enclosure option

The [Trinix PSU-1210LED(M)][trinix] needs a different layout. Its [manual, pp. 2–4][manual] specifies 14.4 V on mains in LiFePO₄ mode, and battery voltage during outages. Connect F1 and F2 **after** a verified 12 V buck-boost regulator. Have the installer check its input protection separately.

- Allow ₴2,768 for the UPS, ₴1,960 for the 10 Ah pack, ₴819 for the regulator and roughly ₴450 for mounting and electrical supplies. Total about ₴6,000 before installation and delivery.
- The 2 A charger is at the low end of the 10 Ah pack’s recommendation. Charging from 20% to 90% takes at least 3 h 30 min at this current. The 15 Ah pack lists 3–7 A. Confirm compatibility at 2 A before ordering.
- Make cardboard mock-ups of the 151 × 65 × 94 mm pack and [74 × 74 × 32 mm converter][reg]. Their combined thickness of 97 mm exceeds the 90 mm external depth. Check separate mounting space, cable clearance and airflow. Keep the converter off the battery.
- Agree on the layout with the supplier. Have the electrician check [protective bonding][pe], edge and entry protection, and repeat the load tests. Choose a different enclosure if clearance is insufficient.

[de]: https://digitalenergy.com.ua/produktsiia/bbzh/bbzh-de1260
[ten]: https://digitalenergy.com.ua/produktsiia/akumuliatory-lifepo4/akumuliator-lifepo4-12v-10ah
[fifteen]: https://digitalenergy.com.ua/produktsiia/akumuliatory-lifepo4/akumuliator-lifepo4-12v-15ah
[router]: https://www.tp-link.com/de/home-networking/wifi-router/archer-be400/
[dc]: https://www.victronenergy.com/media/pg/The_Wiring_Unlimited_book/en/dc-wiring.html
[cable]: https://www.elandcables.com/eland/media/assets/product-pdf/318-y-h05vv-f-bs-en-50525-2-11-flexible-cable.pdf#page=2
[trinix]: https://trinix.ua/product/dzherelo-bezperebijnogo-zhyvlennya-trinix-psu-1210ledm-lifepo4/
[manual]: https://trinix.ua/wp-content/uploads/psu1210_led_m_manual_ua.pdf
[reg]: https://koo.od.ua/stabilizator-napruhy-dc-dc-8-40v-12v-5a-ip66-74kh74kh32-mm/
[pe]: https://www.rittal.com/imf/none/3_8078/1301000_Protective_conductor_brochure_EN/
