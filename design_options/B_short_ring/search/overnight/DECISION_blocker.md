# Eligibility blocker: Claude Opus alone, 1 Jan 2027, before any confirmation seed. No pass limit moved.
GPT Astra hit its usage limit, so this decision is Opus alone (WORKING_RULES 16/19). Everything below is a DESIGN ASSUMPTION (declared, not built).

## Declared linkage (all candidates; replaces the x1.3 0.25-chord hypothesis)
- 8 vane panels, 1 Tower Pro MG90S per panel (the model's mixer sets each panel on its own, so none share a servo). 8 x 13.4 g = 107 g of the model's 120 g allowance.
- Hinge (radial shaft) at 0.40 local chord. Mounted on a hub spider behind the ring exit, so no ring cutouts are needed (assumption).
- Pushrod: servo arm 10 mm, vane horn 15 mm (ratio 0.667), efficiency 0.8 (guessed). Vane +/-15 deg needs +/-22.5 deg at the servo.
  Linkage mass 8 x 1.5 g = 12 g (guessed; 12.8 g left in the allowance). Rating: MG90S 1.8 kg.cm at 4.8 V = 0.1765 N.m (seller, lower voltage).
- Tapered planform, 3 mm thick, keeping the model's vane area. Chord rises from 57 mm at r = 28 mm to full chord at r = 44-46 mm.
  x1.3: outer chord 96.2 mm, area x1.300. x1.4: outer chord 105.4 mm, area x1.404.
  Area centroid radius 75.5 / 76.1 mm vs the model's 74.0 mm (about +2% roll arm); this is inside the +/-20% aero range the random missions cover.

## Full-travel clearance (box-model neighbours at 45 deg, 2 mm strips, same-radius and cross-radius strips)
- Check: each neighbour pair over 21 x 21 independent angles across +/-15 deg (= travel 1.0). This covers every mixer command
  and a single servo stuck hard over. The required gap is >= 2 mm, as in clearance_b.py.
- x1.3: worst gap 2.03 mm, tip bound 121.1 mm vs bore 129 mm. PASS. x1.4: worst gap 2.04 mm, tip bound 121.3 mm. PASS.
- Constant-chord panels at 0.25 chord fail: the root may be only 46 mm. That is why the hinge is 0.40 chord and the planform is tapered.
- Script: %TEMP%\opencode\blocker\clr2.py (run once, no flight simulation).

## Hinge torque (frozen lift per panel = vane_cap/4, pressure centre 0.25 chord, arm 0.15 x outer chord, the largest chord)
- x1.3: 3.86 N x 14.4 mm = 0.0556 N.m; at the servo 0.0556 x 0.667 / 0.8 = 0.0463 N.m; margin 3.81 (need >= 2). PASS.
- x1.4: 4.16 N x 15.8 mm = 0.0657 N.m; at the servo 0.0548 N.m; margin 3.22. PASS.
- Direct drive (1:1, efficiency 0.9) would give margins of 2.86 and 2.42, so the result does not hang on the assumed ratio.
  If the pressure centre moves to 0.5 chord near stall, the arm is 0.10 chord, which is smaller. Fatigue, heating and servo speed under load are NOT RUN.
  (Stress case vane lag x2 already covers slower servos.)

## ESC installed mass (Lumenier Siege 100A 3-8S)
- Seller and maker pages were not reachable tonight (rate limit, connection closed, Cloudflare challenge). No seller mass is claimed.
- Freeze the existing 100 g allowance as a GUESSED UPPER BOUND. A 39 x 20 mm board would have to be a 14 mm thick solid copper block to weigh 100 g.
  A lighter real ESC moves the CG forward by at most (100-10) g x 0.134 m / 3.70 kg = 3.3 mm. That is inside the +/-10 mm CG stress and random range, and lower mass only helps F1/F2.
  Evidence label: guessed bound. Weigh the ESC on arrival; if it weighs more than 100 g, every gate is rerun.

## Effect
- The linkage and ESC blockers are resolved by declaration for v13_a30_w0, v13_a30_w30 and x1.4 (the _loss3 variants too). Baseline is the comparator only and needs no eligibility.
- freeze_b.py/frozen.json must record these numbers, with the status "design assumption", before confirmation. No limit, gain, seed or candidate changed.
