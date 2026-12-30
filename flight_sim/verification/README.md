# Simulator checks

`nesc_checkcases.py` runs JSBSim 1.3.3 against NASA/TM-2015-218675 atmospheric check cases 1, 2, 3, 6 and 7. Download the case data from [nescacademy.nasa.gov/flightsim/2015](https://nescacademy.nasa.gov/flightsim/2015), unzip it into one folder, and pass that folder as the argument. Result: 27 of 27 comparisons pass (`nesc_results.csv`).

One finding: JSBSim's default rotational-rate integrator failed 3 comparisons on the undamped brick at a 0.001 s step (up to 0.044 deg/s, halving with the step). Integrator option 3 (Adams-Bashforth 2) brings the error to 0.00004 deg/s, so every aircraft run uses it. Set `ROT_INTEGRATOR=1` to reproduce the failure.

`trim_regression.py` compares the new force model with the published `lr1a1` trim points on the old inputs: 27 of 27 inside 0.5 deg and 1% thrust. This shows the two codes agree. It does not show that either matches a real aircraft.
