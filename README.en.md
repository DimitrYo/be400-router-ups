# DC UPS for the TP-Link Archer BE400 (BE6500)

[Українська](README.md) · **English**

Three designs for **five hours without a reboot**. Start with [V3](v3/README.en.md) for the router alone. For a router and fibre terminal (ONT) with short charging windows, choose [V2](v2/README.en.md). [V1](v1/README.en.md) adds a path to PoE.

| [V3 · Printed case](v3/README.en.md) | [V2 · Stock enclosure](v2/README.en.md) | [V1 · Modular system](v1/README.en.md) |
|:---|:---|:---|
| [![V3](v3/assets/hero.png)](v3/README.en.md) | [![V2](v2/assets/compact.png)](v2/README.en.md) | [![V1](v1/assets/hero.png)](v1/README.en.md) |
| Parts from **₴2,375**. Up to 0.5 A charging. Requires voltage checks. | Parts from **₴4,100**. Wall enclosure with up to 5 A charging. | Parts from **₴8,369** before the outer cabinet. Up to 6 A charging and a PoE upgrade plan. |
| [Print and assemble →](v3/README.en.md) | [Commissioning sheet →](v2/CHECKLIST.en.md) | [Workshop guide →](v1/workshop.en.md) |

### Cost in Ukraine and estimated runtime

| Build with ONT lead | Parts | Delivery | Total | 12 W | 17 W |
| --- | ---: | ---: | ---: | ---: | ---: |
| [V3 · 10 Ah](v3/README.en.md) | ₴2,375 | ₴200 | **₴2,575** | 6.4 h | 4.6 h |
| [V3 · 15 Ah](v3/README.en.md) | ₴2,990 | ₴200 | **₴3,190** | 9.6 h | 6.9 h |
| [V2 · 10 Ah](v2/README.en.md) | ₴4,262 | ₴160 | **₴4,422** | 7.6 h | 5.5 h |
| [V2 · 15 Ah](v2/README.en.md) | ₴5,062 | ₴160 | **₴5,222** | 11.3 h | 8.1 h |
| [V1 · 20 Ah in one cabinet](v1/README.en.md) | ₴10,531–12,031 | ₴270 | **₴10,801–12,301** | 15.2 h | 10.9 h |

**₴3,000 limit.** V3 with 15 Ah leaves ₴10 for shipping. With the allowance above, it exceeds the budget by ₴190. The 10 Ah build fits, but falls short of five hours at 17 W.

12 W represents the router. 17 W includes a hypothetical 5 W ONT. All figures assume fresh batteries. The designs have yet to be tested. V3 assumes existing PETG and a quote for a protected pack. Network equipment and installation are extra. Have an electrician handle mains wiring in V1 and V2.

<details>
<summary>Delivery estimates and ready-made alternatives in Ukraine</summary>

On 12 December 2026, [Nova Poshta’s intercity branch rates](https://novaposhta.ua/send/from-branch/) were ₴90 up to 2 kg and ₴135 up to 10 kg per parcel. We rounded up for declared value. Confirm chargeable weight, battery acceptance and the final fee with each shop. We assume prepayment, local pickup of small parts and the steel case, and no extra packing or courier fees. Replace the allowance once per parcel. Free pickup of all items brings the total back to parts cost.

The following listings showed stock on the same date. Allow one parcel per offer. Check compatibility in the linked guide.

| In stock | Price | Delivery | Total | Compare |
| --- | ---: | ---: | ---: | ---: |
| [WGP UPS103C · 42-00317](https://ipstore.com.ua/mini-ups-wgp-ups103c-20000mah-5v-12v-dlya-routera) | ₴3,219 | ₴110 | ₴3,329 | [V3](v3/README.en.md#market) · Insufficient current for BE400 |
| [SEVEN UPS-7967M + 8 Ah](https://seven-systems.ua/systema-kontroliu-ta-upravlinnia-dostupom-skud-ua/bloky-zhyvlennia-ua/dzherela-bezperebiinoho-zhyvlennia-dbzh-bbzh-ta-akb/bespereboynoe-pitanie-ibp-v-metallicheskom-korpuse-12v-3a-s-akb-lifepo4-102-4-vtch) | ₴3,588 | ₴155 | ₴3,743 | [V2](v2/README.en.md#market) · ≈4.4 h at 17 W |
| [BattZone 36 W · 618045812](https://hard.rozetka.com.ua/ua/618045812/p618045812/) | ₴3,999 | ₴110 | ₴4,109 | [V3](v3/README.en.md#market) · One 12 V output |
| [EcoFlow RIVER 3 UPS](https://lifovolt.com/uk/product/zariadna-stantsiia-ecoflow-river-3-ups-245-vt-hod-300-vt-40525/) | ₴15,999 | ₴215 | ₴16,214 | [V1](v1/README.en.md#market) · Use original adapters |

</details>

[Rev A archive](archive/BE400-RevA.zip) · Earlier board design, separate from V1–V3.
