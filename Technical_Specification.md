# In-Home Assistive Robot - Technical Specification

## 1. Version and change log

| Version | Date | Change | Author |
| --- | --- | --- | --- |
| 1.0 | November 29, 2026 | Consolidate D0-D2 interfaces, stack, constraints, and complete requirements traceability; separate proposed scope from baseline. | Gavin Lamphier, Liam Patel, Austin Heiss; AI-assisted draft |
| TP-1.0 | November 29, 2026 | Reconcile Test Plan v1.0 TC-001-054; shared protocols cover each Must at least three times. M01-M17 and proposed schedule remain planning evidence, not results. | Austin Heiss coordinates; AI-assisted test-plan draft |
| 1.1 / TP-1.1 | November 29, 2026 | Align M07/TC-013 to NFR-03 4/5 per task within 30 s; retain REQ-09 reach 3/3. Add TC-030 retry coverage to REQ-07; IDs unchanged. Add fixed environment/run records, revised M1-M8 schedule and the explicit uncompleted peer-exchange exception. | Austin Heiss |
| 1.2 / TP-1.2 | December 2, 2026 | Reconcile current caster/mast D0-D2, exact component names, consent policy and Assignment 10 traceability. IDs, priorities and acceptance thresholds unchanged; all tests Not Run. | Austin Heiss; AI-assisted consolidation |

**Traced baseline:** [Requirements Document](Requirements_Document.pdf) **version 1.2, December 2, 2026**, including REQ-01-REQ-10, NFR-01-NFR-10, and CON-01-CON-06. Its section 4 is the shared domain glossary. Changes to this baseline require matching version and traceability updates. Team and advisor review of this consolidation is pending.

## 2. Architecture summary

**Current diagram authority:** [Final D0-D2 baseline](Design_Diagrams/Final_Design_Baseline.md) / [PDF](Design_Diagrams/Final_Design_Baseline.pdf), version 1.2. It supersedes earlier base-selection alternatives and uses the same eight component names as this specification. [Full forward/reverse matrix](docs/assignment10/Traceability_Matrix.md). Earlier detailed PDFs are retained as history, not competing platform choices.

The [D0 block and data-flow diagrams](Design_Diagrams/D0_High_Level_Design.pdf) define a caregiver iOS app, call server, identity service, resident controls, robot call manager, media, selected-person tracking, motion control, and the custom physical platform. [D1](Design_Diagrams/D1_Detailed_Design.pdf) owns the call database and v1 API. [D2](Design_Diagrams/D2_Detailed_Design.pdf) adds explicit permission, capture, area, command, and fault contracts. The current Final D0-D2 baseline reconciles those detailed contracts with the selected caster/mast profile; use it for current diagrams and component allocation.

The proposed deployment has a foreground SwiftUI caregiver app; one HTTPS/WSS call service on an Ubuntu VM with SQLite opened only by that service; a Keycloak identity integration; robot-local application/perception and media adapters; and a dedicated local movement controller over USB serial. WebRTC carries encrypted audio/video directly or through an explicitly configured relay. The [current hardware/implementation plan](Project-Description.md) selects two powered front wheels, rear caster, a 350 by 300 mm body and enclosed powered 7-inch display mast. Raising is stopped-only; raised driving is inhibited. Parts, host sizing, versions and relay remain unqualified or unpinned.

A signed-in, actively paired caregiver requests a call. The server sends a named invitation to the robot. Only the resident's acceptance creates a current local capture lease; the robot then binds that accepted context for authenticated media signaling. Confirmed media changes the durable call outcome to connected. Call metadata stays on the server; images, audio, masks, and signaling stay in bounded volatile buffers.

Following is independently requested and selected locally. Fresh, calibrated robot-frame observations pass through area, identity, clearance, operator-enable, and platform-qualification checks before expiring travel requests reach the controller. Wired Stop/Privacy and local watchdogs override queued work. Tracking loss stops following while preserving a valid call; Privacy, area failure, or session revocation also close application capture. An unknown physical state is reported as unknown.

**Implementation position.** D2 reports eight same-machine generated-media Node/HTTP-SSE/WebRTC calls and offline perception experiments. Those are a bench baseline, not a deployed FastAPI/Keycloak/SwiftUI system or qualified moving robot. Preserve one writable authority and behavior across a later adapter port. Liam owns CAD, fabrication, power, fixtures, and movement evidence; Gavin owns interaction/accessibility; Austin owns software and integration with Liam.

<!-- PAGEBREAK -->

## 3. Interfaces and data formats

### 3.1 Component boundaries

I1-I16 retain D0's connection IDs; the current mechanical overlay is logged in section 7. This table gives inputs, outputs, format/protocol, and failure behavior at every boundary; subsections 3.2-3.4 refine the records and API. All gates are restrictive on missing or uncertain evidence.

| ID / boundary | Inputs and outputs | Format / protocol | Error behavior |
| --- | --- | --- | --- |
| I1 App / server | In: robot/action/request ID or call ID plus bearer header. Out: CallStatus. | Strict JSON; HTTPS and WSS updates; D1 v1. | 400/401/403/404/409/503; lost updates show stale, never connected by inference. |
| I2 Server / call manager | In: heartbeat/event. Out: invite/cancel. | JSON; authenticated WSS robot session, 1 s heartbeat. | INVALID_MESSAGE/STALE_CALL; 1008/1011 close; 5 s silence gives offline. |
| I3 Controls / call manager | In: Context, action, optional target. Out: authority/view snapshot. | Typed local act() call. | Reject invalid, denied, or stale action; no grant on failure. |
| I4 Controls / motion | In: Stop/Privacy, guard, held enable. Out: restrictive contact state. | Direct wired contacts; supervised fixture. | Open/broken/fault contact revokes relevant scope; closing never rearms. |
| I5 Call manager / media | In: CallLease or null. Out: MediaState/CaptureState. | Typed local permission/status call. | Revoke before cleanup; close shared capture; off requires feedback, else unknown. |
| I6 Call manager / motion | In: FOLLOW grant or stop. Out: requested/settled/fault/unknown. | Typed local context/area-bound request. | DENIED/STALE/UNQUALIFIED/FAULT; stop is idempotent. |
| I7 Tracking / motion | In to motion: RobotTargetV2; out: admitted/denied. | Typed local robot-frame observation with expiry. | Optical-Z v1 stays offline; lost/stale/ambiguous target latches stop. |
| I8 Call manager / tracking | In: permission, target, selection epoch. Out: tracking status. | Typed local record. | Revoke cancels buffers/results; loss requires explicit reselection. |
| I9 Platform / tracking | In: sensor/buffer read. Out: RGB/depth handles, times, calibration. | Bounded local buffers and SensorObservation. | Missing/expired handle STALE; no grant DENIED; bad calibration UNQUALIFIED. |
| I10 Platform / media | In: capture lease/close. Out: media buffers and observed device state. | Local camera/audio/display drivers. | UNAVAILABLE/FAULT; uncertain closure reports unknown and blocks recovery. |
| I11 Motion / platform | In: DriveCommand/stop/sync. Out: MotionObservation/Result. | USB serial, line-delimited JSON, <=4,096 bytes/frame. | Bad/stale frame rejected without lease renewal; link loss expires locally. |
| I12 Media / app or relay | In/out: encoded audio/video; SDP/ICE separately. | Encrypted WebRTC; participant-authenticated v2 WSS signaling. | Failed relay/negotiation ends attempt; no insecure fallback or automatic redial. |
| I13 App / identity | In: system authorization + PKCE. Out: subject/token/expiry. | HTTPS OIDC; refresh credential in Keychain. | Failed sign-in blocks calls; no embedded app secret or custom password store. |
| I14 Server / identity | In: token and robot ID. Out: scoped Principal. | HTTPS validation/introspection adapter. | Invalid 401; inactive pairing 403; provider failure 503. |
| I15 Resident / controls | In: accept/decline/Follow/Stop/End/Privacy. Out: caller and states. | Touch or accessible switch; text/sound/status cues. | Unsupported input grants nothing; reachable alternative and uncertainty shown. |
| I16 Caregiver / app | In: Call/End. Out: outcome, age, audio/video. | Foreground native interaction; I1/I12 behind it. | Duplicate taps suppressed; disconnect/background ends initial workflow. |

<!-- PAGEBREAK -->

### 3.2 Shared records and persistence

**Mast boundary (current plan).** Local raise/lower requests require stopped feedback; drive admission requires verified stowed position. Missing position/stop evidence denies both actions. Motor protocol, travel limits and position sensing are unresolved: lift actuation stays disabled pending its platform contract and qualification (Q-03; CON-05).

**Wire rules.** Strict UTF-8 JSON rejects unknown/duplicate keys and nonfinite numbers. ID: 1-64 ASCII letters/digits/underscore/hyphen; UUID: canonical text; uint: 0..2^63-1. Durable times are RFC 3339 UTC; acquisition/deadlines use local monotonic time. HTTP error: `{"error":{"code":text,"message":text}}`. Local Result: `{ok:true,value:T}` or `{ok:false,code:Code,message:text}`; never echo secrets or media.

| Record / store | Required fields and rules |
| --- | --- |
| Context / CallLease | Context: boot UUID, call UUID or null only when idle, epoch:uint, sequence:uint. Lease adds audio/video booleans, expires_ms:uint, environment_revision:uint. Revocation invalidates epoch before asynchronous cleanup. |
| CallStatus / event | Status: call_id UUID, status ringing/connected/declined/no_answer/offline/ended/failed, last_seen UTC or null. Robot event: type=event, call_id, event ACCEPTED/DECLINED/MEDIA_CONNECTED/MEDIA_FAILED/ENDED. Heartbeat: type=heartbeat, increasing sequence. |
| Robot / Caregiver / Pairing | Robot PK robot_id, nullable last_seen_utc/last_sequence. Caregiver PK caregiver_id, display_name 1-80 characters. Pairing composite PK/FKs robot_id+caregiver_id, active:boolean. Identity provider owns passwords. |
| CallAttempt | PK call_id; composite FK robot_id+caregiver_id to Pairing; request_id UUID/null; status enum; created_utc required; accepted_utc/ended_utc nullable. Unique caregiver_id+request_id; partial unique robot_id for ringing/connected; index robot_id+created_utc. Transactions serialize starts/outcomes. |
| RobotTargetV2 / DriveCommand | Target binds Context, selection, original capture/expiry, calibrated forward/right metres, uncertainty, identity/clearance evidence. D1 TrackRecord is optical Z and motion_authorized=false. DriveCommand binds Context, selection_epoch, sequence, environment_revision, v_m_s, turn_deg_s, expires_ms; v<=qualified cap<=0.2 m/s, turn -30..30 degrees/s, lifetime<=100 ms. |
| Sensor / motion / capture observations | SensorObservation binds frame, oldest RGB/depth capture time, boot-bound buffer handles and calibration. RGB uint8 HxWx3; D1 image/candidate/depth bounds apply. MotionObservation includes controller boot, sample time, measured speed/turn, guard/support/path states and fault. CaptureState reports camera/mic on/off/unknown. Null clearance/support is never ready. |

### 3.3 Supporting boundaries and failure rules

**Notifications:** `announce(Context,caller,deadline)` returns shown/sounded/canceled/failed/unknown through I15; idempotent `cancel(Context)` cancels queued work. Invalid input gives INVALID_INPUT, old context STALE, unavailable output UNAVAILABLE. End/decline/Privacy cancel announcements.

**Configuration/area:** `loadConfig(bytes<=65536)` and `apply(config,expectedRevision)` exchange versioned local JSON; errors are INVALID_INPUT, BUSY for active capture/motion, STALE revision, or UNQUALIFIED profile. Local `armArea` requires dry-route, barrier, view, support, boot/revision and expiry checks. Guard fault/expiry revokes capture/FOLLOW. Remote callers cannot authorize an area.

**Diagnostics:** `record(Event)` returns queued/dropped; `read(Context,limit)` returns events/lost. Errors: INVALID_INPUT limit, DENIED access, UNAVAILABLE storage with loss count. Metadata only; logging cannot delay revocation. A failed CallAttempt transaction instead returns 503.

<!-- PAGEBREAK -->

### 3.4 API endpoints and execution rules

Endpoint inputs/outputs inherit section 3.2. Bearer credentials are headers, never JSON fields. Native and robot clients authenticate socket setup. HTTP validation errors map to 400; WebSocket policy/internal failures close 1008/1011.

| Endpoint / protocol | Inputs, outputs, and errors |
| --- | --- |
| POST /v1/call-commands; HTTPS | JSON robot_id, action=start/end; optional start request_id; required end call_id -> CallStatus. New online start 202, otherwise 200. Errors: 400 malformed, 401 token, 403 pairing, 404 missing, 409 active/retry conflict, 503 identity/database. |
| GET /v1/calls/{call_id}; HTTPS | UUID and authorized pairing -> 200 CallStatus. Errors: 400/401/403/404/503 as above. |
| /v1/calls/{call_id}/updates; WSS | Authorized subscription -> immediate CallStatus and changes. Close 1008 unauthorized, 1011 service failure; disconnect marks status stale. |
| /v1/robots/{robot_id}/session; WSS | Robot-bound token; heartbeat/event -> invite/cancel. Invite: call_id, caller_name, expires_utc. Error frame INVALID_MESSAGE/STALE_CALL; close 1008 policy, 1011 storage. |
| POST /v2/calls/{call}/binding; HTTPS | Enrolled robot: action bind/revoke + accepted Context -> 200 {context,active}. Exact repeats idempotent. Errors 400/401/403/404/409/503; stale revoke cannot remove newer context. |
| /v2/calls/{call}/signal; WSS | Authorized participant binding + Context, type offer/answer/ice/close, body -> routed signaling. SDP<=65,536 bytes, ICE<=4,096 bytes, <=128 queued candidates. Invalid/overflow 1008; internal 1011; timeout fails call. |

**Lifecycle.** No acceptance by 60 s gives no_answer. ACCEPTED remains ringing until MEDIA_CONNECTED; the provisional 2 s setup deadline fails unconfirmed media. Increasing heartbeats alone refresh last-seen; 5 s silence gives offline. Terminal calls never revive. Restart fails active attempts and requires a fresh robot session and acceptance; reconnect never redials.

## 4. Technology stack

Inherited choices below require pinned manifests and review before deployment. [Week 9](Week_09_Schema_and_Stack.md) and D1/D2 retain alternatives/provenance.

| Layer | Choice / position | Justification tied to baseline |
| --- | --- | --- |
| Current call bench | Node, HTTP/SSE, browser WebRTC; fixture experiment | One authority preserves consent/outcomes (REQ-01/06; NFR-06); fixtures only (CON-03). |
| Product API / storage | Python, FastAPI/Uvicorn/Pydantic; SQLite | Transactional outcomes/retries (REQ-06/07); one-server cost scope (CON-01). |
| Identity / transport | Keycloak + Authlib; HTTPS/WSS; WebRTC | Paired identity and encrypted access (NFR-02; CON-03). |
| Caregiver app | Swift/SwiftUI; foreground first | Accessible native calling/status (REQ-06/08; CON-04). |
| Perception / simulation | Python, TorchVision/NumPy; MuJoCo; SAM research separate | Selected masks/geometry (REQ-05; NFR-05); offline outputs cannot drive (CON-05/06). |
| Robot / controller | Local application + USB-serial controller; board/compute unselected | Local gates, watchdogs and measured stop (REQ-03; NFR-04/05; CON-05). |
| Hosting / fabrication | Proposed Ubuntu VM/optional relay; custom chassis and mounts | Measured load, fit, power and cost (NFR-01; CON-01/05/06). |

<!-- PAGEBREAK -->

## 5. Known constraints

This table restates every CON item from Requirements Document v1.2 and its implementation consequence. Constraints are binding even when their associated feature is deferred.

| ID | Restriction and what it forces or rules out |
| --- | --- |
| CON-01 | Full-system and recurring cost approval remains open. Requires quoted compute/sensors/controls/power/repair access plus hosting/relay; rules out a budget-compliance or battery-runtime claim from component price/rating alone. |
| CON-02 | Separate local CALL/FOLLOW and no recording. Forces one capture owner for media/tracking, epoch-first revoke, volatile buffers and screened bathroom views; rules out silent viewing, automatic resume, or substitute ambient listening. |
| CON-03 | Paired authenticated remote access and local revocation. Forces PKCE/token checks, protected credentials, encrypted channels, deployed-profile validation and network-independent contacts; rules out fixture-role and insecure fallback deployment. |
| CON-04 | Accessible seated operation without resident smartphone or voice-memory dependence. Forces plainly labeled scalable text, non-color-only states, reachable switch alternative and observed tasks; rules out treating screen size or voice alone as access evidence. |
| CON-05 | Guarded, supervised dry-floor caster movement. Forces area permit, enable, clearance, feedback and measured stopping, plus stopped-only mast raising and raised-drive inhibition; rules out stairs, wet/bathroom routes, balancing and unattended trials. |
| CON-06 | Exact-asset provenance and applicable participant permission. Forces dependency/model/data/font notices, documented approval and consent before recruitment; rules out redistributing uncleared material or claiming certification. |

**Physical admission.** D2's initial speed candidate is at most 0.05 m/s. Admit a profile only if its measured loss-to-brake delay t_loss, braking distance d_brake(v), and margin satisfy `v*t_loss + d_brake(v) + margin <= 0.025 m`. Include sensing age, scheduling, transport, clock uncertainty and expiry; record peak excursion separately. No qualifying speed means movement remains disabled. Qualify the caster brake/hold and power-loss response. D2's supported-balancing branch is historical comparison, outside the current build.

**Controller timing and clocks.** D2 proposes a 10 ms supervisory tick, 20 ms feedback, 60 ms feedback-age fault, and 100 ms command expiry. USB clock mapping uses offset interval [C-H2,C-H1], rejects round trips above 10 ms or mappings above 1 s old, and translates deadlines conservatively with drift margin. Missing mapping disarms; malformed or duplicate frames never renew a lease. Load and physical tests remain open.

**Privacy and data lifecycle.** Camera/microphone off requires both driver and gate confirmation; uncertain closure shows unknown. Stop-related independent depth/encoder feedback remains separate. The provisional 30-day call history, 7-day diagnostics and bounded log storage need an approved purge/backup policy. These proposals cannot justify retaining household media.

**Outstanding integration.** The real depth component needs carrier/host, RGB synchronization and measured calibration. Selected identity continuity, independent clearance, physical capture gating, mast travel/control/feedback, final geometry, power/thermal behavior, and hosted authentication/relay are unresolved. Hardware and deployment versions are not fabricated here. The current [implementation plan](Planning/README.md) and [Test Plan v1.2](Test_Plan.md) are available; the November 29 M1-M8 plan is the selected schedule baseline (Q-05); expanded advisor scope remains Q-06.

<!-- PAGEBREAK -->

## 6. Traceability matrix

All 26 Requirements v1.1 IDs appear once. **Designed** = specified; **In progress** = partial work; **Planned** = pending; none means verified. TC prefixes apply across slash-separated suffixes/ranges in the [54-case plan](Test_Plan.md). Open implementation/vector gaps remain in section 5 and Requirements section 9.

| Req ID | Description | Design Component (current D2) | Status | Test Case |
| --- | --- | --- | --- | --- |
| REQ-01 | Accept before capture | Resident controls; Call manager; Audio/video calling | In progress | TC-001, TC-011, TC-027, TC-028, TC-029 |
| REQ-02 | End/Privacy revocation | Call manager; Audio/video calling; Person tracking; Motion control | In progress | TC-002, TC-008, TC-039, TC-043 |
| REQ-03 | Admit gated following only | Call manager; Motion control; Robot platform | Designed | TC-003, TC-025, TC-040, TC-051, TC-052 |
| REQ-04 | Connected 5 m transition | Person tracking; Motion control; Audio/video calling | Designed | TC-004, TC-034, TC-035 |
| REQ-05 | Target-loss latch; no swap | Person tracking; Motion control | In progress | TC-005, TC-014, TC-037, TC-041 |
| REQ-06 | Truthful call outcomes | Call server; Call manager; Caregiver app | In progress | TC-006, TC-027, TC-031, TC-032, TC-033 |
| REQ-07 | One call; retry deduplication | Call server; Caregiver app | Designed | TC-007, TC-030, TC-048 |
| REQ-08 | Observed state and stale labels | Resident controls; Caregiver app; Audio/video calling | Designed | TC-008, TC-013, TC-024 |
| REQ-09 | Seated Stop/Privacy reach | Resident controls; Robot platform | Designed | TC-009, TC-024, TC-038 |
| REQ-10 | Bounded diagnostic retrieval | Call manager; Call server | Designed | TC-010 |
| NFR-01 | Two-second caller/outcome timing | Call server; Call manager; Audio/video calling; Resident controls | Designed | TC-001, TC-011, TC-027, TC-030, TC-031 |
| NFR-02 | Authenticated encrypted access | Call server; Caregiver app; Audio/video calling | Designed | TC-012, TC-023, TC-042 |
| NFR-03 | 80% task success; 30 s | Resident controls; Caregiver app | Planned | TC-009, TC-013, TC-024 |
| NFR-04 | Measured physical loss stop | Motion control; Robot platform | Designed | TC-005, TC-014, TC-036, TC-040 |
| NFR-05 | Freshness and watchdog limits | Person tracking; Motion control; Robot platform | In progress | TC-015, TC-036, TC-037, TC-041 |
| NFR-06 | No resume; five-second offline | Call manager; Call server; Caregiver app | In progress | TC-002, TC-016, TC-032, TC-033, TC-042, TC-043 |
| NFR-07 | No stored media or secrets | Audio/video calling; Person tracking; Call server | Designed | TC-002, TC-008, TC-017, TC-039 |
| NFR-08 | Bounded nonblocking logs | Call manager; Call server | Designed | TC-018, TC-048 |
| NFR-09 | Retention and backup purge | Call server; Call manager | Planned | TC-017, TC-019, TC-039 |
| NFR-10 | Bounded sensor/serial input | Person tracking; Motion control; Audio/video calling | Designed | TC-020 |
| CON-01 | Full cost/power/repair allowance | Robot platform; Call server | Planned | TC-021, TC-046, TC-047 |
| CON-02 | Resident authority and privacy | Call manager; Audio/video calling; Person tracking | Designed | TC-002, TC-017, TC-022, TC-039 |
| CON-03 | Secure deployment; local stop | Call server; Caregiver app; Motion control | Designed | TC-012, TC-023, TC-040, TC-042 |
| CON-04 | Accessible resident interaction | Resident controls; Caregiver app; Robot platform | Designed | TC-009, TC-013, TC-024 |
| CON-05 | Qualified guarded indoor motion | Robot platform; Motion control; Call manager | Designed | TC-003, TC-025, TC-036, TC-040, TC-044, TC-045, TC-049, TC-050, TC-051, TC-052 |
| CON-06 | Provenance and participant consent | Robot platform; Call server; Person tracking; Resident controls | Planned | TC-026, TC-053, TC-054 |

<!-- PAGEBREAK -->

## 7. Record of advisor review

**Recorded meeting:** November 9, 2026, 50 minutes on Microsoft Teams; Andrea Vance with Austin Heiss, Gavin Lamphier, and Liam Patel. The team walked through its presentation and discussed home-care needs. The [meeting record and F1-F18 action log](Presentation/Advisor_Feedback.md) is the evidence for this review; it is not approval of these November 29 documents.

| Discussion / source | Changes reflected in this version | Remaining work / owner |
| --- | --- | --- |
| Low base, tripping, and seated screen/control access; F1/F2/F4 | CON-04/05, REQ-09 and NFR-03 connect visibility, parked clearance, full-scale reach and task evidence. The later hardware plan selects an enclosed mast; voice remains a proposal. Mast limits and interlocks require qualification. | Liam: CAD/stability/parking; Gavin: reach/visibility; Austin: supported controls. |
| Seeing into the home versus privacy; F5/F13/F15 | REQ-01/02/08, CON-02 and shared capture closure require current acceptance, honest capture state and bathroom view exclusion. | Austin/Gavin: physical gate and labels. Professional-caller role and bathroom audio check-ins need separate scope/privacy decisions. |
| Personal space and cost; F14/F16 | REQ-04 keeps the inherited within-1 m arrival criterion; CON-01 records the unresolved complete cost allowance. | Liam: quotes/budget; Austin/Gavin: review a minimum personal-space distance. No numerical minimum is invented. |
| Reminders, falls, calendars, home controls; F3/F7-F10/F18 | Requirements section 7 explicitly excludes these from v1.1; Q-06 records the conflict with the meeting's proposed expansion. No existing US ID is repurposed. | All members and advisor: decide scope, add stories/interfaces/tests, then version the baseline. |
| No arms, dispensing, or pet actuation; F6/F11 | Explicit Won't list and CON-05 preserve the no-arm prototype. | Pet-obstacle trials require a later test scope; no feeding or door actuation. |

**Changes since the Week 7 review.** Clare Hooper's October 26 **peer** review raised low visibility, bathroom risk/privacy, and ease of use. D2 records November 11 written revisions PR-01-PR-04 and rationale R8/R9: guarded area permits, shared media/tracking capture revocation, visible/accessible controls, and separate physical evidence. D2 also refines robot-frame targets, timing and profile-specific stopping. November 18 validation targets remain unverified; D0/D1 diagrams retain their existing form.

**Mechanical delta since D2.** The current Project-Description/implementation plan supersedes D2's base comparison with a caster/enclosed mast. REQ-03/CON-05 preserve stopped-only raising and raised-drive inhibition; lift actuation stays disabled until its control/feedback contract is qualified. This records the later hardware direction without replacing the D0-D2 diagrams.

**Version 1.0 consolidation edits, November 29.** Stable IDs/priorities, measurable acceptance, all 26 mappings and the advisor scope conflict are now explicit. The matrix aligns with the current TC-001-054 plan; TC-005 covers identity swaps and TC-008 covers a lost app-update feed. NFR-03 remains 4/5 per task within 30 s; reach is independently 3/3. Retention and physical qualification remain open. No new advisor approval or test result is claimed.

**Next review record.** Austin coordinates the next review, proposed December 2, 2026, with both drafts and matrix. Record the actual date, decisions, IDs, version and evidence. The requested October 27 advance-send date has passed without send/review evidence for this pair. No advisor message was sent during preparation.

**Submission.** Both LaTeX/Markdown sources accompany the PDFs; README section 3 links them. Each member submits both PDFs. AI assistance is disclosed; team/advisor acceptance and test evidence remain pending.
