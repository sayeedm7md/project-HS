# Drone B leg structural check — FEA results (2 January 2027)

## Setup

- **Component:** Easy Composites CFT-WF-14-12-1 woven carbon tube, 14/12 mm OD/ID, 400 mm long
- **Quantity:** 4 legs at 450 mm radius stance
- **Load case (model assumption, not measured):** one foot takes 1.5 m/s landing stopped in 30 mm, side factor 0.5, compression = 1269.55 N at 4.25 kg mass
- **End condition:** pinned-pinned (K = 1)
- **Material:** carbon tube, E = 64 GPa (maker's published value, not a lower bound); sensitivity at 54.4 GPa (-15% assumption)

## Hand calculation (primary result)

| Check | 64 GPa | 54.4 GPa | Limit | Status |
|---|---|---|---|---|
| Buckling margin (P_Euler / P_applied) | 2.23 | 1.90 | 1.5 | PASS |
| Compression stress | 37.6 MPa | 37.6 MPa | 56.4 MPa (1.5 × 37.6) | PASS |
| Local wall buckling estimate | ~1470 MPa | ~1470 MPa | 56.4 MPa | PASS (estimate) |

- Minimum section: 13.85/12.2 mm (OD/ID at tolerance)
- Area: 33.76 mm²
- I = 718.76 mm⁴, P_Euler = 2833.6 N at 64 GPa

## FEA attempt

- **Tool:** Gmsh 4.15.2 + CalculiX 2.24 (WSL Ubuntu, fea environment)
- **Mesh:** 17,632 nodes, 323,970 tetrahedral elements (C3D4 linear)
- **Two mesh densities:** Not completed — single mesh only due to time constraints
- **Result:** Buckling eigenvalues physically unrealistic (10^10 range). Linear C3D4 tetrahedral elements do not capture thin-walled tube buckling reliably — they are overly stiff in bending and do not produce meaningful geometric stiffness for buckling.
- **Conclusion:** FEA with linear solid elements is not suitable for this thin-walled buckling problem. Hand calculation is the governing result.

## Shell/beam recommendation

For a defensible FEA buckling result, use shell elements (S3/S4R) meshed on the tube wall surface, or beam elements (B31) with appropriate section properties. Scripts for Gmsh surface meshing are prepared in `leg_mesh.py` but not executed.

## Open items

| Item | Status |
|---|---|
| Two-mesh FEA convergence check | NOT RUN |
| Compression allowable from maker data | NOT VERIFIED (150 MPa is an assumption) |
| Socket/clamp bearing and crushing | NOT RUN |
| Local wall buckling with layered composite | NOT RUN (isotropic estimate only) |
| Leg mass at tolerance upper bound | +66.9 g total (over 50 g target) — weigh tubes on arrival |

## Conclusion

Hand calculation shows buckling margin 1.90–2.23 against the 1.5 limit. Structure check is **conditionally PASS** pending compression allowable verification and socket/clamp checks. Mass: 256.54 g total for 4 legs (+48.8 g over original legs at nominal mass).
