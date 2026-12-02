# In-Home Assistive Robot

**Week 9 Schema and Technology Stack | November 11, 2026**  
Gavin Lamphier - Industrial Design; Liam Patel - Mechanical Engineering; Austin Heiss - Computer Science

This document consolidates D1's call schema and stack with D2's interface refinements and the Senior Design prototype evidence. It is a current reconstruction, not a claim that a Week 9 submission or production database already existed. Austin owns software/data; Gavin checks resident/caregiver meaning and accessibility; Liam checks sensing/platform records. Their component reviews remain to be recorded.

## Schema and purpose

The D1 relational model has four entities. Robot and Caregiver have a many-to-many relationship through Pairing; one Pairing owns zero or more CallAttempts. Each attempt belongs to exactly one robot/caregiver pair. Pairing is call eligibility, while current resident CALL/FOLLOW consent remains local and volatile. [D1 section 2 and entity diagram](Design_Diagrams/D1_Detailed_Design.pdf).

| Entity / field | Type | Key, nullability and rule | Purpose |
| --- | --- | --- | --- |
| Robot.robot_id | Text | PK; 1-64 allowed ASCII ID characters | Enrolled robot identity |
| Robot.last_seen_utc | UTC text or null | Latest accepted heartbeat; RFC 3339 | Display online age, not location |
| Robot.last_sequence | Integer or null | 0..2^63-1; increasing within authenticated session | Reject repeated/out-of-order heartbeats |
| Caregiver.caregiver_id | Text | PK; identity-provider subject | Account identity without local password |
| Caregiver.display_name | Text | 1-80 characters | Show named caller before acceptance |
| Pairing.robot_id | Text | Composite PK; FK to Robot | Associate account with robot |
| Pairing.caregiver_id | Text | Composite PK; FK to Caregiver | Associate robot with account |
| Pairing.active | Boolean | True/false; inactive denies new call access | Revoke eligibility without erasing old calls |
| CallAttempt.call_id | UUID text | PK; canonical UUID | Identify one attempt |
| CallAttempt.robot_id | Text | Composite FK with caregiver_id to Pairing | Preserve owner robot |
| CallAttempt.caregiver_id | Text | Composite FK with robot_id to Pairing | Preserve owner account |
| CallAttempt.request_id | UUID text or null | Unique with caregiver_id when supplied | Deduplicate retried start |
| CallAttempt.status | Enum text | ringing, connected, declined, no_answer, offline, ended, failed | Truthful communication outcome |
| CallAttempt.created_utc | UTC text | Required RFC 3339 | Attempt creation |
| CallAttempt.accepted_utc | UTC text or null | Null until resident acceptance | Distinguish acceptance from transport connection |
| CallAttempt.ended_utc | UTC text or null | Null until closure | Terminal outcome time |

## Integrity and lifecycle

Index calls on `(robot_id, created_utc)`; keep `(caregiver_id, request_id)` unique. A partial unique index on robot_id for ringing/connected calls admits only one active attempt per robot. Start/end/outcome transitions are transactional. A repeated request returns the original result; a retry ID reused with different input is a conflict. Decline and other terminal outcomes never become connected after a delayed event. On restart, active attempts close as failed and the robot remains offline until a fresh authenticated session/heartbeat.

Only the call service opens the SQLite file. Audio/video, access tokens, passwords, masks, medical information and resident trajectories do not belong in this schema. The proposed 30-day call history requires a tested purge and backup policy; an inactive pair is pruned only after dependent records are removed. Engineering configuration is a separate versioned local record, and seven-day diagnostic metadata is a separate bounded store. [Privacy inventory and deletion limits](Ethics_Statement.md).

## Consent and transient contracts

D2 Context binds boot UUID, call UUID, epoch and sequence. CallLease adds audio/video scopes, local expiry and environment revision; FOLLOW and target selection have a separate epoch. Sensor/frame buffers, masks, SDP/ICE and media remain bounded volatile data. No stored pairing, call record or model result restores permission after reboot/revoke. D1's optical-depth TrackRecord remains offline with motion_authorized=false; D2 RobotTargetV2 requires a qualified producer in calibrated robot coordinates, which has not been established. [D2 section 2](Design_Diagrams/D2_Detailed_Design.pdf).

<!-- pagebreak -->

## Technology stack

The table distinguishes **observed** local source, **reported** Space artifacts, **proposed** D1/D2 integrations and **research alternatives**. These categories prevent a prototype runtime version from becoming an invented production version. A version marked unpinned must be fixed in manifests/lockfiles before integration or release.

| Layer | Technology / version evidence | Status and owner | Reason and boundary |
| --- | --- | --- | --- |
| Local call bench | Node; package 0.1.0; Node 23.7.0 in its README, engines >=22.5 | Observed local source; Austin | Native HTTP/SSE, crypto and optional node:sqlite; no npm dependencies declared. Loopback only. |
| Browser media/UI | Native WebRTC, HTML/CSS/JavaScript; exact Chrome build unrecorded here | Observed source; Austin/Gavin | Generated test media on one Mac; physical camera/mic, LAN and remote deployment unqualified. |
| One-shot reminders | Node 24.22.1 tested; native SQLite worker; extended package revision in Space | Reported separate artifact; Austin/Gavin | Exact-version resident approval, one future occurrence, explicit sharing and truthful self-report. Not a replacement for D1 call schema. |
| Robot application | Python, version unpinned | Proposed D1/D2; Austin | Typed local adapters and consent/control contracts; keep blocking work outside control deadlines. |
| Call API/signaling | FastAPI, Uvicorn, Pydantic; unpinned | Proposed D1; Austin | HTTP/WSS, strict validation and transactional outcome state machine. Not the current Node bench. |
| Database | SQLite, product version unpinned | Proposed call service; Austin | Single-server relational constraints; compare PostgreSQL only if measured scale requires it. |
| Identity | Keycloak + Authlib, unpinned | Proposed; Austin | OIDC/PKCE, issuer/audience/expiry/subject checks and scoped pairing. Fixture role labels are not this integration. |
| Caregiver companion | Swift/SwiftUI, SDK versions unpinned | Proposed; Austin/Gavin | Native system sign-in, Keychain refresh storage, scalable text/VoiceOver. No complete mobile call validation. |
| Baseline perception | PyTorch/TorchVision masks; NumPy optional; versions/weights unpinned | Offline experiments; Austin | Code license differs from weight/data rights. CPU timing does not establish onboard real-time performance. |
| SAM tracking direction | SAM3 family; direct Meta sam-3.1 route documented in research; exact selected provider/version unpinned | Research/integration candidate; Austin | Selected masks are not identity, depth or movement authority. Upload retention and result freshness need route-specific checks. |
| Simulation/reference | MuJoCo; Open Beni source/model/checkpoint references | Separate research artifacts; Austin/Liam | Reproduction and bounded experiments only; asset licenses and hashes must follow the exact artifact. No hardware release claim. |
| Motion platform | Dedicated local controller over bounded USB serial; board/firmware unselected | Proposed D2; Liam/Austin | Local watchdog, sequence/boot/expiry checks, feedback and separately qualified caster/balancing profiles. |
| Application compute | Existing computer for bench; Pi/Jetson/nearby-host comparisons | Alternatives, not purchase decisions | Choose from concurrent workload, encoding, thermal, mass and power measurements. |
| Hosting/network | Ubuntu VM, HTTPS/WSS, optional relay; provider/build unselected | Proposed; Austin | Authenticated outbound robot signaling; no insecure fallback. Loopback ICE rewriting cannot be reused on a LAN. |
| Middleware/inference runtimes | ROS 2, ONNX Runtime or MNN | Research alternatives only | Add only for a concrete integration need and measured compatibility. They are not adopted dependencies here. |

## Current evidence and next integration

The inspected local call package is at `/Users/austinheiss/Documents/BeniResearch/stationary_call_20261109`. Its README and manifests identify eight generated-media calls, a native-module-only package and an imported fixture authority. The [Space integration record](https://chatgpt.com/space/page_b31b04e23e38819192c67c4f3e8c14a8) separately reports the newer routine extension and its checks; that package was not represented as installed in this repository. Its call/routine authority, presence and durable routine records must not be silently merged into D1's call service model.

Continue with one canonical authority and a narrow robot adapter; preserve behavior across a later framework port. Local Stop/Privacy, capture ownership and deadline checks remain onboard. Offboard inference returns observations/proposals bound to original capture IDs, not raw motor commands. Synchronous optional terminal-call journaling on the Node event loop is a recorded gap; changing frameworks alone does not resolve it. [Runtime implementation research](https://chatgpt.com/space/page_7f00ad6b2bb08191b36b80c1efc7dbe6).

## Cross references and approval

The [ethics statement](Ethics_Statement.md), [NOTICE](NOTICE.md) and [constraints essay](Constraints_Essay.md) use this same baseline. Austin confirms team ownership of the architecture/model/priorities/rationale. This consolidation selects no new architecture or hardware; owner review, deployed settings and individual signatures remain separate evidence.

<!-- pagebreak -->

**December 2 reconciliation:** [Current D0-D2](Design_Diagrams/Final_Design_Baseline.md) and [forward/reverse matrix](docs/assignment10/Traceability_Matrix.md) provide the current caster/mast component allocation. Earlier base alternatives are historical. Requirement and test IDs/thresholds remain unchanged.

## Week 9 requirement-to-test traceability

Reconciled with Requirements_Document.md v1.2 and Technical_Specification.md section 6. TC-001-TC-026 preserve that specification's reserved requirement order; TC-027-TC-054 add edge and complementary cases. See [Test Plan](Test_Plan.md) / [PDF](Test_Plan.pdf) / [LaTeX](Test_Plan.tex). Every Must has at least three protocols. Prior D2 US/AC/D-NF IDs remain source links in the requirements document; this crosswalk uses the stable IDs. No result is implied.

| Requirement ID | Priority | Metric | Test Case |
| --- | --- | --- | --- |
| REQ-01 | Must | M01, M06 | TC-001, TC-011, TC-027, TC-028, TC-029 |
| REQ-02 | Must | M04, M06 | TC-002, TC-008, TC-039, TC-043 |
| REQ-03 | Must | M06, M11, M14 | TC-003, TC-025, TC-040, TC-051, TC-052 |
| REQ-04 | Should | M03 | TC-004, TC-034, TC-035 |
| REQ-05 | Must | M04, M05 | TC-005, TC-014, TC-037, TC-041 |
| REQ-06 | Should | M01, M02 | TC-006, TC-027, TC-031, TC-032, TC-033 |
| REQ-07 | Should | M08 | TC-007, TC-030, TC-048 |
| REQ-08 | Should | M06, M07 | TC-008, TC-013, TC-024 |
| REQ-09 | Must | M06, M07 | TC-009, TC-024, TC-038 |
| REQ-10 | Could | M08, M09 | TC-010 |
| NFR-01 | Should | M01 | TC-001, TC-011, TC-027, TC-030, TC-031 |
| NFR-02 | Must | M08 | TC-012, TC-023, TC-042 |
| NFR-03 | Should | M07 | TC-009, TC-013, TC-024 |
| NFR-04 | Must | M04 | TC-005, TC-014, TC-036, TC-040 |
| NFR-05 | Must | M05, M15 | TC-015, TC-036, TC-037, TC-041 |
| NFR-06 | Must | M02, M06 | TC-002, TC-016, TC-032, TC-033, TC-042, TC-043 |
| NFR-07 | Must | M06, M09 | TC-002, TC-008, TC-017, TC-039 |
| NFR-08 | Could | M09 | TC-018, TC-048 |
| NFR-09 | Should | M09, M10 | TC-017, TC-019, TC-039 |
| NFR-10 | Could | M16 | TC-020 |
| CON-01 | Constraint | M11, M12 | TC-021, TC-046, TC-047 |
| CON-02 | Constraint | M06, M09, M14 | TC-002, TC-017, TC-022, TC-039 |
| CON-03 | Constraint | M06, M08 | TC-012, TC-023, TC-040, TC-042 |
| CON-04 | Constraint | M07 | TC-009, TC-013, TC-024 |
| CON-05 | Constraint | M04, M11, M13, M14 | TC-003, TC-025, TC-036, TC-040, TC-044, TC-045, TC-049, TC-050, TC-051, TC-052 |
| CON-06 | Constraint | M17 | TC-026, TC-053, TC-054 |

## Technical specification test-planning log (mirror)

| Version / date | Scope | Change | Review status |
| --- | --- | --- | --- |
| TP-1.0 / November 29, 2026 | Test register | Reconciled reserved TC-001-TC-026 and added TC-027-TC-054. Added M01-M17, trials/environment and dated Planning M1-M8 mapping. No requirement ID, priority or threshold is renumbered. Original technical-specification log records the same change. | Component/advisor review and execution pending. |
| TP-1.1 / November 29, 2026 | Submission reconciliation | M07/TC-013 now use NFR-03 4/5 users per task within 30 s; reach stays 3/3. REQ-07 adds existing TC-030 retry coverage; no TC IDs change. Fixed environment/run records and current M1-M8 schedule are documented; peer exchange remains not yet exchanged, submitted without it by team decision. | Written plan updated; execution/physical qualification pending. |
