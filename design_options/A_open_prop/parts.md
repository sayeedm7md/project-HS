# Design A parts and assumptions

These are simulation inputs. The classifications distinguish a listing, a proposed fabrication and a guess. They do not qualify a part for flight. The mass position, inertia approximation and envelope inputs for every run are in the four A11 JSON files. The model measures axial stations from the nose. The wing shifts remain 20 mm with fins and 35 mm without.

## Listed components

| Part | Model input | Evidence and Iraq check |
|---|---|---|
| Two Pichler C7384 packs | 635 g each with cables, 139 × 47 × 48 mm each. Two 4S 7.5 Ah 14.8 V packs in series give 222 Wh. | Seller found in the [RC-Race-Shop listing](https://www.rc-race-shop.de/pichler/c7384-lipo-148v-7500-hardcase) via its indexed specifications. The direct page did not load. Iraq was absent from the [delivery table](https://www.rc-race-shop.de/versand-und-zahlung/). No verified transport route for these LiPos. |
| Hobbywing FlyFun 110A HV SBEC V5, 30201700 | 180 g, 92.7 × 45.6 × 27 mm, 6–14S, 110 A continuous, 6 V selected for servos | [Supplier table](https://www.hobbywingdirect.com/products/flyfun-v5-hv-esc?variant=18669856915571), [shipping policy](https://www.hobbywingdirect.com/pages/shipping-free-shipping). Iraq delivery unconfirmed. Wiring, cooling and combined servo current still need checks. |
| EMAX ECO II 3220 700KV and HQ 11 × 4.5 three-blade | Retained the prescribed 175 g motor guess and 21 g propeller allowance. Use 82.8 A motor peak as the lower current limit. | The [maker](https://emaxmodel.com/motor-detail-dark.html?motor=eco-ii-3220) now lists 171 g including wire and gives a 31.28 V, 81.52 A maximum test row for this prop. The motor allowance is 4 g higher. The propeller is identified by the bench data, with no separate procurement verified. [Shipping terms](https://shop.emaxmodel.com/pages/shipping-policy) give no confirmed Iraq route. |
| Four KST X08 V6 | 35.6 g total. Each servo has a 23.5 × 8 × 16.8 mm body and a 29.5 × 8 × 25 mm maximum envelope. At 6 V the listed stall torque is 2.2 kgf cm and speed is 0.15 s per 60°. | [Seller table](https://www.hyperflight.co.uk/products.asp?code=KST-X08&name=kst-x08-v6-servo-2-8kg-cm-0-09s-8-9g-8mm). [Worldwide shipping](https://www.hyperflight.co.uk/) advertised. No Iraq-specific delivery confirmed. |

## Buildable proposals and guesses

| Group | Grams | Status |
|---|---:|---|
| Four independent cage arms, joints included | 90 | Buildable concept, guessed. 10/8 mm carbon tubes, 324.5 mm each, about 59 g bare at 1,600 kg/m³. Remaining allowance for joints. |
| Cross and pivot mounts | 20 | Buildable concept, guessed. 4/3 mm tubes. [Carbon stock](https://www.hyperflight.co.uk/products.asp?cat=Materials&subcat=Carbon+Tube) is a category reference only. |
| Four foam/balsa panels, shafts and horns | 25 | Buildable concept, guessed. [Wire stock](https://www.hyperflight.co.uk/products.asp?cat=Materials&subcat=Piano+and+SS+Wire) referenced in [vane research](research/VANES.md). |
| Saddles or tray | 20 | Buildable printed mounts, guessed. The tray allocation ends at a geometry failure. |
| Rods, leads and fasteners | 12 or 26 | Guessed, short or guided respectively. No qualifying guided route. |
| Legs, cables, sleeves, foot pads and attachments | 197.51 | Original four-leg budget. Fabrication concept only. Cable capacity, tube properties and fitting weights guessed. No verified socket or cable anchor design. |
| Shell, wing, optional fins | 398.99 + 230.30 + 80 or 0 | Buildable concepts. Retained model estimates. Fin interference and construction details remain open. |
| Aileron servos and links, wiring, flight controller/GNSS/radio, payload | 40 + 120 + 150 + 100 | Guessed allowances, no qualified devices. |
| Extra motor mount, wire cover, rails/straps, arming plug and arming cable | 37.3 + 12.4 + 17.6 + 10.9 + 70 | Original MISSING list retained. First three are fabrication concepts. Plug and cable are guessed allowances. |

The quoted 95–130 g budget covers the cross assembly including servos and excludes the separate 90 g arms. The two assemblies total 112.6 and 126.6 g before arms. All allowances above lack verified local availability or shipping to Iraq. No seller was contacted. No purchase was made. Thermal margins, pack resistance, leads, propeller flex, fastener retention, backlash and fabrication tolerances beyond the stated allowances are unverified.
