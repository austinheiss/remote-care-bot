# Ethics and resident privacy statement

Reconciled design policy | December 2, 2026 | Team review of this revision pending

Gavin Lamphier - Industrial Design; Liam Patel - Mechanical Engineering; Austin Heiss - Computer Science. Advisor: Andrea Vance.

## Resident authority

The current design supports a named caregiver call accepted by the resident and optional, separately requested following. Enrollment or caregiver pairing establishes eligibility to request a call. It does not grant camera, microphone or movement permission. Each call requires explicit local acceptance; decline, expiry, reboot and reconnect grant nothing. Follow requires a selected resident, separate explicit action and all local motion gates. Stop withdraws following while a valid call can continue. End withdraws both grants. Privacy closes all application camera/microphone capture, including tracking, and clears volatile buffers. Release does not restore any grant.

There is no autonomous safety monitoring, fall detection, event recording, bathroom listening or automatic answering in the current baseline. The earlier November 11 ethics statement described those broader proposals and conflicts with the resident-authority design. It is retained as an unchanged historical artifact; its earlier signature does not sign this revision. Current requirements and this corrected policy govern the report.

## Data, access and deletion

| Data | Purpose and access | Persistence / limit |
| --- | --- | --- |
| Robot, Caregiver, Pairing | Route eligible authenticated calls; display named caller. Call service and authorized participants see only their scope. | SQLite metadata; account/pair lifecycle must be finalized. |
| CallAttempt | Truthful outcomes and retry deduplication, with timestamps and pair keys. | Provisional 30-day limit; purge and backup policy require approval and tests. |
| Context and CALL/FOLLOW grants | Local boot/call/epoch/sequence authority. | Volatile only; revoked before callbacks or cleanup. |
| Live audio/video, frames and masks | Accepted conversation and permitted selected-person tracking. | Bounded RAM/in-transit only; never recorded in application stores or backups. Clear on revoke. |
| SDP/ICE and credentials | Establish encrypted participant media; verify identity. | Signaling in bounded RAM; no tokens or SDP/ICE in logs or database. iOS refresh credential uses Keychain. |
| Diagnostics | Context, time, component, error/outcome and lost-entry count for maintainers. | Queue at most 256; four 5 MB files; provisional seven-day age limit with backup purge. No media or secrets. |
| Calibration / platform manifest | Qualify the exact geometry, timing, stopping and fixtures. | Engineering records without resident data. |
| Participant notes | Evaluate approved accessible tasks and reach. | No real participant collection is claimed; approval, consent and retention must precede sessions. |

Camera/microphone status must come from observed device/gate feedback. Unknown shutdown is displayed as unknown and blocks recovery. Indicators and a proposed lens cover support understanding but cannot replace capture revocation. Bathroom views, wet routes and stairs are excluded through a checked guarded test area. Selected-target loss never permits following a bystander.

## Security and physical duty

The deployed design requires OIDC/PKCE, verified tokens, active pairing, HTTPS/WSS and encrypted WebRTC. Fixture roles are limited to bench experiments. Local Stop/Privacy, watchdogs, guard and held enable remain independent of network availability. Motor commands expire within 100 ms; stale target/feedback/context cannot renew authority. A maintainer's diagnostic access grants no camera or motion control.

No physical safety, authentication, deletion or usability test is reported passed here. Real-device key provisioning, token/rate limits, physical capture closure, stopping and backup purge remain release gates in the test plan. The November 11 secret-history audit is dated historical evidence and does not establish the condition of later revisions.

## Professional obligations and inclusion

The existing ABET essay applies privacy, harm prevention, public welfare, fairness and attribution to this design. Reachable controls, scalable text, non-color-only states and alternative Stop/Privacy inputs support users with varied abilities; five-user task evidence and separate 3/3 reach trials are planned, not completed. No caregiver convenience overrides resident refusal. No unanswered call or offline state is interpreted as medical evidence or a promise of emergency assistance.

## Attribution and AI assistance

Team-owned source remains MIT. Third-party models, data, fonts, SDKs and assets retain their own terms and require exact-version provenance review. The existing NOTICE preserves the inventory and sources. No resident media or uncleared model asset is newly distributed by this report.

Austin's November 11 disclosure reports Codex/Claude use, Liam's ChatGPT use, and Gavin's report of no AI for design/research; member outputs were reported manually reviewed. Assignment 10 uses AI for consolidation, consistency checks and PDF preparation. The team must review this revision and individual reflection wording. No signature or new advisor approval has been generated.

Sources: [Requirements](Requirements_Document.md), [specification](Technical_Specification.md), [test plan](Test_Plan.md), [current D0-D2](Design_Diagrams/Final_Design_Baseline.md), [ABET essay](Constraints_Essay.md), [attribution](NOTICE.md), [unchanged earlier statement](docs/history/Ethics_Statement_2026-11-11.pdf).
