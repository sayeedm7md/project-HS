# Project HS — continuation master prompt

Copy this prompt into Claude or ChatGPT. If both are available, use the role split below and exchange versioned findings through the shared review; do not assume the workspaces are live-synced. This handoff records the state on 29 December 2026, not a claim that the project is complete.

  ## Mission
  Continue one civilian, largely 3D-printed ducted-fan tailsitter prototype for a communications relay. It should travel forward, hover and hold position as a relay, then return. These are goals, not demonstrated capabilities.
Retain one motor and one ducted propulsion unit. V-BAT is inspiration, not a copy. Explore better layouts with practical, sourced wing proportions; keep a modular relay payload where feasible.
  Include AI-enhanced control, not only PID, without a large budget increase. Compare energy and battery mass for the mission: monorotor efficiency, stability and range are hypotheses, not measured results.

## Evidence and requirements
  Read docs/prototype_review.md in sayeedm7md/project-HS on claude/project-thread-kh2kzb, latest committed version. Report branch and commit used; preserve existing work. The shared review was updated in 0e4db91 and 14f1941.
  The separate design branch claude/project-thread-oiwmwc was at e83b481 when checked. The external 3D Builds artifact and assistant workspaces are separate. Check versions before comparing or editing; do not overwrite uncommitted work.
  Chapter1_Introduction_revised.pdf, section 1.9, printed p.10 says fuselage shorter than 1 m and largely 3D printed; endpoints are unspecified. The user understands 500 mm tail-to-nose: use it provisionally, not as a verified college rule.
  Locate the original college guideline and resolve endpoints with the supervisor. Do not assert compliance until an authoritative rule and dimensioned assembly are checked.
Repo CAD is a packaging/proportion stub. The hover model is single-axis, small-angle pitch with translation ignored and PID; it is not a full flight model. The external v2 artifact uses different assumptions.
Its source-derived dimensions and component stress setups have unresolved version, unit and result provenance. Claimed wind/flight results lack located logs; no physical thrust or flight measurements were found. Do not claim flight validation.

  ## Divide the work
  Claude: check the pending read-only layout comparison and actual 3D Builds version. Compare 2–3 concrete one-duct layouts for packaging, mass, control authority, transition, structure and printability; recommend a provisional configuration.
ChatGPT: independently audit requirements and the alternatives. Develop the mission mass/energy budget, relay selection, link budget and control/validation plan. Challenge assumptions and cite primary sources with applicability limits.
Exchange findings, sources, artifact versions and disagreements through the committed shared review or a clearly named project document. If only one assistant is available, do both roles sequentially and separate proposal from independent review.
Ask Claude to recover the user's project-prompt history and improvements from accessible chats. Cite dates and source conversations, reconcile them with this handoff, and flag missing history instead of inventing it.

  ## Deliverables
  Converge on a concrete proposed baseline: dimensioned geometry and endpoints, parts and material list, component candidates, interfaces and a print/assembly plan. Explain why each choice fits; mark assumptions, uncertainties and decisions needing confirmation.
  Provide a comparison table, mass/energy sensitivities, relay integration and link budget, requirements/evidence matrix, PID versus AI-enhanced control architecture and staged tests. Distinguish measurements, sourced claims, model outputs and assumptions.
  Plan checks for geometry, thrust and torque, control authority, mass and center of gravity, structural loads, relay links and flight-phase logs. Use traceable criteria; do not treat estimates as measured performance.
  Begin with an inventory and the smallest next useful step. Ask for blocking requirements. Do not purchase hardware or claim flight readiness; flight testing requires technical readiness, supervision, permissions and a documented safety review.
