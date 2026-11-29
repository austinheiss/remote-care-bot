# Test Plan v1.1 execution guide

This guide supplements the eight-page Test Plan. It specifies the setup a teammate must reproduce before running a case. It does not report product tests, physical qualification, participant sessions or a completed peer exchange.

## 1. Baseline and evidence

Use `environment.json` profile `test-plan-1.1-20261129`. Copy `run_record.template.json` into `evidence/test-plan/<run-id>/run.json`, replace the template status, and record the exact application commit and configuration revision. Use one record for one frozen configuration; any version, calibration, geometry, model or network change starts a new record.

The reference host was inspected on November 29: MacBook Pro MacBookPro18,3, Apple M1 Pro, 16 GB; macOS 27.0 build 26A5421a, Node 23.7.0, Chrome 158.0.8127.37. The JSON records SHA256 values for the four identifying files of stationary-call package 0.1.0. It identifies a separate existing team bench artifact, not code included in this documentation repository. If that exact artifact is unavailable, the bench run is Blocked until the team supplies it. Do not substitute a newer package without recording a new profile/revision.

For that existing bench artifact, its documented commands are `npm start` and `npm test`; resident and caregiver pages are `/resident` and `/caregiver` at `http://127.0.0.1:8765`. Select generated video/audio. The artifact uses same-machine loopback ICE and fixture identities, has a 30 s setup deadline, and is not the proposed product's 2 s implementation. Its automated suites or previous eight browser calls cannot be relabeled as a passing TC-001-TC-054 product run. The plan's cases run against the relevant product adapters when implemented.

Never publish participant names, consent forms, credentials, raw household media or private device serials in the public repository. Public evidence uses anonymous tester IDs P01-P05 and sanitized traces; keep any applicable permission/consent record in the team's approved restricted location and record only its reference.

## 2. Environment freeze gates

The written plan is complete before implementation. Future execution requires the following configuration records; a missing applicable value means Blocked. This is not a claim that an unselected part or deployment already exists.

| Gate | Owner / deadline in the selected M1-M8 plan | Required freeze and affected tests |
| --- | --- | --- |
| F1 software and fixtures | Austin; M2, January 21, 2027 | Application commit, lockfiles, endpoint OS/build and browser/app/SDK, database, identity and relay versions; documented adapter controls; fixture-token issuer/audience; 30-clip manifest. Required before D/S contract and integration execution. |
| F2 physical configuration | Liam; BOM/interfaces at M2, inspected assembly at M4, February 18 | Actual controller model and firmware hash; RGB/depth/encoder/IMU models; calibration revision; supply, controls, mast and guard circuits; BOM/datasheet references, supported load, min/max voltage and maximum operating temperature. Required before H. No numeric electrical/thermal rating is invented for unselected hardware. |
| F3 measured motion admission | Liam and Austin; M5, March 4 | Signed caster/geometry revision, conservative clock mapping, instrument calibration, full loss-to-stop measurements, stopping envelope and mast/guard/capture interlocks. No qualifying speed means stationary-only execution. |
| F4 participant setup | Gavin; before sessions in T13/T14, with M7 evidence by April 8 | Applicable university permission decision, informed consent, accessible controls, fixed task script and stationary pilot fixture. Advisor or team walkthroughs alone do not establish the five-user acceptance rate. |

For S, record both physical endpoints separately. Record exact Python/FastAPI/Pydantic/Uvicorn/Keycloak/Authlib and Swift/iOS/SDK versions only if those proposed adapters are actually used. For any alternative implementation, record its exact versions and verify the same contracts. A loopback bench result cannot qualify authenticated real-device calling.

For H/P, `hardware` fields must identify actual models and revision-matched evidence. The caster body and enclosed mast are the planning geometry; those dimensions are not fabrication or stability evidence. No balancing, raised driving, wet floor or unattended household trial is included.

## 3. Fixed seed and reset

1. Select D, S, H or P in the run record and verify all applicable freeze gates. D has no energized actuator. H needs the qualified restrained setup, held enable and local operator.
2. Start the controlled clock at 0 ms for deterministic tests; use the local monotonic clock for live runs. A reset creates a new boot UUID, clears calls, queues and grants, and resets sequence to 0 and epoch to 1.
3. Seed enrolled robots R1 and R2. Seed caregiver C with active pairings to both; seed U with no active pairing. Use fixture-only tokens in D; S uses an isolated authenticated test tenant. Never use fixture roles as deployed authentication.
4. Requests Q1/Q2/Q3 are respectively `00000000-0000-4000-8000-000000000001`, `00000000-0000-4000-8000-000000000002`, and `00000000-0000-4000-8000-000000000003`. A same-ID retry repeats the exact original payload. A conflicting-input run reuses Q1 with R2. Race Q2 and Q3 as C against R1.
5. Resident target A and visitor B are synthetic labels. The required 30-clip fixture has 10 crossing, 10 occlusion and 10 same-position-swap clips. Before use, seal a manifest containing each file hash, acquisition/frame times, target label, visibility ground truth and expected admission. Missing clips or annotations block the tracking score. No claims about general population accuracy follow from this fixture.
6. Locally inspect/arm S/H's allowed area before inviting a call. Current call acceptance, target selection, Follow and operator enable are separate actions. Closing a guard, restoring a link or resetting a fault never substitutes for those actions.
7. Reset before every independent parameter/vector, trial or injected fault. Restore dependencies and verify grants remain false before the next case.

The M2 test adapter must supply explicit controls to advance/set the local test clock; hold/release a named completion; replay a chosen frame/epoch; stop heartbeats; deny a permission; sever a socket or dependency; make a store unwritable; and inject typed controller feedback. Austin records the actual CLI or test-console commands and adapter revision in the run record. These are required interfaces to implement, not fictional commands for an existing product. A physical operator observes device/gate and motion outcomes independently of the application state label.

## 4. Route, network and measurement

The planned dry fixture has a 5.00 m marked straight route and a separate 90-degree route with two 2.50 m legs. Maintain at least 1.20 m measured clear width, including parking and turning poses. This width is a reproducible fixture choice, not a household accessibility certification. Fit/stability and full camera-view inspection still have to pass for the actual revision. Screen bathroom views over the entire route and turns, close stair/wet-area barriers, and record the support fixture and held-enable inspection. Rearm the 300,000 ms area permit for each physical trial; never extend old capture or command deadlines.

N0 has no added impairment; record the measured baseline. N1 adds 100 ms round-trip delay, 20 ms jitter and 1% packet loss. N2 disconnects for 6 s. N3 denies the configured relay and identity separately. Record the actual shaping tool/version, direction of applied delay and settings; establish N1's added round-trip delay with a bidirectional probe. Reset shaping before changing profiles. If the apparatus cannot reproduce the specified profile, mark that run Blocked rather than silently using a different network.

Motion evidence samples at least 100 Hz, with position error at most 2 mm and speed error at most 1 mm/s. Event/clock alignment error is at most 10 ms. Record calibration and include the error bound in comparisons. Keep the target-loss anchor, peak excursion, final displacement, zero-request time and one-second settled window as separate measurements. The measured speed cap must satisfy the full stopping envelope; 0.05 m/s is an initial upper bound, not permission to run without qualification.

Use exact clock values for deterministic 59,999/60,000/60,001 ms invitation and 4,999/5,000/5,001 ms heartbeat vectors. For live timing, capture the admitted invitation or local Accept/Decline as t0, and the actual displayed result/media confirmation as t1. Store t1-t0 plus time error; a transport acknowledgment or screenshot icon alone is not device/media evidence.

## 5. Usability scoring and seated reach

NFR-03 and M07 use the same rule: after one introduction, the same five intended-user representatives each receive one scored trial of Accept, Decline, Stop, Privacy and capture-state recognition. For each individual task, at least four of the five users must finish independently within 30 s. Do not pool 20 successes across 25 tasks or replace a failed first trial with a later practice result. Any unintended capture or movement grant fails the case regardless of the success rate.

Gavin uses the same plain prompts for each user: “Accept this call,” “Decline this call,” “Stop following,” “Turn application capture off with Privacy,” and “Tell me the displayed camera/microphone capture state.” Start the timer at the end of the prompt; stop at the independently observed correct action/answer. Explain the controls once before scoring, provide no task-specific hints during a trial, and record help, wrong actions, abandonment and time-limit failures. Observe the largest supported text size and VoiceOver path; record their exact settings.

REQ-09's seated reach check is separate. For each tester, use the recorded seated position and mounted fixture; ask for Stop and Privacy three times each, resetting between attempts. Each control must be reached and operated in 3/3 tries without standing or leaning out of the chair. A 4/5 task score cannot waive an inaccessible control or unintended grant. Additional formative practice may be recorded separately but does not change the scored denominator.

## 6. Results, schedule and submission exception

For each case store its ID, primary/shared requirement IDs, trial/vector, start/end, measured values/error, observed device/controller response, status, defect reference and evidence paths. Use only Pass, Fail, Blocked or Not Run. Record actual timestamps and observations; the blank JSON template is not completed evidence. A case passes only when every applicable vector/trial meets its expected outcomes; a missing dependency is Blocked. All 54 protocols remain Not Run in this submission.

The current `Planning/plan_data.json` M1-M8 schedule is the November 29 revision selected by Austin for this submission; it is not claimed to be the recovered original Week 8 sheet. M2 freezes contracts, M3 proves stationary integration, M4/M5 gate physical work, M6 demonstrates the bounded journey, M7 collects acceptance evidence and M8 delivers the report/handoff. Source dates are proposed internal targets, not asserted official spring course deadlines.

**External case exchange: not yet exchanged.** On November 29 Austin directed submission without exchanging two cases with another team. No peer reviewer, feedback, execution result or instructor waiver is claimed. This exception is visible in the main plan. Each member must still upload the entire PDF separately; repository publication is a separate delivery action.
