# In-Home Assistive Robot - Requirements Document

## 1. Version and change log

| Version | Date | Change | Author |
| --- | --- | --- | --- |
| 1.0 | November 29, 2026 | Consolidate US-01-US-05 and D0-D2; record review/scope gaps; correct NFR-03 summaries without changing its statement. | Gavin Lamphier, Liam Patel, Austin Heiss; AI-assisted draft |
| 1.1 | November 29, 2026 | Align NFR-03 4/5/30 s and separate 3/3 reach; use revised M1-M8 schedule and record omitted peer exchange. IDs/scope unchanged. | Austin Heiss |
| 1.2 / TP-1.2 | December 2, 2026 | Reconcile current caster/mast D0-D2, exact component names, consent policy and Assignment 10 traceability. IDs, priorities and acceptance thresholds unchanged; all tests Not Run. | Austin Heiss; AI-assisted consolidation |

**Baseline.** Assignment 9, prepared from the current project records. This date records preparation, not an October 30 submission. The companion [Technical Specification](Technical_Specification.pdf) version 1.2 traces to this document version 1.2. Team review of this consolidation is pending.

**ID policy.** REQ identifies a functional requirement, NFR a quality requirement, and CON an inherited constraint. IDs are permanent. A removed item remains in its table as **Withdrawn**, with its reason and version logged; its ID is never reassigned. A changed threshold or priority requires a change-log entry and a matching traceability update.

## 2. Purpose and scope

**Current diagram authority:** [Final D0-D2 baseline](Design_Diagrams/Final_Design_Baseline.md) / [PDF](Design_Diagrams/Final_Design_Baseline.pdf), version 1.2. It supersedes earlier base-selection alternatives and uses the same eight component names as this specification. [Full forward/reverse matrix](docs/assignment10/Traceability_Matrix.md). Earlier detailed PDFs are retained as history, not competing platform choices.

The robot supports resident-controlled caregiver video calls and optional, explicitly requested following. The initial workload is one resident, paired caregiver and active call on a supervised 5 m dry-floor route. A stationary call is the first integration milestone; moving trials require separate qualification. The robot is a communication aid and makes no health or emergency-response judgment.

The planning geometry is a 350 by 300 mm body, two powered front wheels, rear caster and enclosed powered 7-inch display mast. Raise only while stopped and inhibit raised driving. Parts and physical qualification remain open.

Sources: [User stories](User_Stories.md), [D0](Design_Diagrams/D0_High_Level_Design.pdf), [D1](Design_Diagrams/D1_Detailed_Design.pdf), [D2](Design_Diagrams/D2_Detailed_Design.pdf), and [Week 9](Week_09_Schema_and_Stack.md). Diagrams remain there. The [implementation plan](Planning/README.md) and [Test Plan v1.2](Test_Plan.md) supply the selected November 29 M1-M8 schedule and cases. This revision does not claim to reproduce the original Week 8 sheet. Experiments remain supporting context, not requirement verification.

## 3. Stakeholders and user goals from Week 4

| Stakeholder | Goal and source | Design responsibility |
| --- | --- | --- |
| Resident, primary | Continue a conversation while moving; accept or decline observation (US-01, US-02). | Gavin: interaction; Austin: consent and calling. |
| Family caregiver, secondary | Distinguish declined, unanswered, and disconnected calls without inferring health (US-03). | Gavin: workflow; Austin: outcomes and app. |
| Bystander, hidden | Avoid becoming the replacement following target (US-04). | Austin: tracking; Liam: physical clearance. |
| Seated resident, hidden | Reach and operate Stop and Privacy without standing (US-05). | Gavin: reach evaluation; Liam: mounts and switches. |
| Project team and advisor | Review a feasible, traceable design with honest limits. | All members; advisor Andrea Vance. |

<!-- PAGEBREAK -->

## 4. Glossary

This is the shared domain glossary for both documents. API field names and wire types are defined in Technical Specification section 3 rather than given competing meanings here.

| Term | Definition |
| --- | --- |
| Resident / seated resident | Person at home who controls calls and following; the seated-resident role emphasizes limited reach or use of a wheelchair. |
| Family caregiver / caregiver | Remote family member eligible to request a call through an active pairing. Eligibility does not grant resident consent. |
| Bystander | Visitor, partner, roommate, or other person who is not the selected resident target. |
| Care professional | Proposed additional caller role in advisor feedback; outside version 1.2 pending a story and access-model revision. |
| Operator / maintainer | Operator: local person supervising the test area and held enable. Maintainer: account allowed to read diagnostic metadata, with no capture or movement authority. |
| Advisor / component owner | Advisor: Andrea Vance, who reviews project direction. Component owner: team member responsible for the named design and its evidence. |
| Call / call attempt | Call: accepted audio/video conversation. Attempt: one request and its communication outcome, including an unsuccessful request. |
| Pairing | Active relationship between an enrolled robot and caregiver account; determines call eligibility. |
| CALL / FOLLOW permission | Independent, revocable local grants for an accepted call and resident-requested movement respectively. Both start off. |
| Selected target / target loss | Target: person explicitly selected for following. Loss: missing, ambiguous, stale, or invalid target observation; it latches following off. |
| Stop / End / Privacy | Stop withdraws following. End withdraws the call and following. Full Privacy withdraws all application camera/microphone capture, including tracking. None restores permission on release. |
| Capture / recording / metadata | Capture: live acquisition of images or sound. Recording: persistent audio/video. Metadata: limited call outcomes, times, and diagnostic codes. |
| Heartbeat / offline | Heartbeat: authenticated, increasing-sequence liveness message. Offline: five seconds without an accepted heartbeat; it describes connectivity. |
| Context / epoch / lease | Context binds boot, call, epoch, and sequence. Epoch invalidates earlier work. Lease is permission with a local expiry and scope; stale work cannot renew it. |
| RGB / depth / mask / calibration | RGB: color image. Depth: measured range. Mask: pixels belonging to one candidate. Calibration: measured sensor geometry/timing linking observations to coordinates. |
| Caster / mast | Caster: unpowered support wheel. Mast: enclosed mechanism raising the display; its raised position inhibits driving. |
| Fresh observation / robot frame | Fresh: acquired within the allowed age on the robot's monotonic clock. Robot frame: forward/right floor-plane coordinates; optical depth alone is not robot separation. |
| Qualified platform / stop envelope | Qualified: the selected physical profile has matching calibration and measured admission evidence. Stop envelope: measured delay, braking distance, and uncertainty bound used to admit a speed. |
| Guarded area / operator enable | Area: locally checked dry route and camera view excluding bathrooms. Held enable: supervised wired input required for movement; release stops travel. |
| Fixture / deployed profile | Fixture: synthetic or supported bench setup. Deployed: authenticated real-device integration; initial moving use remains supervised. |
| MoSCoW / verification | Must: release gate; Should: next priority; Could: optional; Won't: excluded this release. Verification: objective inspection, analysis, demonstration, or test; a design mapping is not a pass. |

<!-- PAGEBREAK -->

## 5. Functional requirements

Each row is independently checkable. A Should or Could feature may be deferred as a whole; if enabled, all applicable Must requirements and CON constraints still apply. Test IDs use the current [Test Plan v1.2](Test_Plan.md), TC-001-054, all Not Run. Slash-separated suffixes and ranges retain the TC prefix throughout.

| ID | Requirement statement | MoSCoW | Source story | Verification method |
| --- | --- | --- | --- | --- |
| REQ-01 | The system shall show the named caller and keep camera and microphone capture off until the resident explicitly accepts that particular call; decline or expiry shall create no capture grant. | Must | US-02; AC-01.1, AC-02.2 | TC-001: instrument capture for acceptance, decline, and expiry. |
| REQ-02 | The system shall revoke CALL and FOLLOW on End, and all application capture on Privacy, before processing later callbacks; release of Privacy shall restore zero grants. | Must | US-02; UC-01; D2 E06/E51 | TC-002: race revocation and late capture/target completions. |
| REQ-03 | The system shall admit following only with an accepted call, explicit Follow action, selected target, allowed area, held operator enable, stowed mast, and qualified platform; any missing gate shall reject every movement request. | Must | US-01, US-02, US-04; D2 Fig. 2 | TC-003: remove each gate; raised mast denies travel. |
| REQ-04 | The system shall keep an accepted call connected throughout a supervised 5 m requested transition, limit speed to the qualified cap and never above 0.2 m/s, and stop within 1 m of the resident. | Should | US-01; AC-01.2 | TC-004: measure route, cap, separation, and continuous media. |
| REQ-05 | The system shall latch FOLLOW off on target loss or ambiguity, make no automatic target substitution, and require a new selection and Follow action before resuming; a valid call shall continue while following is stopped. | Must | US-01, US-04; AC-01.3 | TC-005: crossing/loss; add same-position identity-swap vector. |
| REQ-06 | The system shall distinguish ringing, connected, declined, no answer, robot offline, ended, and failed; no answer occurs at 60 s without acceptance, and connected requires confirmed media. Offline shall include last-seen time and no health conclusion. | Should | US-03; UC-02; D1 call state | TC-006: inject outcomes and delayed terminal events. |
| REQ-07 | The system shall allow at most one ringing or connected attempt per robot and return the original attempt for a repeated caregiver/request ID; reuse for a different robot shall return a conflict. | Should | US-03; UC-02 preconditions; D1 I1 | TC-007: concurrency, identical retries, changed input, and failed writes. |
| REQ-08 | The system shall display camera, microphone, and following states as observed on, off, or unknown, and show stale caregiver status as stale after loss of its update connection. | Should | US-02, US-03; D2 ResidentView/CallStatus | TC-008: compare observed states; extend to stale app updates. |
| REQ-09 | The system shall provide local Stop and Privacy inputs operable from a seated position without standing or leaning out of the chair, each successfully reached and pressed in 3 of 3 attempts. | Must | US-05; D2 E01 | TC-009: seated reach, failed screen, and contact operation. |
| REQ-10 | The system shall let an authenticated metadata maintainer retrieve 1-200 diagnostic events by context, with time, component, outcome, and lost-entry count; invalid limits or unauthorized reads shall be rejected. | Could | US-03; D2 logging, derived support | TC-010: authenticated retrieval, event fields, bounds and denied reads. |

<!-- PAGEBREAK -->

## 6. Non-functional requirements

Timing is measured across the complete path with simultaneous calling and applicable following. NFR-03 is at least 4 of 5 users per task within 30 s after one introduction, scored once per user/task. REQ-09 independently requires seated Stop/Privacy reach in 3/3 tries. Participant permissions and the physical fixture must be approved before sessions; other provisional D2 numbers remain design targets until verified.

| ID | Requirement statement | MoSCoW | Source story | Verification method |
| --- | --- | --- | --- | --- |
| NFR-01 | The system shall show an admitted caller within 2 s of invitation and show Connected after confirmed acceptance/media or Declined after refusal within 2 s, in 20/20 trials per action at one robot, caregiver, and active call. | Should | US-02, US-03; AC-01.1, AC-02.1/2 | TC-011: timestamp input/result; 20 trials per action. |
| NFR-02 | The system shall require OIDC/PKCE, verified issuer/audience/expiry/subject and active pairing for remote call access; use HTTPS/WSS and encrypted WebRTC; and reject 100% of invalid-token, wrong-role and inactive-pair test requests. | Must | US-02, US-03; D2 D-NF04 | TC-012: negative access matrix and transport inspection. |
| NFR-03 | The system shall let at least 4 of 5 intended-user representatives independently complete each of Accept, Decline, Stop, Privacy and capture-state recognition within 30 s per task after one introduction, with zero unintended capture or movement grants. | Should | US-02, US-05; D2 PR-04, derived metric | TC-013: five-user task, time, rate and assistance observations. |
| NFR-04 | The system shall, on target loss, zero requested travel within 1 s, settle within 25 mm of the loss position, and hold speed below 5 mm/s for 1 s within 10 s on the selected physical profile. | Must | US-01, US-04; AC-01.3 | TC-014: independently measure loss delay and physical stop. |
| NFR-05 | The system shall reject targets at 200 ms age or earlier expiry, never refresh capture deadlines, limit commands to 100 ms, and fault on feedback older than 60 ms, even without new messages. | Must | US-01, US-04; D1 freshness; D2 I11 | TC-015: exact ages, frozen streams, and watchdog faults. |
| NFR-06 | The system shall restore zero CALL/FOLLOW grants after reboot, reconnect, sign-out or revocation; reject all old-context completions; and report offline after 5 s without an increasing 1 s heartbeat. | Must | US-02, US-03; AC-02.3; D2 D-NF05 | TC-016: restart, replay, revocation, and heartbeat faults. |
| NFR-07 | The system shall persist zero audio/video, masks, access tokens or SDP/ICE in application stores or backups, and clear volatile application media buffers on permission revocation. | Must | US-02, US-04; UC-01; D2 D-NF01 | TC-017: inspect storage/backups and buffer cleanup. |
| NFR-08 | The system shall bound diagnostic queuing to 256 events and storage to four 5 MB files; on saturation, drop/count ordinary entries and process Stop/Privacy without waiting for disk. | Could | US-03; D2 D-NF09 | TC-018: full queue/disk; inspect bounds and revocation ordering. |
| NFR-09 | The system shall purge call metadata older than the provisional 30-day limit and diagnostics older than 7 days from active stores and retained backups before real-user deployment. | Should | US-02, US-03; D2 retention proposals | TC-019: seed aged records; inspect purge and backup restoration. |
| NFR-10 | The system shall admit zero images above 2,073,600 pixels or either dimension above 1,920, candidate sets above 500, depth sets above 2,268 points, or serial frames above 4,096 bytes. | Could | US-01, US-04; D1 I7/I9; D2 I11 | TC-020: at-limit/oversize fixtures; inspect rejection and allocation. |

<!-- PAGEBREAK -->

## 7. MoSCoW summary

- **Must (10 of 20, 50%).** REQ-01, REQ-02, REQ-03, REQ-05, REQ-09; NFR-02, NFR-04, NFR-05, NFR-06, NFR-07. These gate resident authority, access, and enabled movement. The first milestone can remain stationary.
- **Should (7 of 20).** REQ-04, REQ-06, REQ-07, REQ-08; NFR-01, NFR-03, NFR-09. These complete the route, call feedback, performance, usability, and approved data lifecycle.
- **Could (3 of 20).** REQ-10; NFR-08, NFR-10. These follow the core journey; input validation and local stopping still apply.
- **Won't for version 1.2.** Stairs, wet-floor/bathroom operation or bathroom camera exposure; remote driving; unattended or free-floor balancing; automatic target reacquisition; call recording; emergency response, medical diagnosis or fall detection; medication dispensing; arms and pet care; general voice assistant, reminders, calendars, smart locks, bathroom audio check-ins, and background incoming iOS calls. Advisor proposals remain recorded for a later reviewed version; they do not enter this release through implementation alone.

## 8. Inherited constraints

CON-01 through CON-04 formalize the four themes in the [Week 3 constraints essay](Assignment_3/Constraints_Essay.md), currently reconstructed on November 29. The [later constraints essay](Constraints_Essay.md) and D2 supply the safety and provenance elaborations in CON-05 and CON-06. These are inherited restrictions, not a new budget or certification claim.

| ID | Inherited constraint | Acceptance evidence / owner |
| --- | --- | --- |
| CON-01 | Economic: hardware, power integration, repair access, hosting, identity, and relay costs must fit a team-approved total budget and recurring allowance; neither amount is yet approved. | TC-021: quotes and service estimates versus approved allowances. Liam; Austin for services. |
| CON-02 | Ethical: resident CALL and FOLLOW consent remain separate and local; no call recording, automatic restart, bathroom filming, or unapproved listening. | TC-022: consent, storage, and route-view checks. Austin and Gavin. |
| CON-03 | Security: authenticated paired identities and encrypted remote channels are required; fixture identities and loopback routing cannot be used as deployed access control. Local Stop/Privacy cannot depend on a remote service. | TC-023: access, transport, and network-independent stop. Austin. |
| CON-04 | Diversity and Cultural: resident use must not require a smartphone, remembered voice phrase, fine-motor gesture, or color-only cue; provide seated, plainly labeled controls and scalable readable text. | TC-024: accessible tasks and seated controls. Gavin and Liam. |
| CON-05 | Health and Safety: a supervised dry, guarded single-floor caster route; park clear of walkways. Qualify calibration, clearance, support and stopping; raise the enclosed mast only while stopped and inhibit raised driving. | TC-025: physical/route evidence and mast inhibition. Liam and Austin. |
| CON-06 | Legal and provenance: team MIT licensing does not clear third-party models, data, fonts, or SDKs. Participant work needs applicable university permission and informed consent; no product or medical certification is claimed. | TC-026: provenance and participant-approval review. Austin; Gavin for recruitment. |

<!-- PAGEBREAK -->

## 9. Assumptions and open questions

All dates below are current proposed review targets, not evidence that an earlier milestone was completed. Owners must record decisions and evidence before closing an item.

| ID | Assumption or open question | Owner | Recorded / target |
| --- | --- | --- | --- |
| Q-01 | One resident, paired caregiver, and active call define the initial workload. Confirm resident and route against the current two-drive-wheel/caster and enclosed-mast planning baseline; physical parts and qualification remain open. | Gavin and Liam; Austin for load | Nov 29 / Dec 2, 2026 |
| Q-02 | Approve the complete hardware budget and monthly hosting/relay allowance; measure assembled power, thermal behavior, stability, and repair access. No price or runtime promise is available. | Liam; Austin for hosting | Nov 29 / Dec 2, 2026 |
| Q-03 | Qualify RGB/depth, identity, clearance, capture-off, stopping and mast interlocks; resolve mast control/position feedback and approved drive-height limits before lift actuation. Offline masks and simulated stops do not close this item. | Austin and Liam | Nov 29 / Dec 2, 2026 |
| Q-04 | Usability mismatch resolved in TP-1.1: NFR-03 is 4/5 per task within 30 s; REQ-09 reach remains 3/3. Approve the physical fixture, participant permissions and retention/backup policy before execution. | Gavin and Austin; advisor review | Nov 29 / Dec 2, 2026 |
| Q-05 | Austin selected the November 29 M1-M8 implementation plan as the updated schedule baseline. Keep its task/milestone dates aligned with Test Plan v1.2; do not label it the recovered original Week 8 sheet. | Austin | Nov 29 / Dec 2, 2026 |
| Q-06 | Reconcile November 9 advisor proposals with the narrower D0-D2 baseline: reminders, fall detection, professional callers, voice/home control, and bathroom behavior need explicit scope decisions, stories, interfaces, and requirement versions. | All members with Andrea Vance | Nov 29 / Dec 2, 2026 |
| Q-07 | Send both current drafts and their matrix for advisor review and record resulting edits. The assignment's October 27 advance-send target is past; no evidence shows these drafts were sent then. | Austin coordinates; all members attend | Nov 29 / next review, proposed Dec 2, 2026 |

**Test-plan alignment.** All 54 cases remain Not Run. TC-005 already includes same-position identity swaps; TC-008 includes a dropped app-update feed. TC-013 uses 4/5 users per task within 30 s; seated 3/3 reach is a separate REQ-09 check. Test_Support fixes seeds, run records and execution gates. The two-case peer exchange is not yet completed; Austin chose submission without it, with no instructor waiver claimed.

**Priority and evidence discipline.** No safety constraint becomes optional because the full moving journey is a Should. A deferred component remains disabled until its applicable Must requirements and CON items pass. The initial 0.05 m/s candidate cap can be reduced or rejected by the measured stopping envelope; 0.2 m/s is an absolute upper limit, not a tested speed.

**Review provenance.** The [advisor record](Presentation/Advisor_Feedback.md) documents Andrea Vance's November 9, 2026 meeting with all three members. [Peer review notes](Design_Diagrams/Peer_Review_Notes.md) document Clare Hooper's October 26 feedback; this was peer review, not advisor approval. Technical Specification section 7 records how both informed this consolidation and which items remain open.

**Submission package.** Each member submits both PDFs with all three team names. Editable LaTeX and Markdown sources belong beside User_Stories.md; README section 3 links the pair. AI assisted with consolidation and LaTeX formatting; requirement ownership and acceptance remain with the team.
