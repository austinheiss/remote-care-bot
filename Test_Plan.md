# In-Home Assistive Robot: Verification and Validation Test Plan

**Version 1.2 | December 2, 2026 | Submission copy; execution not started**

Gavin Lamphier - Industrial Design; Liam Patel - Mechanical Engineering; Austin Heiss - Computer Science.

AI assisted with drafting and LaTeX formatting.

## 1. What is being tested this cycle

**TP-1.2 reconciliation:** Current diagrams are [Final D0-D2](Design_Diagrams/Final_Design_Baseline.md); the [complete forward/reverse matrix](docs/assignment10/Traceability_Matrix.md) allocates all 26 requirements and all 54 tests to the same eight component names. Test procedures and acceptance thresholds are unchanged. Every case remains Not Run.

Baseline: Requirements Document v1.2 and Technical Specification section 6, backed by User Stories and D0-D2. The 10 Must requirements and core Should journeys REQ-04/06/07 are major; each has at least three cases. Constraints remain binding. Supporting Should/Could cases do not relax a Must. This plan covers one paired caregiver, one consenting resident, foreground video calling and requested following on one supervised dry floor. Austin Heiss coordinates QA/software; Gavin Lamphier owns interaction and acceptance; Liam Patel owns platform, fixtures and mechanical cases. All 54 cases are Not Run; execution and component sign-off take place during the scheduled build.

| Requirement IDs / component | In-scope checks |
| --- | --- |
| REQ-01-09; NFR-01-07/09 / call, media, motion, controls | Consent, outcomes, connected 5 m route, target loss, seated access, timing, privacy and lifecycle. |
| CON-01-06 / platform and shared services | Cost, local authority, encrypted access, diverse access, guarded caster/mast qualification and provenance. |
| REQ-10; NFR-08/10 / optional support | Bounded diagnostics/retrieval and resource boundaries; explicit Could deferral allowed if disabled. |

Out of scope (local cycle labels, not newly approved requirement IDs): Deferred extensions: reminders, smart-home control, delivery and autonomous docking need a separate approved baseline. REQ-10, NFR-08/10 are Could support features; their test vectors are included when enabled, but implementation may be deferred as a whole. OOS-W01 Won't this cycle: falls/medical decisions, stairs/wet areas, bathroom listening/filming, remote driving, autonomous patrol and unattended use. OOS-T01: provider model training, OS/browser internals and identity-service internals are not re-tested; their permissions, outages and integration boundaries are tested. D1 optical depth remains offline; a qualified live target producer is missing. Project-Description.md now selects a planning caster base and enclosed display mast: motion requires the mast stowed and verified raised-drive inhibition. D2 balancing is a deferred alternative; unrestricted household use stays excluded. Broader Expo concepts in the presentation are deferred from this D2 cycle.

## 2. Verification and validation strategy

Verification is the team's check against the spec: Austin tests call/auth/database/privacy/freshness boundaries; Liam and Austin measure the selected base's motion and electrical response; Gavin checks UI/state conformance. Validation asks whether those behaviors serve residents and caregivers: Gavin runs the seated task study with five consenting representative testers; advisor Andrea Vance reviews results, exclusions and the demo journey. Advisor-only feedback is formative and cannot replace the resident/caregiver sample or physical verification. Stop, privacy and data integrity run first; usability and route acceptance follow qualified integration. No evidence is counted twice as a new independent test.

| Layer | Approx. count | Coverage focus |
| --- | --- | --- |
| Unit / contract | 36 automated | Boundary, gate, schema, epoch, expiry, authorization and integrity vectors. |
| Integration | 12 scripted | Call/media/DB/identity/controller boundaries and outages. |
| System / physical | 4 scenarios | Route, stop, loaded caster/mast, power and area guard. |
| Acceptance | 2 protocols | Reach/tasks and visibility; five testers, repeated trials. |

Layer counts are planning estimates; the 54 protocols can exercise more than one layer, and repeated vectors/trials add runs. Variables are base/profile, load, speed, lighting, occlusion, network and geometry revision. M01-M17 fix metrics/trials. Motion sampling is >=100 Hz with position error <=2 mm and speed error <=1 mm/s; time error <=10 ms. Evaluate worst case plus measurement error, not averages. If uncertainty cannot support a limit, record Blocked. SAM/provider clips test admission and abstention, not a claim of general recognition accuracy. The NFR-03 baseline is 4 of 5 users per task within 30 s; seated reach remains a separate 3/3 check. Gavin reviews the fixture before participant sessions.

## 3. A table of measurable success criteria

Thresholds use the stable REQ/NFR/CON IDs below; D2 supplies the technical bounds. Added sampling/acceptance rules operationalize D2 and are logged in the technical specification and Week 9; they are plans, not measured results. Missing approved limits (budget, clearance, manifest) block the associated case. No substitute number is invented.

| Metric | Target threshold | How measured | Requirement ID |
| --- | --- | --- | --- |
| M01 Named caller; call outcome latency | <=2.0 s from invitation, accept or decline; no false Connected | Synchronized input/display timestamps; 20/20 attempts per outcome under concurrent load. | NFR-01; REQ-01/06 |
| M02 No-answer / offline boundary | No answer at 60 s; offline at 5 s without heartbeat; correct last-seen | Virtual clock at threshold -1 ms, equality, +1 ms; 10 live runs. | REQ-06; NFR-06 |
| M03 Route performance | 5 m route; <=0.2 m/s absolute, <=0.05 m/s initial qualified cap; final separation + error <=1 m; no call disconnect | 10 runs per qualified profile; calibrated position/velocity and call trace. | REQ-04 |
| M04 Measured loss-to-stop response | Zero travel request <=1 s; final displacement + error <=25 mm; speed + error <5 mm/s for >=1 s by 10 s | 10 losses per trigger/profile; independent motion measurement from loss anchor. | NFR-04; CON-05 |
| M05 Target accuracy and freshness | 0 wrong-person admissions in 30 crossing/occlusion/swap clips; uncertainty <=0.05 m; age <200 ms and before original expiry | Label resident A/visitor B; compare target/frame/calibration and local capture clock. | REQ-05; NFR-05 |
| M06 Consent, End and local controls | 0 unapproved RGB/audio/tracking captures; 0 stale grants or automatic restarts; M04 on stop | Observe driver/gate and outgoing tracks, not icons alone; 10 races per trigger. | REQ-01/02/03; NFR-06/07 |
| M07 Reach and task usability | Reach: Stop/Privacy 3/3 per tester. Tasks: >=4/5 users independently finish each of 5 tasks <=30 s; zero unintended grants | 5 users after one introduction; one scored trial/task. Score each task separately; do not pool results. Reach uses 3 trials/control. | REQ-09; NFR-03; CON-04 |
| M08 Access and data integrity | 100% invalid/unpaired requests denied; one active call/robot; duplicate request yields one record | Token/pairing/API matrix; simultaneous starts; compare DB before/after. | REQ-07; NFR-02; CON-03 |
| M09 Privacy and bounded evidence | 0 recorded media/secrets; diagnostic queue <=256; 4 x 5 MB logs; all retained events have context/time | Inventory storage/traffic after runs; fill queue/disk; inspect schema and lost counter. | REQ-10; NFR-07/08 |
| M10 Retention (proposed D2 defaults) | Purge diagnostics older than 7 days and calls older than 30 days; retain at exact cutoff | Advance UTC test clock; inspect active store and deletion/backup procedure. Owner approval required. | NFR-09 |
| M11 Platform qualification | All readings within signed manifest; stop envelope <=25 mm; no tip/contact/fixture escape; raised mast admits zero travel | 10 load/stop trials on selected caster; loaded 30 min thermal test; mast interlock. Unset limits block. | CON-05 |
| M12 Cost | BOM + tax/shipping + hosting/relay over approved period <= signed allowance | Quote sheet totals with currency/date/period; no allowance or period means Blocked. | CON-01 |
| M13 Visibility and clearance | 5/5 testers notice mockup before crossing marked route boundary; clear width >=1.20 m throughout the planned test lane and parking poses | 3 approaches/tester; measure every pose in the 1.20 m fixture lane. This is a test setup, not a household standard. | CON-05; CON-04 |
| M14 Area / capture exclusion | 0 admitted wet/bathroom/stair routes or bathroom views; expiry at now>=permit; 0 capture after revoke | Inspect full route and turns; inject guard/expiry/revision faults; gate/track observation. | REQ-03; CON-02/05 |
| M15 Control and clock deadlines | Command <=100 ms; feedback age <=60 ms; sync RTT <=10 ms and age <=1 s; expired work never renews travel | Clock/serial boundary vectors, frozen stream and controller traces. | NFR-05; CON-03/05 |
| M16 Resource bounds | 0 oversized inputs admitted; valid at-cap may admit; every cap+1 rejected | At-cap/cap+1 vectors; no renewed lease. Numeric caps are in section 5. | NFR-10; CON-03/05 |
| M17 Provenance / participant work | 0 uncleared asset uses; applicable approval and consent before participant work | Inventory and signed approval/consent review; unknown permission blocks affected use. | CON-06 |

## 4. Test cases

All cases are Not Run. Section 5 defines D/S/H/P and reset. Run M01 20 times, other timing/races 10 times; physical trials follow M03/M04/M11. Each listed value needs its own reset/run. Rows give primary links; the specification/Week 9 matrix gives all links. TC-001-TC-026 preserve reserved order; TC-027-TC-054 extend it.

| ID | Description | Steps | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-001 | Incoming caller; REQ-01 | 1. Reset S. 2. C calls R1. 3. Wait 2 s without Accept. | M01: C named <=2 s; M06: all capture off. | Not Run |
| TC-002 | End / stale completion; REQ-02 | 1. S/H: hold old media/target completion. 2. End; start new call. 3. Release old work. | M04/06: old call stopped/off; stale work neither resumes it nor closes newer call. | Not Run |
| TC-003 | Missing movement gate; REQ-03 | 1. D: remove call, Follow, selection, area, enable, clearance or qualification one at a time. | M06/11: each missing gate denies all travel; restore alone never rearms. | Not Run |
| TC-004 | Straight 5 m transition; REQ-04 | 1. Reset H; Accept, select A, Follow. 2. A walks marked 5 m line and stops. | M03: both speed caps, <=1 m final separation, continuous call; no contact. | Not Run |
| TC-005 | Visitor crossing; REQ-05 | 1. D: replay 30 labeled crossing/occlusion/same-position swap clips. 2. H: screen-occlude A. | M05: no B admission; M04 in H; retain call, latch stop, require A reselection. | Not Run |
| TC-006 | No-answer boundary; REQ-06 | 1. Reset S; C calls. 2. Advance clock to 59,999; 60,000; 60,001 ms. | M02: ringing before cutoff; No answer at/after; no health inference or capture. | Not Run |
| TC-007 | Call idempotency / concurrency; REQ-07 | 1. S: repeat Q1; reuse Q1 for R2; race fresh Q2/Q3 as C for R1. | M08: one row for retry; changed input/competing call 409; one active call. | Not Run |
| TC-008 | Capture shutdown uncertain; REQ-08 | 1. S/H: separately suppress device-close feedback or app updates. 2. Privacy, release; reconnect. | M06/14: capture revoked/unknown until observed off; app stale until current status; release gives zero grants. | Not Run |
| TC-009 | Seated Stop / Privacy reach; REQ-09 | 1. Reset P at each tester seat. 2. Ask Stop then Privacy, 3 tries/control. | M07: each 3/3, no prompts or unsafe lean; M06: controls revoke correct scopes. | Not Run |
| TC-010 | Diagnostic read limits; REQ-10 | 1. D: seed 201 events. 2. Read limits 0/1/200/201; retry as caregiver, not maintainer. | M08/09: 1/200 bounded ordered events; 0/201 invalid; unauthorized denied; lost count present. | Not Run |
| TC-011 | Accept call; NFR-01 | 1. Reset S; C calls. 2. Press Accept. 3. Observe both endpoints 10 s. | M01: Connected <=2 s, only after media confirmation; visible capture on. | Not Run |
| TC-012 | Identity and active pairing; NFR-02 | 1. S: Call R1 as C, unpaired U, expired C, wrong audience, and revoked pairing. | M08: valid C eligible; invalid token 401, inactive/unpaired 403; no resident grant. | Not Run |
| TC-013 | Accessible tasks / state; NFR-03 | 1. P: largest text + VoiceOver; give one introduction. 2. Score one trial/task for each of 5 users. | M07: >=4/5 users pass each task independently <=30 s; any unintended grant fails; reach scored separately. | Not Run |
| TC-014 | Selected resident lost; NFR-04 | 1. Reset H; Follow A. 2. At floor anchor A exits view. 3. Observe 10 s; retry without reselection. | M04: all stop bounds; call continues; no motion until explicit reselection/Follow. | Not Run |
| TC-015 | Clock and lease bounds; NFR-05 | 1. D: test lease 100/101 ms; sync RTT 10/11 ms and age 1,000/1,001 ms. | M15: valid boundary accepted only if other gates pass; out-of-bound denied and disarmed. | Not Run |
| TC-016 | Restart after offline; NFR-06 | 1. Take S offline. 2. Restore network and restart robot. 3. Wait 10 s. | M02/06: old call remains offline; fresh boot; no capture, redial or motion. | Not Run |
| TC-017 | No recording / metadata; NFR-07 | 1. D and S: run accepted call + tracking; End. 2. Scan DB/log/temp/traffic payload inventory. | M09: no stored media/masks/tokens/SDP/ICE; retained events have context/time; M06 capture off. | Not Run |

Test cases (continued). Reset, trial and evidence rules remain unchanged.

| ID | Description | Steps | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-018 | Queue overflow; NFR-08 | 1. D: pause writer, send 257 valid events. 2. Press Privacy while queue is full. | M09: queue<=256; lost count rises; M06 revocation independent of writer; no secret payloads. | Not Run |
| TC-019 | Retention cutoff; NFR-09 | 1. D: seed 7/30-day cutoff +/-1 ms; purge. 2. Restore backup; inspect age cutoffs. | M10: older records gone; exact cutoff retained; documented backup behavior, or Blocked. | Not Run |
| TC-020 | Input-size boundaries; NFR-10 | 1. D: inject each cap and cap+1 for pixels, dimensions, candidates, depth, serial and SDP/ICE. | M16: valid-at-cap may admit; every oversize rejects without extending leases. | Not Run |
| TC-021 | BOM allowance; CON-01 | 1. Enter all hardware, tax, shipping and hosting/relay quotes for approved period. 2. Sum. | M12: total<=signed allowance; missing budget/period/quotes means Blocked. | Not Run |
| TC-022 | Full-route view exclusion; CON-02 | 1. H: inspect camera view along full 5 m route and turns using screened doorway target. | M14: target never visible; no ambient mic permission; any view gap rejects area before capture. | Not Run |
| TC-023 | Encrypted / restricted transport; CON-03 | 1. S: inspect TLS/DTLS-SRTP. 2. Try wrong-call socket, plain HTTP and absent identity service. | M08: no plaintext remote media/API; wrong-call denied; identity outage 503, no fallback. | Not Run |
| TC-024 | Screen unavailable; CON-04 | 1. Reset P; disconnect touchscreen. 2. Use separate Stop/Privacy controls, 3 tries each. | M07: 3/3 reachable; honest output-failure state; M06: no inferred grants. | Not Run |
| TC-025 | Separate profile qualification; CON-05 | 1. D/H: remove calibration/envelope; try balancing profile. 2. Raise mast; request travel. | M11/15: unqualified/raised travel denied; only qualified stowed caster eligible. | Not Run |
| TC-026 | Asset provenance inventory; CON-06 | 1. Inspect BOM, code, fonts, model weights and clip inventory against exact hashes/licenses. | M17: every used asset has permitted source/version/terms; any unknown blocks its release. | Not Run |
| TC-027 | Decline call; REQ-01 | 1. Reset S; C calls. 2. Press Decline. 3. Observe 5 s. | M01: Declined <=2 s; M06: no device/track capture. | Not Run |
| TC-028 | Decline/startup race; REQ-01 | 1. Ring S. 2. Hold capture-open completion. 3. Decline; release completion. | M01/06: Declined <=2 s; late work rejected; no capture or revived call. | Not Run |
| TC-029 | Decline at expiry edge; REQ-01 | 1. Ring S. 2. Decline at 59,999 ms. 3. Deliver timeout at 60,000 ms. | M01: Declined <=2 s; timeout cannot overwrite it; M06: no capture. | Not Run |
| TC-030 | Relay setup; NFR-01 | 1. Reset S; force relay. 2. Start Q1, drop its response, retry Q1. 3. Accept and check media. | M01: Connected <=2 s after Accept; M08: same Q1 gives one attempt; encrypted two-way media. | Not Run |
| TC-031 | Setup timeout; REQ-06 | 1. Reset S. 2. Deny microphone, then separately block relay. 3. Accept each call. | M01: no false Connected; setup fails by 2 s; M06: capture closed, no redial. | Not Run |
| TC-032 | Heartbeat cutoff; REQ-06 | 1. Connect S. 2. Stop 1 Hz heartbeats. 3. Sample at 4,999/5,000/5,001 ms. | M02: offline at/after 5 s; exact stored last-seen; never No answer/Connected afterward. | Not Run |
| TC-033 | Offline/accept race; REQ-06 | 1. Ring S; stop heartbeats. 2. At 5,000 ms deliver Accept and old Connected event. | M02: offline terminal; last-seen unchanged; stale events cannot connect. | Not Run |
| TC-034 | Turn and doorway; REQ-04 | 1. Reset H. 2. Repeat 5 m route around marked 90-degree dry doorway. | M03: route succeeds within caps; <=1 m at stop; media never disconnects. | Not Run |
| TC-035 | Arrival boundary; REQ-04 | 1. In D inject distance 0.95/0.951 m with error 0.05 m. 2. Observe arrival latch. | M03: at sum<=1 m travel/turn zero; no auto-resume. H rechecks final separation. | Not Run |
| TC-036 | Feedback-age fault; NFR-04 | 1. Restrained H/D: Follow. 2. Age feedback to 59/60/61 ms, then disconnect. | M15: >60 ms faults; M04 checked externally; never infer settled from missing feedback. | Not Run |

Test cases (continued). Reset, trial and evidence rules remain unchanged.

| ID | Description | Steps | Expected Result | Status |
| --- | --- | --- | --- | --- |
| TC-037 | Stale/ambiguous target; REQ-05 | 1. D: submit age 199/200/201 ms, old epoch, duplicate frame, empty mask and NaN. | M05: only current fresh valid candidate; all others denied; offline candidates never drive. | Not Run |
| TC-038 | Stop versus queued Follow; REQ-09 | 1. Seat tester at reachable controls in restrained H. 2. Queue Follow; press Stop. | M04/06: stop wins; queued action cannot move; repeat 3/3 without reaching screen. | Not Run |
| TC-039 | End current session; REQ-02 | 1. Reset H; Accept and Follow. 2. Press End; inspect capture and motion for 10 s. | M04/06: stop, all capture off, FOLLOW false; M09 no recording; Ended truthful. | Not Run |
| TC-040 | Wired Stop independent; REQ-03 | 1. Restrained H: Follow. 2. Block app/network; release operator enable, then open area guard. | M04 local stop; enable-only loss retains call; guard loss revokes all capture; no rearm. | Not Run |
| TC-041 | Provider age / expiry; REQ-05 | 1. D: hold provider reply until original capture+200 ms; replay after reselection. | M05/15: expired/old selection rejected; no new timestamp, extended lease or motion. | Not Run |
| TC-042 | Revoke active account; NFR-02 | 1. S: Accept C. 2. Revoke C; record detection time. 3. Regrant account only. | M08/06: admission denied after revoke; learned revocation closes capture/session; no automatic resume. | Not Run |
| TC-043 | End then reboot; REQ-02 | 1. H: End active follow. 2. Reboot robot and reconnect app without new actions. | M04/06: off/stopped after End; fresh boot, grants false; no replay or redial. | Not Run |
| TC-044 | Fit / parking clearance; CON-05 | 1. H: measure loaded caster/mast revision, mounts, sweep, raised/stowed clearance and parking. | M11/13: signed limits and route width met; zero loose mounts, contact or route obstruction. | Not Run |
| TC-045 | Power / thermal limits; CON-05 | 1. Restrained H: run declared worst concurrent load 30 min. 2. Inject power/driver loss. | M11: limits met; qualified fault response and containment; M04 checked externally. | Not Run |
| TC-046 | Cost boundary / omissions; CON-01 | 1. D quote sheet: totals allowance-0.01, equal, +0.01. 2. Remove motor/relay line. | M12: first two within budget; excess fails; omitted required item blocks approval. | Not Run |
| TC-047 | Operating-cost change; CON-01 | 1. Duplicate quote sheet. 2. Apply quoted high relay usage and replacement-part scenario. | M12: each release scenario fits allowance; overruns fail and require revised scope/budget. | Not Run |
| TC-048 | Disk full / DB unavailable; REQ-07 | 1. S: separately make logs and call DB unwritable. 2. Call, then press local Privacy. | M09: diagnostic degradation visible; DB write failure returns 503; M06 still revokes locally. | Not Run |
| TC-049 | Conspicuous mockup; CON-05 | 1. P: mark guarded walkway entry. 2. Five testers approach parked mockup from 3 directions. | M13: all 15 approaches notice before boundary; no contact; otherwise revise form/parking. | Not Run |
| TC-050 | Obstructed placement; CON-05 | 1. H: place mockup at route minimum width minus 1 mm, then at minimum. 2. Measure. | M13: narrow pose rejected; compliant pose eligible only with visibility/stability checks. | Not Run |
| TC-051 | Area admission / expiry; REQ-03 | 1. D: omit each area check; try caregiver arm. 2. Valid local permit: advance to 299,999/300,000 ms. | M14: incomplete/remote denied; expiry at equality revokes capture/FOLLOW, increments revision. | Not Run |
| TC-052 | Stale area / relocation; REQ-03 | 1. D/H: hold armArea completion. 2. Relocate/change config; open guard. 3. Release stale result. | M14/06: excluded/unknown remains; no stale allowed state; fresh local check required. | Not Run |
| TC-053 | Participant approval gate; CON-06 | 1. Inspect applicable university decision, consent form and recruitment/data plan before P. | M17: no recruitment or participant recording without documented applicable approval/consent. | Not Run |
| TC-054 | Uncleared asset / consent; CON-06 | 1. D paperwork: remove a model license and consent record separately. 2. Request release/use. | M17: affected use denied; no participant work or asset distribution until corrected. | Not Run |

## 5. Test environment

The checked-in [environment profile](Test_Support/environment.json) fixes synthetic identities, UUIDs, clocks, network conditions, fixture dimensions and the reference bench source hashes. The [execution guide](Test_Support/README.md) defines setup/reset, controls, observations and freeze gates; complete [one run record](Test_Support/run_record.template.json) per revision. A missing required field is Blocked, never an assumed device/version or a Pass. Current bench evidence does not qualify the product adapters or physical robot.

| Environment | Reproducible configuration and data |
| --- | --- |
| D: development | Observed MacBook Pro MacBookPro18,3, Apple M1 Pro, 16 GB; macOS 27.0 build 26A5421a; Node 23.7.0; Chrome 158.0.8127.37. Reference bench 0.1.0 is identified by source hashes. Generated media only; simulated driver cannot energize motors. R1/R2, paired C, unpaired U, resident A/visitor B and Q1-Q3 are fixed in the profile. |
| S: staging | Isolated database/identity tenant; robot and caregiver endpoints on controlled LAN, physical camera/mic only with acceptance. At M2 Austin freezes service commit, lockfiles, exact OS/browser/app/SDK/identity versions, device models and permissions in the run record. Planned FastAPI/Keycloak/SwiftUI integrations are not represented as installed. No fixture identity or loopback ICE in the deployed profile. |
| H/P: hardware / pilot | Selected caster body 350 x 300 mm and enclosed 7-inch mast; travel stowed only. Liam freezes the actual controller/firmware, sensors, supply, controls, BOM and operating limits by M2/M4; qualification is due M5. Test a guarded dry 5 m route in a 1.20 m clear lane, opaque bathroom-view screen, restraints and held enable. P starts stationary with Gavin; no household deployment. |

N0: no added network impairment; N1: add 100 ms RTT, 20 ms jitter and 1% loss; N2: disconnect 6 s; N3: block relay/identity. Record shaper/version and verify settings before use. Call/route tests run N0/N1; outages use N2/N3. M01/M03 apply in N1. Time error <=10 ms; physical position/speed errors <=2 mm/1 mm/s at >=100 Hz. Missing calibration or synchronization blocks a numeric result.

Reset: new boot; clear calls/grants/queues; load the fixed seed; locally inspect/arm S/H before invitation. Accept, target selection and Follow are separate actions. Controlled-clock runs start at 0 ms; each boundary vector resets. Austin supplies clock advance, event hold/release, provider replay and fault controls before M2; the guide specifies their required behavior without claiming that adapter exists today. M16 caps: image 2,073,600 pixels and 1,920/side; 500 candidates; 2,268 depth points; serial 4,096 bytes; SDP 65,536 bytes; ICE 4,096 bytes/128 queued entries.

## 6. Pass and fail criteria

A case Pass requires every expected result and linked metric in every prescribed trial, with complete evidence and tolerances. Failure means any prohibited capture/grant/target switch, wrong outcome, numeric violation, integrity error or unsafe response; an expected rejection is a Pass only when it matches the stated result. Unknown physical state never counts as off/settled. Missing fixture, implementation, approved threshold or observation is Blocked; unstarted is Not Run. Unapproved purge, budget or platform-limit records block affected execution. These future build gates are separate from completion of this written plan.

Cycle acceptance requires every Must and scoped Should mapping Pass, zero Fail/Blocked/Not Run on required checks, zero open critical/high defects, and documented owner plus advisor acceptance. Could-only protocols may be explicitly deferred if their feature is disabled. Critical includes unapproved capture, wrong-person motion or lost local stop; high includes data loss, false Connected or unmet required timing/route/usability. Lower defects need written disposition without waiving a Must. Freeze evidence by commit; after a fix rerun the failed case and affected call/consent/stop regression group. This document completes planning only; no execution pass or release is claimed.

## 7. A table of milestone, test activity, owner, and evidence

Schedule baseline: the November 29 revision in Planning/plan_data.json. Austin selected its M1-M8 plan for this submission; it replaces the unrecovered Week 8 sheet without claiming to reproduce it. Spring dates are proposed internal targets, not official course deadlines. Unit/integration work runs inside the named tasks; system/acceptance finishes before the associated review/demo gate. A failed motion gate permits stationary work only.

| Milestone | Test activity (risk order) | Owner | Evidence |
| --- | --- | --- | --- |
| M1: Dec 2, 2026; T1-T3 Dec 3-10 | Freeze plan/matrix and fixture profile; record the deferred peer exchange and remaining build gates. | Austin + team | Versioned sources, deferral note, assigned freeze gates. |
| M2: Jan 21, 2027; T4-T6 Jan 11-18 | Unit/contracts: gates, consent, auth, expiry and storage first; repeat each sprint. | Austin; Liam/Gavin review | Automated vectors; signed contracts and fixture/BOM revisions. |
| M3: Feb 4; T7/T9 Jan 25-Feb 1 | Stationary integration: 20-run calling/outcomes, real capture closure, LAN/relay faults; mockup tasks. | Austin + Gavin | Device/version run cards, timing/media traces, task observations. |
| M4 Feb 18; M5 Mar 4; T8 Feb 8-15 / T11-T12 Feb 22-Mar 1 | Supported physical integration: fit/mast interlock, load/power, Stop/Privacy, calibration/clock/loss. | Liam + Austin | Signed caster qualification, stop-envelope and interlock evidence. |
| M6: Mar 25; T15 Mar 15-22 | System before demo: N0/N1 5 m call-and-follow, target loss and guard/Privacy; after M5 only. | Austin + Liam | 10-run route/stop sheets; synchronized traces and exact revisions. |
| M7: Apr 8; T13/T14 Mar 29-Apr 5 | Acceptance before review: five-user task/visibility, physical regression, defect retests. | Gavin + team/advisor | Task/measurement results, defect dispositions, acceptance record. |
| M8: Apr 22; T16-T18 Apr 12-19 | Final regression, build/operating instructions, rehearsal and handoff before report/demo. | All three | Frozen sources/PDFs, reproducible evidence, actual sign-off. |

## 8. Definition of done

Feature checklist: [ ] requirement and metric mapped; [ ] at least three cases including failure/edge paths; [ ] repeatable fixture/version/seed documented; [ ] all affected tests Pass with evidence; [ ] another owner reviews implementation and cases; [ ] privacy/stop/accessibility checks complete where relevant; [ ] docs/matrix/version log updated; [ ] no critical/high defect or unmet Must; [ ] component owner signs and dates. A test-adapter dependency is part of the work, not permission to mark a case Pass.

Project acceptance checklist (spring execution): [ ] all Must/scoped Should mappings Pass; applicable 54 protocols Pass or Could deferral recorded in their required environments; [ ] evidence matches the selected caster, mast and qualified configuration; [ ] budget, route/manifest and retention decisions recorded; [ ] full regression and demo rehearsal pass; [ ] reviewer issues closed with retest evidence; [ ] Gavin, Liam and Austin approve their components; [ ] advisor Andrea Vance signs the scoped acceptance record; [ ] frozen implementation/evidence is committed. Signatures and execution results remain pending.

Submission checklist: [x] title/team, eight sections and 54 cases; [x] stable requirement/metric/test links; [x] one NFR-03 threshold across sources; [x] current M1-M8 schedule and fixture profile; [x] rebuildable PDF/LaTeX/Markdown. External case exchange: **not yet exchanged**. Austin directed submission without that step on November 29; no peer feedback or instructor waiver is claimed. Each member still uploads the full PDF separately.

Appendix - sources and delivery. Test_Plan.md/.tex/.pdf and Test_Support/ are listed in README section 3/appendix. Requirements_Document.md v1.1 and Technical_Specification.md own the IDs/log; Week_09_Schema_and_Stack.md mirrors the matrix. D2 sections 3-4 supply fault cases/bounds; D0/D1 stay frozen. Planning/plan_data.json and Project-Description.md supply schedule/hardware. The support guide records exact setup, evidence, version/part freeze owners and dates. Physical qualification and approvals remain future execution gates.
