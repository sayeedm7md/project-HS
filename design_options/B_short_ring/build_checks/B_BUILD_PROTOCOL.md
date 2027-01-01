# Drone B build checks — protocol (2 January 2027)

Scope: unarmed university relay tailsitter, ground and structural checks only. No flight simulations, no seed allocation, no changes to shared design files. Work inside `B_program/build_checks/`.

## Rules (fixed before any run)
1. One gap at a time: leg structure first, then battery/ESC packaging, then balance reassessment.
2. State the pass rule, inputs, units, assumptions and source edition before each check.
3. A result lists PASS, FAIL or NOT RUN. NOT RUN is never counted as a pass.
4. Structural checks use two mesh densities and report convergence; hand calculation sanity check required for each case.
5. Mechanical parts must be orderable, buildable, or have a traced source; Iraq availability marked unverified unless shown.
6. Do not move any existing pass limit. Record disagreements between subagents.

## Stage 1: leg structure (complex, strong model)
- Two-mesh light-leg FEA in CalculiX/Gmsh (WSL): landing load case (1.5 m/s stopped in 30 mm, side factor 0.5), axial compression, vane load.
- Report buckling margin (limit 1.5), compression stress vs allowable, socket/clamp bearing, local buckling estimate.
- Use the Easy Composites CFT-WF-14-12-1 tube (64 GPa, maker's only value; also check 54.4 GPa lower bound).
- Do not claim convergence if residuals or mesh difference exceed project thresholds.

## Stage 2: battery and ESC packaging
- Choose real packs (Pichler C7384 dimensions recorded, verify seller page) and ESC (Lumenier Siege 100A board 39x20 mm, thickness unverified).
- Resolve the 37 mm axial overlap between rear pack and ESC board; find a buildable placement within the 82 mm body / 78 mm bore.
- Check radial clearance (bare corner 0.42 mm before tray/padding/tolerance), wiring, cooling, insertion path.
- Recompute mass, CG and balance margin after fit.

## Stage 3: balance reassessment
- Weigh real parts or use verified seller masses; reassess CG and 4% margin floor.
- Report spare above 4% and counts below 4% using archived CG offsets only as sensitivity, not as mission outcomes.

## Output
Write one file per stage in `B_program/build_checks/`, plain language, PASS/FAIL/NOT RUN per check.
