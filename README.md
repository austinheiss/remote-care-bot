# In-Home Assistive Robot - Final Design Report

Assignment 10 | CS5001 | December 2, 2026 | Design version 1.2

Repository: [austinheiss/remote-care-bot](https://github.com/austinheiss/remote-care-bot). [Report PDF](Final_Design_Report.pdf) / [editable LaTeX](Final_Design_Report.tex).

This report brings together our design, plans and work from the semester. Building and testing the full robot is the next phase. All 54 product tests are still **Not Run**. We have no expenses or donated items so far. Austin's notebook records 56 hours.

## Table of contents

1. [Team names including the advisor, and a project abstract of at most 400 ASCII characters](#1-team-names-including-the-advisor-and-a-project-abstract-of-at-most-400-ascii-characters)
2. [Project Description](#2-project-description)
3. [User Stories and Design Diagrams](#3-user-stories-and-design-diagrams)
4. [Project Tasks and Timeline](#4-project-tasks-and-timeline)
5. [ABET Concerns Essay](#5-abet-concerns-essay)
6. [PPT Slideshow](#6-ppt-slideshow)
7. [Self-Assessment Essays](#7-self-assessment-essays)
8. [Professional Biographies](#8-professional-biographies)
9. [Budget](#9-budget)
10. [Appendix](#10-appendix)

## 1. Team names including the advisor, and a project abstract of at most 400 ASCII characters

| Name | Discipline / role |
| --- | --- |
| Austin Heiss | Computer Science; software, calls, person tracking and testing |
| Gavin Lamphier | Industrial Design; CAD, appearance, screens and accessibility |
| Liam Patel | Mechanical Engineering; parts sourcing, chassis, mast and hardware testing |
| Andrea Vance | Project advisor |

**Abstract (339 ASCII characters):** Our robot helps an older or disabled adult take video calls at home and ask it to follow during a call. The resident chooses when the camera, microphone and movement are allowed. The design uses a caster base and a screen on an enclosed mast. Next, we'll test calls on real devices and check the hardware before trying supervised movement.

## 2. Project Description

We're designing a small home robot that lets an older or disabled adult take a video call and ask the robot to follow them to another room. The resident stays in control. A paired caregiver can request a call, but the camera and microphone stay off until the resident accepts it. Following needs a separate Follow action and a selected person. Stop ends following, End stops the call and following, and Privacy turns off all camera and microphone use, including tracking. If the robot cannot confirm a device's state, it shows unknown.

Our current plan is a 350 by 300 mm body with two powered front wheels, a rear caster and a 7-inch screen on an enclosed powered mast. The mast can only rise while the robot is stopped, and the robot can only drive with the mast stowed. First, we'll get a stationary call working on real devices with account checks. After the hardware passes its checks, we'll try following on one supervised 5 m dry-floor route. We still need to test the sensors, stopping, power, mast controls and camera/microphone shutdown.

For this version, we're focusing on calls, clear call outcomes and requested following. Our advisor also raised ideas like fall detection, reminders and home controls. Those stay outside the current requirements until we agree on a scope change and add the needed design and tests. We also exclude stairs, wet floors, bathroom camera/audio use, remote driving, arms and unattended use. The robot is a communication aid, with no medical or emergency-response promise.

More detail: [Project Description](Project-Description.md), [Requirements v1.2](Requirements_Document.md) / [PDF](Requirements_Document.pdf), and the [glossary](Requirements_Document.md#4-glossary).

## 3. User Stories and Design Diagrams

Our five stories cover keeping a call going while moving (US-01), choosing before the camera turns on (US-02), understanding call outcomes (US-03), avoiding following the wrong person (US-04), and reaching Stop/Privacy from a chair (US-05). [Full stories and acceptance criteria](User_Stories.md) / [PDF](User_Stories.pdf).

### Current D0, D1 and D2

The [current D0-D2 design](Design_Diagrams/Final_Design_Baseline.md) / [PDF](Design_Diagrams/Final_Design_Baseline.pdf) brings the earlier diagrams up to date with the caster base and enclosed mast. D0 shows the main parts, D1 shows the call data and connections, and D2 shows the checks for calls, capture and movement. That document also explains the symbols and each part's job.

![D0 system architecture](Design_Diagrams/Final_D0.png)

![D1 call data model](Design_Diagrams/Final_D1.png)

![D2 permission and motion admission](Design_Diagrams/Final_D2.png)

Boxes show parts or states, and arrows show information or control moving between them. I1-I16 keep the same connection IDs across the documents. The robot outline separates its local controls from remote services. The Call manager is the one place that owns resident permission; other services cannot override it.

| Component | Purpose | Lead |
| --- | --- | --- |
| Resident controls | Show the caller and device states; handle Accept, Decline, Follow, Stop, End and Privacy. | Gavin Lamphier |
| Call manager | Keep track of CALL/FOLLOW permission and cancel it before cleanup starts. | Austin Heiss |
| Audio/video calling | Start media after acceptance and close the devices and buffers when permission ends. | Austin Heiss |
| Person tracking | Track the selected resident using current, calibrated sensor readings; stop sending usable targets when unsure. | Austin Heiss |
| Motion control | Check move requests, enforce short command deadlines and stop on a fault. | Liam Patel / Austin Heiss |
| Robot platform | Bring together the chassis, wheels, mast, sensors, power and wired controls. | Liam Patel |
| Call server | Check account pairings, handle one active call and report what happened. | Austin Heiss |
| Caregiver app | Start/end foreground calls and show current outcomes or clearly mark old information. | Gavin Lamphier / Austin Heiss |

### Traceability matrix

The table connects every requirement to the parts that handle it and the tests we plan to run. It covers all 26 requirement IDs, all 54 test IDs and all eight components. The [full forward/reverse matrix](docs/assignment10/Traceability_Matrix.md) / [PDF](docs/assignment10/Traceability_Matrix.pdf) and [JSON data](docs/assignment10/traceability.json) make those links easy to check. A listed test is still **Not Run** until we actually run it and record the result.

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

The matching documents are [Requirements v1.2](Requirements_Document.md) / [PDF](Requirements_Document.pdf), [Technical Specification v1.2](Technical_Specification.md) / [PDF](Technical_Specification.pdf), and [Test Plan v1.2](Test_Plan.md) / [PDF](Test_Plan.pdf). The limits are unchanged: at least 4 of 5 users must finish each task within 30 seconds, seated Stop/Privacy reach is checked separately at 3/3, the robot must not switch to a bystander, and stopping must be measured on the actual hardware.

The earlier [D0](Design_Diagrams/D0_High_Level_Design.pdf), [D1](Design_Diagrams/D1_Detailed_Design.pdf) and [D2](Design_Diagrams/D2_Detailed_Design.pdf) show how the design developed. The current diagrams above replace their earlier base comparison. The [peer review notes](Design_Diagrams/Peer_Review_Notes.md) record Clare Hooper's October 26 feedback and the checks we still need to finish.

## 4. Project Tasks and Timeline

Our November 29 plan has 18 tasks and eight milestones, with owners, dependencies and time set aside for fixes. Its future work estimates are separate from the hours in this semester's notebook. See the [task list](Tasklist.md), [full plan PDF](Planning/Task_Milestones_Timeline_and_Effort.pdf), [plan data](Planning/plan_data.json), and [build guide](Planning/README.md). December 2 is the fall-report deadline. The spring dates below are proposed targets that still need to be checked against the course calendar.

| Milestone | Target | What needs to be ready |
| --- | --- | --- |
| M1 - Fall design report | 2026-12-02 | Bring the design, tasks, schedule, hours, constraints and ethics together, with open questions clearly listed. |
| M2 - Parts and interface review | 2027-01-21 | Agree on how the parts connect, review the drawings and controls, collect quotes and test permission cancellation on the bench. Unresolved mast or parking issues keep that powered work on hold. |
| M3 - Stationary call demo | 2027-02-04 | Use two real devices on a LAN to check accepted, declined, unanswered, offline and ended calls. Check that capture starts only after acceptance and shuts down when permission ends. |
| M4 - Mechanical bench check | 2027-02-18 | Check the chassis, wiring, clearances and supported mast. Show that raising the mast blocks driving. Test stability and holding before allowing an unsupported powered lift. |
| M5 - Movement safety check | 2027-03-04 | Check the actual hardware's stopping, parking, sensors, clearance and local Stop/Privacy controls. If it fails, keep the demo stationary. |
| M6 - Call-and-follow demo | 2027-03-25 | After the break and a hardware check, accept a call, select the resident and request Follow on the supervised 5 m route with the mast stowed. Try Stop, target loss, faults and full Privacy. |
| M7 - User and acceptance tests | 2027-04-08 | Record the agreed tests, repeated trials, failures and any help users needed. Get the required approval and consent before outside participants take part. |
| M8 - Spring report and handoff | 2027-04-22 | Package the CAD, code, parts list, setup steps, test records and operating guide, and rehearse the demo. Confirm the official spring deadlines. |

### What's still uncertain

The biggest unknown is whether the sensors, tracking, motors and mast will work safely together on the real robot. We need reliable target tracking, enough obstacle clearance, measured stopping and parking, a known mast position, and proof that Privacy closes camera/microphone use. Liam leads the hardware checks, I handle the software and timing, and Gavin checks the controls, reach and status screens.

We'll start with the parts list and bench setup, get stationary calls working, then test one fixed hardware/software setup before allowing movement. TC-014/015/025/036/040/044-052 cover the main physical checks. If no speed meets the stopping limit, the robot stays stationary. We'll also finish the call, account-access and privacy checks before Gavin runs TC-009/013/024 with approved users and a checked setup. [Test guide](Test_Support/README.md), [environment](Test_Support/environment.json), [run record](Test_Support/run_record.template.json).

## 5. ABET Concerns Essay

Our essay covers eight areas: Economic, Environmental and Sustainability, Health and Safety, Ethical, Legal, Security, Diversity and Cultural, and Social and Political. It explains how cost, repairs, power use, trip risk, stopping, privacy, licensing and accessible controls affect the robot. The current plan uses the caster base and mast. [Full ABET essay](Constraints_Essay.md) / [PDF](Constraints_Essay.pdf).

The [updated ethics/privacy statement](Ethics_Statement.md) / [PDF](Ethics_Statement.pdf) follows the current requirements: the resident accepts each call, following needs separate permission, and media is not stored. An older version described automatic answering and caregiver-controlled monitoring, so we kept it as [history](docs/history/Ethics_Statement_2026-11-11.pdf) and corrected the current wording. Its old signature does not approve this revision. The [license](LICENSE), [credits and third-party sources](NOTICE.md), and [dated audit record](evidence/Security_Audit_2026-11-11.json) are linked here. We still need to compare the essay headings with the original Assignment 7 rubric and finish member review; no new approval or certification is claimed.

## 6. PPT Slideshow

The fall slides cover the team, user needs, design, constraints, progress, responsibilities and planned demo. [PPT slideshow](Presentation/Remote-Care_Bot_Presentation_Final.pptx), [slide PDF](Presentation/Remote-Care_Bot_Presentation_Final.pdf), [run sheet](Presentation/Run_Sheet.md), and [advisor feedback](Presentation/Advisor_Feedback.md).

The [December 2 update](Presentation/Current_Scope_Addendum.md) / [PDF](Presentation/Current_Scope_Addendum.pdf) explains which slide ideas are outside the current build and corrects older story-ID references. The current diagrams and version 1.2 requirements guide the spring work. The rehearsal and presentation files record preparation; they do not prove that a rehearsal or presentation was completed.

## 7. Self-Assessment Essays

[My public reflection](docs/assignment10/Self_Assessment_Essays.md) / [PDF](docs/assignment10/Self_Assessment_Essays.pdf) talks about what I learned, why resident control matters, what I'd change about our planning, and the hardware questions we still need to answer.

My separate team/self assessment includes private peer ratings, how we divided work and my personal reflection. It stays out of Git and is uploaded separately. Gavin and Liam are in different majors and are not in this class, so this submission includes my individual notebook and assessments.

## 8. Professional Biographies

**Austin Heiss, Computer Science:** handles software, calling, person tracking, test planning and the project repository.

**Gavin Lamphier, Industrial Design:** works on CAD, the robot's appearance, screens, seated reach and accessible controls.

**Liam Patel, Mechanical Engineering:** handles parts sourcing, the chassis and mast, power, mounts and hardware testing.

[Full project biographies](docs/assignment10/Professional_Biographies.md) / [PDF](docs/assignment10/Professional_Biographies.pdf).

## 9. Budget

As of December 2, 2026, we have **no expenses** and **no donated items**, as Austin confirmed. Total spending is **$0.00**. Donated-item value is **$0.00**, and donor/source is **not applicable**.

We'll update the [budget record](docs/assignment10/Budget.md) as we price, buy and test parts. Liam handles hardware costs, I handle service costs, and everyone records purchases. We still need to agree on the full build and recurring-service budget before CON-01/TC-021 can pass.

## 10. Appendix

### References, repository and meeting records

The requirements, specification, test plan and diagrams above contain the main design details. The [advisor meeting notes](Presentation/Advisor_Feedback.md) / [PDF](Presentation/Advisor_Feedback.pdf) record the 50-minute November 9 Teams meeting with Andrea, Gavin, Liam and me. Other records include the [peer review notes](Design_Diagrams/Peer_Review_Notes.md), [OT interview questions](Meeting_Prep/OT_Interview_Guide.md), [OT project overview](Meeting_Prep/OT_Project_Overview.md), [Week 9 schema/stack](Week_09_Schema_and_Stack.md), [earlier advisor/constraints work](Assignment_3/Constraints_Essay.md), and [credits](NOTICE.md). Interview prep is not an interview result, and earlier feedback is not approval of later changes.

Our [team repository](https://github.com/austinheiss/remote-care-bot) holds the project files. Use the [cs5001-final tag](https://github.com/austinheiss/remote-care-bot/tree/cs5001-final) to find this report and notebook. The design can be read from the repository without opening a private Space page.

### Individual contribution and hours

[My 14-week notebook](notebooks/heiss_notebook.md) / [PDF](notebooks/heiss_notebook.pdf) records **56 hours: 4 per week for Weeks 1-14**, confirmed on December 2. That is 11 hours over the 45-hour requirement. The entries are labeled reconstructed. Commits and meeting notes show the work, but don't measure each hour. The early-week details and exact course-week dates still need my review. The 50-minute advisor meeting is already included in the 56 hours.

| Record | What it shows |
| --- | --- |
| e120ac7, October 18 | User stories and use cases added under my account. |
| e27bb2a, November 8 | Assignment 5 design update. |
| 28f1bd4, e697ba8, November 10-11 | D1, D2 and the combined design report. |
| 6654750, 2601de2, November 11-12 | AI disclosure, constraints, schema and ethics files. |
| November 9 advisor meeting | All three members attended the same 50-minute review. It is counted once. |
| 16c4bbe, f5fb15d, eaabdbf, November 18 | Advisor notes, final slide copies and the video-link update. |
| 15a2106, a3eec7c, c4832ad, 5d30023, November 29 | Requirements, specification, test plan and implementation plan. |
| December 2 report files | Current diagrams, traceability, notebook and submission package. |

Gavin and Liam's project roles and meeting attendance are recorded here. Since they are not in this CS class, I have not claimed class notebooks or 45-hour totals for them.

### Submission and build files

The local package has the report, my notebook, my private assessment and Andrea's signed Team Contract and Advisor Approval, dated November 15, 2026. I confirmed that this is the signed file I meant. It approves the project and says she will complete a later assessment; it is not a final semester evaluation. We still need instructor confirmation that it is accepted for this assignment, or the separate final assessment. The signed copy and peer ratings stay out of Git. Nothing has been uploaded to Canvas.

Build the PDFs with `python3 tools/build_assignment_10.py`. The build uses Tectonic, Times New Roman, ReportLab, pypdf, Pillow and Poppler. Use `--compile-only` to keep direct LaTeX edits. [Notebook LaTeX](notebooks/heiss_notebook.tex) is public; the private assessment source stays private. Signed files are kept unchanged. The [checklist](docs/assignment10/Submission_Checklist.md) lists the remaining steps. AI helped with wording, checks and formatting; author review and advisor approval are still separate steps.
