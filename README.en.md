# DC UPS for the TP-Link Archer BE400 (BE6500)

[Українська](README.md) · **English**

The goal is **five hours without a reboot**. At 12 W for the router and an assumed 5 W for a future fibre terminal (ONT), the UPS must deliver **85 Wh to the devices**. The battery needs extra capacity to cover losses.

## Why build your own?

**Start with a [ready-made UPS](#ready)** if the seller can confirm five hours at 17 W, sufficient current for both devices and seamless switchover. Check how long it takes to recharge while keeping both devices online.

**Build from modules** to choose the battery, charging speed and number of protected outputs. For example, the SEVEN kit gives an estimated 4.4 h at 17 W. [V2 with 10 Ah](v2/README.en.md) gives 5.5 h for ₴679 more including estimated delivery, before labour. [None of these builds needs a custom PCB](#rev-a).

| [V3 · Printed case](v3/README.en.md) | [V2 · Stock enclosure](v2/README.en.md) | [V1 · Modular system](v1/README.en.md) |
|:---|:---|:---|
| [![V3](v3/assets/hero.png)](v3/README.en.md) | [![V2](v2/assets/compact.png)](v2/README.en.md) | [![V1](v1/assets/hero.png)](v1/README.en.md) |
| **Budget build** · From ₴2,375 in parts. Check the output voltage. Slow 0.5 A charging. | **Router + ONT** · From ₴4,100 in parts. Up to 5 A charging for short windows between outages. | **Future PoE switch** · From ₴8,369 before the outer cabinet. Up to 6 A charging. |
| [Print and assemble →](v3/README.en.md) | [Commissioning sheet →](v2/CHECKLIST.en.md) | [Workshop guide →](v1/workshop.en.md) |

## Cost in Ukraine and estimated runtime

| Build with ONT lead | Parts | Delivery | Total | 12 W | 17 W |
| --- | ---: | ---: | ---: | :--- | ---: |
| [V3 · 10 Ah](v3/README.en.md) | ₴2,375 | ₴200 | **₴2,575** | 6.4 h | 4.6 h |
| [V3 · 15 Ah](v3/README.en.md) | ₴2,990 | ₴200 | **₴3,190** | 9.6 h | 6.9 h |
| [V2 · 10 Ah](v2/README.en.md) | ₴4,262 | ₴160 | **₴4,422** | 7.6 h | 5.5 h |
| [V2 · 15 Ah](v2/README.en.md) | ₴5,062 | ₴160 | **₴5,222** | 11.3 h | 8.1 h |
| [V1 · 20 Ah in one cabinet](v1/README.en.md) | ₴10,531–12,031 | ₴270 | **₴10,801–12,301** | 15.2 h | 10.9 h |

**₴3,000 limit.** V3 with 15 Ah leaves ₴10 for shipping. With the allowance above, it exceeds the budget by ₴190. The 10 Ah build fits, but falls short of five hours at 17 W.

These estimates assume fresh batteries. The designs have yet to be bench-tested. V3 assumes existing PETG and a quote for a protected pack. Network equipment and installation are extra. Have an electrician handle mains wiring in V1 and V2.

<a name="ready"></a>

## Ready-made alternatives in Ukraine

Sellers listed these products in stock on 12 December 2026. Prices include a separate allowance for one parcel. Follow the version links for compatibility checks.

| Model | Price | Delivery | Total | Fit for the BE400 |
| --- | ---: | ---: | ---: | :--- |
| [WGP UPS103C · 42-00317](https://ipstore.com.ua/mini-ups-wgp-ups103c-20000mah-5v-12v-dlya-routera) | ₴3,219 | ₴110 | ₴3,329 | [V3](v3/README.en.md#market) · 1 A per 12 V output. The BE400 is rated for 2.5 A |
| [SEVEN UPS-7967M + 8 Ah](https://seven-systems.ua/systema-kontroliu-ta-upravlinnia-dostupom-skud-ua/bloky-zhyvlennia-ua/dzherela-bezperebiinoho-zhyvlennia-dbzh-bbzh-ta-akb/bespereboynoe-pitanie-ibp-v-metallicheskom-korpuse-12v-3a-s-akb-lifepo4-102-4-vtch) | ₴3,588 | ₴155 | ₴3,743 | [V2](v2/README.en.md#market) · ≈4.4 h at 17 W |
| [BattZone 36 W · 618045812](https://hard.rozetka.com.ua/ua/618045812/p618045812/) | ₴3,999 | ₴110 | ₴4,109 | [V3](v3/README.en.md#market) · One 12 V output. Confirm sustained 3 A and runtime |
| [EcoFlow RIVER 3 UPS](https://lifovolt.com/uk/product/zariadna-stantsiia-ecoflow-river-3-ups-245-vt-hod-300-vt-40525/) | ₴15,999 | ₴215 | ₴16,214 | [V1](v1/README.en.md#market) · Use original adapters. Test low-load shutdown |

<details>
<summary>How we estimated delivery</summary>

On 12 December 2026, [Nova Poshta’s intercity branch rates](https://novaposhta.ua/send/from-branch/) were ₴90 up to 2 kg and ₴135 up to 10 kg per parcel. We rounded up for declared value. Confirm chargeable weight, battery acceptance and the final fee with each shop. We assume prepayment, local pickup of small parts and the steel case, and no extra packing or courier fees. Replace the allowance once per parcel. Free pickup of all items brings the total back to parts cost.

</details>

<a name="rev-a"></a>

## What is Rev A? Is a fully custom UPS worth it?

[Rev A](https://github.com/DimitrYo/be400-router-ups/blob/2d78bb085dd623b9a298d8e5e77ca813cfc24053/output/front.svg) is the first revision of a **12 V distribution board**. It routes regulated power to the router, ONT and external PoE switch, with an indicator for each branch. Separate modules handle charging, switchover, voltage regulation and PoE.

**For one BE400 and ONT, choose [V2](v2/README.en.md).** Designing the power electronics from scratch adds development and testing costs. The Rev A board alone adds no runtime or charging speed. It may be worth making for a batch of identical enclosures with fixed terminal and indicator positions.

The [archived budget](https://github.com/DimitrYo/be400-router-ups/blob/2d78bb085dd623b9a298d8e5e77ca813cfc24053/parts-UA.csv) allows **₴1,230.02** for the board and parts, including ₴650 for fabrication and a minimum order adjustment. **₴13,658.74** covers the whole 30 Ah system with a PoE switch, before delivery, tools and labour. The KiCad checks passed. The hardware remains untested.

[Download the Rev A design, parts list and test plan (ZIP)](archive/BE400-RevA.zip)
