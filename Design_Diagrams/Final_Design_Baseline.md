# Final D0, D1 and D2 design baseline

Version 1.2 | December 2, 2026 | Design specified; physical qualification pending

This is the current diagram set for Assignment 10. It reconciles the earlier D0-D2 contracts with the November 29 caster and enclosed-mast plan. The earlier detailed PDFs remain technical history; this baseline governs platform selection and requirement IDs. The module-level interfaces, wire records and error contracts remain in the [technical specification](../Technical_Specification.md).

## Conventions

Rectangles name modules or states. Solid arrows carry control, observations or messages; labels identify an interface or admission condition. D0 describes system responsibilities, D1 describes records and boundaries, and D2 describes guarded behavior. I1-I16 are interface IDs, US-01-US-05 are stories, REQ/NFR/CON are permanent obligations, and TC-001-TC-054 are planned tests. CALL and FOLLOW are independent local grants. A design arrow is not evidence of implementation. Unknown feedback denies capture or movement as applicable; it never means confirmed off or safe.

## D0: system architecture

![D0 current system architecture](Final_D0.png)

The Call server checks identity and active pairing before sending an invitation. Resident controls provide local decisions to the Call manager. Only explicit acceptance enables Audio/video calling; only a separate Follow action and selection can enable Person tracking and Motion control. Robot platform feedback and wired controls remain local. A remote caregiver or maintainer cannot grant motion or resident capture consent.

| Component | Design lead | Purpose | Interfaces |
| --- | --- | --- | --- |
| Resident controls | Gavin Lamphier | Show named invitations and observed states; accept, decline, Follow, Stop, End and Privacy. | I3, I4, I15 |
| Call manager | Austin Heiss | Own local CALL/FOLLOW grants, Context epochs, area permits and revocation. | I2, I3, I5, I6, I8 |
| Audio/video calling | Austin Heiss | Open media only under an accepted lease; close devices and buffers on revoke. | I5, I10, I12 |
| Person tracking | Austin Heiss | Produce fresh calibrated observations for the selected resident; abstain on ambiguity. | I7, I8, I9 |
| Motion control | Liam Patel / Austin Heiss | Admit expiring commands through all local gates; measure stop and latch faults. | I4, I6, I7, I11 |
| Robot platform | Liam Patel | Integrate chassis, caster, enclosed mast, sensors, capture gate, power and fixtures. | I9, I10, I11 |
| Call server | Austin Heiss | Authenticate pairings, serialize call attempts and publish truthful outcomes. | I1, I2, I14 |
| Caregiver app | Gavin Lamphier / Austin Heiss | Request/end foreground calls and show current or stale outcomes accessibly. | I1, I12, I13, I16 |

## D1: data model and interface boundaries

![D1 current call data model](Final_D1.png)

Call server persistence uses Robot, Caregiver, Pairing and CallAttempt. Pairing has the composite robot/caregiver key; CallAttempt references it. At most one ringing/connected call exists per robot. A repeated caregiver/request ID returns the original attempt; conflicting reuse is rejected. Identity-provider credentials stay out of the database. Context, CallLease, target observations, capture buffers and motion commands are volatile. A valid identity establishes eligibility; the resident's local grant establishes permission.

| Boundary | Contract and failure consequence |
| --- | --- |
| I1 / I2 | HTTPS call commands and authenticated WSS robot session; one-second increasing heartbeat, five-second offline boundary, 60-second no-answer boundary. |
| I3 / I4 / I15 / I16 | Explicit accessible input and observed status. Wired Stop withdraws movement; Privacy closes all application capture. Release never rearms. |
| I5 / I6 / I8 | Call manager distributes current-context media/follow/selection grants; epoch invalidation precedes asynchronous cleanup. |
| I7 / I9 | Original capture time, calibrated robot-frame target and selected identity; age at 200 ms or earlier expiry denies admission. Optical-Z research output cannot drive. |
| I10 / I11 | Observed capture close and USB serial commands/feedback; command lifetime at most 100 ms, feedback older than 60 ms faults. |
| I12 / I13 / I14 | Encrypted WebRTC, OIDC/PKCE and active pairing; no plaintext, fixture identity or automatic reconnect fallback. |

The exact JSON shapes, endpoints, byte limits and errors are in technical specification section 3. No second field definition is introduced here.

## D2: call, capture and motion behavior

![D2 current admission and revocation](Final_D2.png)

The current physical profile is a 350 by 300 mm body with two powered front wheels, one rear caster and an enclosed powered 7-inch display mast. Mast movement requires observed stopped feedback. Driving requires verified stowed position. Missing mast position, stop, clearance, calibration, area, enable or qualification evidence denies the affected action. Lift actuation remains disabled until travel limits, position feedback and holding behavior are qualified. Balancing and unattended household operation are excluded from this baseline.

The initial speed candidate is at most 0.05 m/s and must satisfy the measured 25 mm stop envelope; 0.2 m/s is an absolute upper limit, not a demonstrated speed. Tracking loss or ambiguity latches following off, preserves an otherwise valid call, and requires a new selection and Follow action. End revokes CALL and FOLLOW. Privacy, area failure or session revocation also revoke tracking capture, invalidate the epoch first, clear buffers and close shared capture. Off is displayed only with observed device/gate feedback; failed closure displays unknown.

Authentication/pairing, notifications, configuration and diagnostics support the eight named modules rather than becoming competing authorities. The identity provider supplies I13/I14; relay service supports I12 without acquiring resident consent authority. Retention proposals (30 days for calls, seven for diagnostics) still require approval and a tested backup purge. Media, masks, tokens and SDP/ICE are never persisted by the application.

## Requirement allocation

Every current requirement, including each NFR and CON, is allocated here using the same names as the specification and test matrix.

| Requirement | Acceptance purpose | Current D2 component(s) | Test cases |
| --- | --- | --- | --- |
| REQ-01 | Accept before capture | Resident controls; Call manager; Audio/video calling | TC-001, TC-011, TC-027, TC-028, TC-029 |
| REQ-02 | End/Privacy revocation | Call manager; Audio/video calling; Person tracking; Motion control | TC-002, TC-008, TC-039, TC-043 |
| REQ-03 | Admit gated following only | Call manager; Motion control; Robot platform | TC-003, TC-025, TC-040, TC-051, TC-052 |
| REQ-04 | Connected 5 m transition | Person tracking; Motion control; Audio/video calling | TC-004, TC-034, TC-035 |
| REQ-05 | Target-loss latch; no swap | Person tracking; Motion control | TC-005, TC-014, TC-037, TC-041 |
| REQ-06 | Truthful call outcomes | Call server; Call manager; Caregiver app | TC-006, TC-027, TC-031, TC-032, TC-033 |
| REQ-07 | One call; retry deduplication | Call server; Caregiver app | TC-007, TC-030, TC-048 |
| REQ-08 | Observed state and stale labels | Resident controls; Caregiver app; Audio/video calling | TC-008, TC-013, TC-024 |
| REQ-09 | Seated Stop/Privacy reach | Resident controls; Robot platform | TC-009, TC-024, TC-038 |
| REQ-10 | Bounded diagnostic retrieval | Call manager; Call server | TC-010 |
| NFR-01 | Two-second caller/outcome timing | Call server; Call manager; Audio/video calling; Resident controls | TC-001, TC-011, TC-027, TC-030, TC-031 |
| NFR-02 | Authenticated encrypted access | Call server; Caregiver app; Audio/video calling | TC-012, TC-023, TC-042 |
| NFR-03 | 80% task success; 30 s | Resident controls; Caregiver app | TC-009, TC-013, TC-024 |
| NFR-04 | Measured physical loss stop | Motion control; Robot platform | TC-005, TC-014, TC-036, TC-040 |
| NFR-05 | Freshness and watchdog limits | Person tracking; Motion control; Robot platform | TC-015, TC-036, TC-037, TC-041 |
| NFR-06 | No resume; five-second offline | Call manager; Call server; Caregiver app | TC-002, TC-016, TC-032, TC-033, TC-042, TC-043 |
| NFR-07 | No stored media or secrets | Audio/video calling; Person tracking; Call server | TC-002, TC-008, TC-017, TC-039 |
| NFR-08 | Bounded nonblocking logs | Call manager; Call server | TC-018, TC-048 |
| NFR-09 | Retention and backup purge | Call server; Call manager | TC-017, TC-019, TC-039 |
| NFR-10 | Bounded sensor/serial input | Person tracking; Motion control; Audio/video calling | TC-020 |
| CON-01 | Full cost/power/repair allowance | Robot platform; Call server | TC-021, TC-046, TC-047 |
| CON-02 | Resident authority and privacy | Call manager; Audio/video calling; Person tracking | TC-002, TC-017, TC-022, TC-039 |
| CON-03 | Secure deployment; local stop | Call server; Caregiver app; Motion control | TC-012, TC-023, TC-040, TC-042 |
| CON-04 | Accessible resident interaction | Resident controls; Caregiver app; Robot platform | TC-009, TC-013, TC-024 |
| CON-05 | Qualified guarded indoor motion | Robot platform; Motion control; Call manager | TC-003, TC-025, TC-036, TC-040, TC-044, TC-045, TC-049, TC-050, TC-051, TC-052 |
| CON-06 | Provenance and participant consent | Robot platform; Call server; Person tracking; Resident controls | TC-026, TC-053, TC-054 |


## Decisions and unresolved evidence

Resident authority and separate CALL/FOLLOW grants preserve the US-02 privacy goal. The caster and stowed-mast gate reduce the current build to one qualification path. The stationary call milestone separates communication progress from unqualified movement. Open evidence is calibrated RGB/depth and identity continuity, independent clearance, measured loaded stopping/parking, physical capture shutdown, mast limits/feedback, power/thermal behavior and usable seated controls. Owners and resolution gates appear in README section 4 and the implementation plan.

## Earlier detailed design records

[Earlier D0](D0_High_Level_Design.pdf), [earlier D1](D1_Detailed_Design.pdf), [earlier D2](D2_Detailed_Design.pdf), and the [earlier consolidated report](Design_Diagrams_Consolidated.pdf) preserve rationale, interfaces and received peer feedback. Statements that both bases are still candidates are superseded by this caster baseline. Older presentation proposals for falls, reminders, professional callers and bathroom listening remain deferred and do not redefine US-01-US-05.
