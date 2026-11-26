# Report outline (draft, not approved by the supervisor)

Working title: *Design and Simulation of a V-BAT-Inspired Tailsitter VTOL UAV
with a Wireless Relay Payload, Matched to a 3D-Printed Prototype*

Scope rule (supervisor advice): the design and simulation must match the
3D-printed prototype. Everything is reverse-engineered from public
information only; no proprietary Shield AI data is used or claimed.

1. **Introduction**: motivation, tailsitter VTOL concept, relay mission, objectives, scope limits.
2. **Literature and public-source review**: tailsitter configurations, ducted rotors and vane control,
   relay UAVs. Every claim about MQ-35 V-BAT cites a public source in `source_log.md`.
3. **Requirements**: requirement table generated from `config/params.yaml`, each value tagged
   illustrative / measured / approved.
4. **Configuration selection**: tailsitter with one tail-mounted pusher ducted fan and exit
   vanes (2026-11-26, supervisor confirmation pending); duct vs open propeller as a
   sensitivity check; decision record.
5. **Conceptual sizing**: mass build-up, momentum-theory hover power, drag polar, endurance
   (`sizing/`). Assumptions and their sensitivity.
6. **Prototype CAD and fabrication**: parametric model (`cad/`), print constraints, measured
   mass and CG of the printed parts (replaces illustrative values).
7. **Dynamics and control**: hover pitch model, vane authority, PID baseline (`sim/`), cases:
   hover disturbance, transition (future), payload/CG change. Metrics: settling time,
   overshoot, RMS error, actuator saturation.
8. **Relay payload integration**: ICD with the evening team, link budget (`relay/`), mass,
   power and mounting constraints.
9. **Experiments on the prototype**: test plan, setup, results, comparison with simulation.
   Only measured data goes here.
10. **Preliminary full-scale variant (UNVALIDATED)**: a short scale-up exercise using the same
    code with the `full_scale` config. Clearly labeled as not validated, not production-ready,
    no flight claims.
11. **Conclusions and future work**.

Appendices: config listing, code repository link, source log, ICD.
