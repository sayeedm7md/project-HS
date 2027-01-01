# Second-decision review before the light-leg screen

1 January 2027. Approval is for a diagnostic simulation comparison only.

- **Fair comparator: PASS.** Both vane configurations use the same light leg mass, station, drag and side-area increments. Both get the same five-position battery screen, seeds, disturbances, frozen controller and ranking. The revised 3% case inherits the selected revised 0% position.
- **Numerical flight limits unchanged: PASS.** F1–F9 and the paired confirmation criteria retain their limits. The explicitly declared comparator F6 exclusion applies only to selecting its battery position; its F6 failure must remain a failure in the final report. Revised candidates must pass F6 to be selectable.
- **Recorded confirmation seed availability: PASS.** A fresh scan of 626 JSON/JSONL files across RingResearch found no recorded seed-field use of 18000–18199. The scan cannot exclude unlogged runs. Re-audit and lock immediately before confirmation.
- **Structural eligibility: NOT RUN.** The new tube has no published maker lower-bound stiffness: 54.4 GPa is an assumed sensitivity, not a maker guarantee. Its hand Euler result does not satisfy RULES.md's lower-bound evidence requirement or replace the two-mesh CalculiX check. Compression allowable, sockets and attachments remain unresolved. No structural qualification or all-gates closure is approved. RULES.md permits diagnostic flights despite unresolved physical prerequisites.
- **Physical pack fit: UNKNOWN.** No passing installation is inferred from battery translation.

Execution will retain every screen position and the packs-unmoved diagnostic. F1–F8 screening uses the fast code with the corrected existing F6 definition (steady maxima in both cruise windows and longest request above 100%). Screening is development work, not confirmation.

Apply the written ranking separately to the comparator and revised 0%. If no position is eligible, stop without confirmation. If the stated tie-breakers do not identify a unique position, stop rather than add another tie-breaker. Never change controller gains, thresholds or the margin grid.
