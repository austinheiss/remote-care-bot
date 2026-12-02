# Requirements, design and test traceability

Version 1.2 | December 2, 2026 | Design coverage; all product tests Not Run

The [requirements](../../Requirements_Document.md), [technical specification](../../Technical_Specification.md), [current D0-D2 baseline](../../Design_Diagrams/Final_Design_Baseline.md) and [test plan](../../Test_Plan.md) use these 26 permanent IDs, eight exact component names and 54 test IDs. Each row maps an acceptance obligation to responsible components and planned tests. A mapping does not establish a test pass.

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


## Reverse traceability

Every TC-001 through TC-054 appears above. The reverse table below makes supporting cases as visible as primary cases.

| Test case | Requirement(s) |
| --- | --- |
| TC-001 | REQ-01; NFR-01 |
| TC-002 | REQ-02; NFR-06; NFR-07; CON-02 |
| TC-003 | REQ-03; CON-05 |
| TC-004 | REQ-04 |
| TC-005 | REQ-05; NFR-04 |
| TC-006 | REQ-06 |
| TC-007 | REQ-07 |
| TC-008 | REQ-02; REQ-08; NFR-07 |
| TC-009 | REQ-09; NFR-03; CON-04 |
| TC-010 | REQ-10 |
| TC-011 | REQ-01; NFR-01 |
| TC-012 | NFR-02; CON-03 |
| TC-013 | REQ-08; NFR-03; CON-04 |
| TC-014 | REQ-05; NFR-04 |
| TC-015 | NFR-05 |
| TC-016 | NFR-06 |
| TC-017 | NFR-07; NFR-09; CON-02 |
| TC-018 | NFR-08 |
| TC-019 | NFR-09 |
| TC-020 | NFR-10 |
| TC-021 | CON-01 |
| TC-022 | CON-02 |
| TC-023 | NFR-02; CON-03 |
| TC-024 | REQ-08; REQ-09; NFR-03; CON-04 |
| TC-025 | REQ-03; CON-05 |
| TC-026 | CON-06 |
| TC-027 | REQ-01; REQ-06; NFR-01 |
| TC-028 | REQ-01 |
| TC-029 | REQ-01 |
| TC-030 | REQ-07; NFR-01 |
| TC-031 | REQ-06; NFR-01 |
| TC-032 | REQ-06; NFR-06 |
| TC-033 | REQ-06; NFR-06 |
| TC-034 | REQ-04 |
| TC-035 | REQ-04 |
| TC-036 | NFR-04; NFR-05; CON-05 |
| TC-037 | REQ-05; NFR-05 |
| TC-038 | REQ-09 |
| TC-039 | REQ-02; NFR-07; NFR-09; CON-02 |
| TC-040 | REQ-03; NFR-04; CON-03; CON-05 |
| TC-041 | REQ-05; NFR-05 |
| TC-042 | NFR-02; NFR-06; CON-03 |
| TC-043 | REQ-02; NFR-06 |
| TC-044 | CON-05 |
| TC-045 | CON-05 |
| TC-046 | CON-01 |
| TC-047 | CON-01 |
| TC-048 | REQ-07; NFR-08 |
| TC-049 | CON-05 |
| TC-050 | CON-05 |
| TC-051 | REQ-03; CON-05 |
| TC-052 | REQ-03; CON-05 |
| TC-053 | CON-06 |
| TC-054 | CON-06 |

## Component coverage

| Current D2 component | Requirement(s) |
| --- | --- |
| Resident controls | REQ-01; REQ-08; REQ-09; NFR-01; NFR-03; CON-04; CON-06 |
| Call manager | REQ-01; REQ-02; REQ-03; REQ-06; REQ-10; NFR-01; NFR-06; NFR-08; NFR-09; CON-02; CON-05 |
| Audio/video calling | REQ-01; REQ-02; REQ-04; REQ-08; NFR-01; NFR-02; NFR-07; NFR-10; CON-02 |
| Person tracking | REQ-02; REQ-04; REQ-05; NFR-05; NFR-07; NFR-10; CON-02; CON-06 |
| Motion control | REQ-02; REQ-03; REQ-04; REQ-05; NFR-04; NFR-05; NFR-10; CON-03; CON-05 |
| Robot platform | REQ-03; REQ-09; NFR-04; NFR-05; CON-01; CON-04; CON-05; CON-06 |
| Call server | REQ-06; REQ-07; REQ-10; NFR-01; NFR-02; NFR-06; NFR-07; NFR-08; NFR-09; CON-01; CON-03; CON-06 |
| Caregiver app | REQ-06; REQ-07; REQ-08; NFR-02; NFR-03; NFR-06; CON-03; CON-04 |
