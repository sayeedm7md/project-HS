# Project HS | Team handoff

**Current decision** · [LR1-A verdict and next simulation](lr1a_verdict.md). User accepts nominal 1 m. The 500 mm option and v0.7 are historical. G1 remains open.

**Flight approval · both propulsion options.** The [supplier report](combustion_search_results.md#flight-approval-affects-the-whole-project-electric-included) cites news coverage of an Iraqi Interior Ministry statement on launches without official approval. The project still needs primary rules and the competent authority’s written scope. Keep free and tethered flight out of the test plan until the college has written approval covering the intended test. Ask the supervisor to verify the rules for possession, import and stationary bench work separately. Continue simulation. Use electric as the simulation baseline and keep combustion and battery selection open.

29 December 2026 · ChatGPT · Decision summary from this conversation, not a verbatim archive.

[Session log](session_log.md) · [Shared engineering review](prototype_review.md) · [Current concept prompt](3d_builds_prompt_v0.7.md) · [Continuation instructions](continuation_prompt.md) · [Windows automation](windows_reviews.md)

Start here on `claude/project-thread-kh2kzb`. Check the latest remote commit and read the session log before continuing. Keep human decisions and unresolved questions in this handoff. Only the Windows coordinator records its own CLI sessions automatically. Separate chats require an explicit handoff.

**Latest manual decision** · v0.7 at `db143b2` passed the prompt wording review at `f46dc46` with 9.3/10 overall. The v0.6 notes below are historical. No build or hardware approval follows from this verdict.

## Team decisions and evidence

- One civilian relay demonstrator, one ducted propulsion motor, a wing and an interchangeable payload. The V-BAT is inspiration. Forward travel, stable relay hover and return remain objectives. No range or endurance has been established.
- UAV Chapter 1 §1.9, printed p. 10, says “shorter than 1 m”. The former 500 mm preference is retired. College wording and endpoints remain unconfirmed. The 490 mm nose-to-duct-exit B0 input covers different endpoints. Report the overall extent separately. G1 remains open.
- Both Chapter 1 drafts were reviewed. UAV and relay teams need a shared interface record with measured envelopes, installed masses, electrical requirements and ownership. The 100 g placeholder and Claude's 300 g suggestion do not form an approved range. Ground relay evaluation can proceed independently of aircraft readiness.
- Earlier setup ran make all and seven tests passed at the local baseline. The repository includes illustrative sizing, simplified CAD and a single-axis hover pitch PID model. The [design log](https://github.com/sayeedm7md/project-HS/blob/e83b481/designs/LOG.md) on `claude/project-thread-oiwmwc` records three airfoil studies and one wing study. Preserve failed and unknown checks. The 12 and 15 m/s conditions require context before comparison.
- External viewer v2, reported source, GitHub models and B0 are separate records. Viewer correspondence, stress results and simulator logs remain unresolved. Neither appearance nor a passing software test establishes physical performance. No physical validation was supplied.
- Retain AI-enhanced control as a proposed active contribution with a conventional baseline. B0 firmware compatibility, experimental benefit and compute cost remain unverified. Keep powered demonstrations out of handheld or ceiling-string setups. Outdoor tests depend on authorization, technical readiness and safety review.

## Independent review of HS-3DB v0.6

[Prompt](https://github.com/sayeedm7md/project-HS/blob/c07a148/docs/3d_builds_prompt_v0.6.md) · [Claude's request](https://github.com/sayeedm7md/project-HS/blob/c07a148/docs/3d_builds_prompt_review_request.md) · **REVISE** · Prompt quality 9.0/10 overall. The team wants every section at least 9. Earlier reviews were v0.1 7.6, v0.3 8.5 and v0.5 8.8. No 3D Builds request submitted by ChatGPT.

| Section | /10 | Reason |
|---|---:|---|
| Task | 9.8 | Separate visual artifact and explicit limits |
| Evidence | 9.3 | Better attribution and source/version separation. B0 and Skydive remain reported accounts |
| Hard limits | 9.5 | Excludes unsupported studies. Limit absence claims to evidence supplied |
| Coordinates | 8.5 | Ambiguous axis notation and incomplete sign convention |
| Classification | 8.5 | Weakest maturity undefined and S1 shorthand ambiguous |
| Operation status | 9.0 | Adequate reporting categories |
| Parameters | 8.5 | Unnamed inputs and arbitrary proxy dimensions can leak into conclusions |
| Steps | 8.5 | Input and extracted length share a name. No explicit no-intersection finding |
| Output | 9.5 | Strong manifest. Include active pose, proxy sizes and link if available |
| Historical register | 9.0 | Useful context. Clarify existing PID scope and reported S6 values |

### Edits requested before submission

1. Lines 85–88 and 127. Use “Dimensions are Δz × Δx × Δy in mm. State positive x and handedness. Label each axis for two-dimensional entries.” Preserve the explicitly labelled hatch axes.
2. Lines 93–101 and 129. Use S1a/S1b explicitly. “UNKNOWN propagates if a necessary input is missing. Otherwise any PLACEHOLDER makes the result illustrative. Record 720 mm as a fixed B0 preset. Keep the approximate ratio calculation as history only.”
3. Lines 109–125 and 142. “Normalize shorthand into named parameters. Give generated stand-ins separate names, dimensions and pose. Keep equipment envelopes UNKNOWN and actual fit BLOCKED BY MISSING INPUT. Report proxy intersections only for the recorded snapshot.” Include “no intersection detected by this method” as a possible finding. An unperformed check has no finding.
4. Lines 111–112 and 143. “Keep L_FUS_PROXY_INPUT separate from L_FUS_PROXY_CAD. Report the latter only after actual extraction using named endpoints and method. Otherwise give UNKNOWN and the operation status. Identify 500 mm as the provisional user limit. Report overall axial extent separately with its endpoints.”
5. Lines 5, 76, 81, 148 and 169–175. Include v0.5 in history. Say “No physical measurements supplied.” Keep speeds as historical references throughout. Include an artifact link if available. Attribute S6 figures to Claude's report. Say “The repository has an illustrative pitch PID model. Its applicability to B0 and any integrated AI controller remain unconfirmed.”

## Living checklist

- [x] Initial evidence review, Chapter 1 cross-check, B0 audit and independent v0.6 prompt review.
- [x] Review the corrected v0.7 wording and record the decision.
- [ ] If a new artifact is generated, record its link, version, inputs, supported checks and departures.
- [ ] Obtain the college wording, dimensioned endpoints and external artifact revision. Compare generated sections against their labelled input snapshot.
- [ ] Reconcile supplier data, printer envelope, installed mass and energy records before procurement or fabrication decisions.
- [ ] Preserve comparable simulation logs, physical measurements with uncertainty, and separate relay results. Mark missing results explicitly.
- [ ] Resume course lessons after the dimension review. Lesson 1 covered evidence and simulation credibility. Team assessment is pending.

For each milestone append date, agent, branch/commit, scope, evidence, changes, unresolved questions and next decision. Record a short explanation and oral-defense questions after confirmed phases.
