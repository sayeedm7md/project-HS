// Sizes that differ between designs. build.mjs sets DESIGN_KEY. Units mm and g.
const ALL = {
  C3: {key: 'C3', cr: 230, tp: .55, sparR: 6, sparEnd: 500, sparZ: -2.4, batt: 284, open: 0, servo: 620, shell: 434, wing: 321, tail: 264},
  // C4: wing outline in V-BAT proportions, body open behind station 765, duct carried by 8 tubes (flight_sim/c4_study.py)
  C4: {key: 'C4', cr: 150, tp: .48, sparR: 5, sparEnd: 300, sparZ: -1.5, batt: 308, open: 765, servo: 588, shell: 382, wing: 230, tail: 264},
  // C5: C4 with 4 flat bent arms in place of the tubes no tail fins, and legs on the duct spread to a 480 mm circle (flight_sim/c5_study.py)
  C5: {key: 'C5', cr: 150, tp: .48, sparR: 5, sparEnd: 300, sparZ: -1.5, batt: 265, fwd: 15, open: 765, servo: 588, shell: 382, wing: 230, tail: 206, arms: 71, foot: 240, legs: 151}};
export const G = ALL[DESIGN_KEY];
