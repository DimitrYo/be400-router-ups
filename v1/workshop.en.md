[← V1 guide](README.en.md) · [Українська](workshop.md) · **English**

# V1 · Workshop brief

The [desktop enclosure](assets/inside.png) measures 680 × 300 × 200 mm in the design. First confirm that each unit can be connected and replaced independently. These are planning dimensions. No physical prototype has been tested.

## 1. Request a quote

| Assembly | Allow for | Dry-fit check |
|---|---|---|
| Chassis | Folded steel base with stiffening flanges, two sides, mounting back and four nonslip feet. For pricing, propose a 1.5 mm base and 1 mm shell | Have the fabricator confirm stiffness, support ratings, bend allowances and fasteners against the actual component weights |
| Front | Removable upper fascia, service-removable 680 × 84 mm lower rail, threaded inserts and screws, white and graphite powder coat | Removing the fascia leaves the 230 V cabinet closed. Removing the rail leaves the battery secure |
| Battery | Two side stops, padded retaining bar, insulated boots and covered FB holder | Remove the 181 × 77 × 167 mm battery including terminals without straining leads. Keep clamping loads off terminals |
| Two compartments | Guarded DIN enclosure, separate DC box, dividers, protected wire passages and a dedicated mains gland | Open the DC box and access each fuse and connector without exposing the mains section |
| Insert | Sheet polycarbonate, provisionally 2 mm, four M3 screws with washers and matching inserts. One socket, two uncut positions | Check thread engagement, washers, anti-rotation and tool access. Keep any conductive socket sleeve clear of the chassis |

These items detail the cabinet allowance in the [V1 budget](README.en.md). Ask for separate fabrication, finishing and installation charges. The base budget already includes the DIN and DC boxes.

**Ready-made wall cabinet.** The [VAGO ЩМП-60.60.20 steel cabinet](https://electrik.kiev.ua/uk/product/vago-12006620p) measures 600 × 600 × 200 mm with a mounting plate. Allow roughly ₴4,429 for the cabinet alone. Arrange the DIN and DC boxes side by side above a dedicated load-bearing battery shelf, with the ports in the fixed bottom wall. Check wall, fastener and shelf load ratings. This alternative has a separate cost and hole layout.

## 2. Fit the front panel

[A4 template at 1:1](assets/panel-fit.svg) · [STL mock-up](assets/insert-blank.stl) · [DXF blank](assets/insert-blank.dxf) · [DXF generator](panel.py)

1. Print the SVG on A4 at 100% with page fitting off. Check the 100 mm bar and 20 × 20 mm square with a ruler. Cut both rectangles from cardboard. The dashed line represents a trial opening in the rail behind the insert.
2. Measure from the top left as seen from the front. Locate the insert at **X 472, Y 11 mm** on the rail. The table uses local insert coordinates. Align the mock-ups and try the jack with its plug, wiring and nut fitted.

| Feature | X, mm | Y, mm | Detail |
|---|---:|---:|---|
| Mounting corners | 5 and 171 | 5 and 57 | Four Ø3.4 mm M3 clearance holes |
| ROUTER / ONT / AUX | 33 / 88 / 143 | 23 | 55 mm pitch. Start with ROUTER only |
| Label frame | 10 | 41 | Upper left corner of the 156 × 14 mm frame |
| Trial rail opening | 17 | 6 | 142 × 34 mm, R3. Confirm clearances for washers and insulation and check allowable deflection |

3. The STL includes only mounting holes. Print flat without supports at 0.2 mm layers. Use the print for a fit test. Agree on final material and thickness with the fabricator.
4. For a round cutout run `python panel.py trial.dxf --router 10` in the `v1` directory. **10 mm is an arbitrary example.** Substitute the actual panel cutout from the jack drawing. The 5.5 × 2.1 mm dimensions describe the mating plug. Add flats or keys in CAD. Optionally provide `--ont` and `--aux` with measured diameters.
5. Import the DXF in millimetres. Check the 176 × 62 mm overall size and 166 mm horizontal fixing pitch. DXF uses the lower left origin, so the port row lies at Y = 39 mm. The file describes only the insert. Test a sample hole in matching scrap before releasing the drawing.

## 3. Acceptance record

> [!WARNING]
> An electrician handles installation, [protective bonding verification](https://www.rittal.com/imf/none/3_8078/1301000_Protective_conductor_brochure_EN/) and load testing. For mechanical work, isolate mains, disconnect the battery, cover its terminals and remove electronics before drilling. Clear chips and burrs before assembly.

In the [DC diagram](assets/wiring.svg), FB protects the battery lead, FL the converter input, and FR and FO the individual output branches. Record each fuse series, current rating, DC voltage rating and interrupt rating. Check the [lithium battery fuse selection criteria](https://www.victronenergy.com/media/pg/The_Wiring_Unlimited_book/en/dc-wiring.html). Obtain the prospective battery fault current from the supplier before acceptance if unknown.

**Bench test before connecting the router.** Use a current-limited bench supply to test the DC/DC input at 11.2, 12, 12.8 and 14.4 V. Check polarity, ripple and transients at the far plug at startup and during load changes. Simulate low-voltage recovery on the bench to avoid deep discharge.

| Test | Acceptance check | Result |
|---|---|---|
| Before applying power | Electrician verifies bonding. Sockets isolated from the chassis, cable polarity identified, spare positions unwired | ___ |
| Electronic load | Target 11.7–12.3 V at the ROUTER plug at 0 / 1 / 2.5 A in both modes. With an ONT fitted repeat with an additional 0.5 A. Apply tighter device limits if specified | ___ V |
| Lead losses | Compare simultaneous readings at the regulator and far plug. The difference is the drop. At exactly 12 V output and 2.5 A the whole path to the plug has a budget of 0.30 V or 0.12 Ω | ___ V |
| Heat | Charge under load with the lid fitted. After one hour record ambient and maximum converter, holder and contact temperatures. Continue until stable within component ratings | ___ °C |
| Transfer and endurance | Ten transfers including partial charge, then at least five hours of normal operation from full. Zero reboots according to device uptime | ___ h / ___ Wh |
| Recovery | Automatic charging resumes. Record net battery charging current under load and refill time | ___ A / ___ h |

**Expansion margin.** Delivering 12 V × (2.5 + 0.5) A = 36 W at 11.2 V input and 90% efficiency requires about 3.6 A at the converter input. Adding the full 5 A switch load brings total output to 96 W and input to 9.5 A. This exceeds the provisional 5 A FL rating. The camera estimate used for runtime cannot establish a safe connector rating. Verify the entire branch including AUX before adding the switch or specify a dedicated lead.

Reassess ratings and protection before adding PoE. Mark AUX **12 V DC** only after the branch is tested. Until then, leave the position closed.
