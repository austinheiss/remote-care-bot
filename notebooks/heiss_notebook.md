# Austin Heiss - Design notebook

Assignment 10 | In-Home Assistive Robot | December 2, 2026

Team: Austin Heiss (Computer Science), Gavin Lamphier (Industrial Design), Liam Patel (Mechanical Engineering). Advisor: Andrea Vance.

## About these entries

I rebuilt these 14 entries on December 2 from the project files, commits and advisor notes. I confirmed **4 hours per week for Weeks 1-14**, for **56 hours** total. The hours come from my confirmation, not from counting time between commits. Some early-week details are missing. I also need to check the rough week/date order against the course calendar.

Gavin and Liam are in different majors and are not in this class, so this is my individual class notebook. The 50-minute November 9 advisor meeting is included in the weekly hours and is not added again.

## Week 1 - Project idea

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** I don't have a dated record of the exact Week 1 work. The project notes describe a home robot for resident-controlled calls.

**Decisions:** I don't have the original weekly decision notes. The current plan focuses on calls and requested following.

**Blockers:** The original weekly notes and course-week dates are missing.

**Evidence:** Current project description; I still need to review this week's details.

## Week 2 - Who the robot is for

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** The stories list residents, caregivers, visitors and people using seated controls. The files don't show when we first discussed them.

**Decisions:** I don't have a separate decision recorded for Week 2.

**Blockers:** The original discussion notes and user feedback are missing.

**Evidence:** User_Stories.md; written later, so it does not prove this exact week.

## Week 3 - Advisor and constraints

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** Assignment_3 has the advisor and cost/privacy/security/accessibility work. Those files were rebuilt on November 29, so I can't use that date as the original work date.

**Decisions:** The final design gives the resident control and includes accessible inputs. The original decision date is not recorded.

**Blockers:** My original Week 3 log is missing.

**Evidence:** Assignment_3/Constraints_Essay.md; signed contract kept separately.

## Week 4 - User stories

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** The five stories cover calls while moving, permission before capture, call outcomes, following the right person and seated controls. Their exact weekly timing is unclear.

**Decisions:** Keep the US IDs tied to the same stories when we discuss new ideas.

**Blockers:** The original Week 4 activity notes are missing; the hours are my later confirmation.

**Evidence:** User_Stories.md; the first available repository commit is October 18.

## Week 5 - Main system design

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** D0 shows the eight main parts and I1-I16 connections. It is dated October 2, but that alone doesn't show what I did in this course week.

**Decisions:** Keep one place in charge of resident permission and separate call messages from live media.

**Blockers:** The earlier design still needed owner review and a base choice.

**Evidence:** Design_Diagrams/D0_High_Level_Design.pdf; the printed date is not a work log.

## Week 6 - Data and connections

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** D1 covers call records, API connections and person tracking. It is dated October 8 and was committed later.

**Decisions:** Save call metadata separately from live media and temporary permission.

**Blockers:** We still needed real account access, sensors and calibration checks.

**Evidence:** Design_Diagrams/D1_Detailed_Design.pdf; its date does not measure work time.

## Week 7 - Repository and stories

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** The October 18 commit adds user stories and use cases under my account. I still need to check its exact course-week placement.

**Decisions:** The resident chooses whether to accept a call and whether to follow.

**Blockers:** We still needed hardware and user tests.

**Evidence:** e120ac7 (2026-10-18).

## Week 8 - Getting ready for design review

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** I don't have a separate dated record for this week. D0/D1 and the stories show the design we were working from.

**Decisions:** No separate weekly decision is recorded.

**Blockers:** Without the original notes, I can't confidently assign a specific task to this week.

**Evidence:** D0/D1 and user stories; no separate weekly commit.

## Week 9 - Peer review

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** Clare Hooper's October 26 review raised the low robot's visibility, bathroom safety/privacy and ease of use. I recorded that feedback in the November 11 notes.

**Decisions:** Keep the robot out of bathrooms and also keep bathrooms out of the camera view. Make the controls easier to use.

**Blockers:** Mockup, stopping, privacy and usability tests were still not done.

**Evidence:** Design_Diagrams/Peer_Review_Notes.md; review date October 26.

## Week 10 - Design update and OT prep

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** The November 8 commit updates the Assignment 5 design files. There are also OT interview questions; they show preparation, not a completed interview.

**Decisions:** Focus the first build on a small task we can actually test.

**Blockers:** Interview results and physical tests were not recorded.

**Evidence:** e27bb2a (2026-11-08); Meeting_Prep/OT_Interview_Guide.md.

## Week 11 - Advisor review, D1/D2 and ethics

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** I attended the November 9, 50-minute advisor meeting with Gavin and Liam. November 10-12 commits add D1/D2, ethics, constraints and schema files. The meeting is included in this week's four hours.

**Decisions:** Keep bigger advisor ideas separate from the current build. Make stopping, permission cancellation and old-message handling clear.

**Blockers:** Sensors, hardware, review and scope decisions were still open. Later review also found conflicting privacy wording.

**Evidence:** 28f1bd4, e697ba8, 6654750, 2601de2; Presentation/Advisor_Feedback.md.

## Week 12 - Presentation prep

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** The November 17-18 commits contain the slides, advisor notes, speaker notes, video link and run sheet. They show preparation, not a measured completed rehearsal.

**Decisions:** Explain who owns each part and be clear about what the demo will show.

**Blockers:** Rehearsal times and a review of the extra feature ideas were missing.

**Evidence:** 16c4bbe, f5fb15d, eaabdbf; Presentation/Run_Sheet.md.

## Week 13 - Requirements and test plan

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** The November 29 commits bring together 26 requirements, the specification, 54 planned tests and the M1-M8 schedule.

**Decisions:** Use 4/5 users per task within 30 seconds for NFR-03, keep reach separate at 3/3, and use the updated schedule.

**Blockers:** All product tests were Not Run. The full budget, sensors and hardware checks were still open.

**Evidence:** 15a2106, a3eec7c, c4832ad, 5d30023.

## Week 14 - Final report

**Reconstructed:** December 2, 2026. **Hours:** 4.0 (Austin-confirmed).

**Work / available evidence:** The December 2 work brings together the ten-section report, current diagrams, traceability and this notebook. I confirmed four hours per week, the peer ratings, Gavin's CAD work and Liam's parts sourcing. We also found Andrea's signed project approval.

**Decisions:** Use the caster/mast plan, keep the resident in control, fix the old privacy wording and label rebuilt notes. We have no expenses or donated items so far.

**Blockers:** We still need to confirm whether the signed project approval meets the separate final-assessment requirement. Product tests are still pending, and I have asked to keep the GitHub push on hold.

**Evidence:** Assignment 10 files; hours and current spending confirmed December 2, 2026.


## Total hours and reflection

**Total hours: 56.0 (14 weeks x 4.0 hours); 11.0 hours above the 45-hour requirement.**

My main role has been software, calls, tracking, testing plans and project documents. The biggest lesson is to be clear about when the robot is allowed to act and how we'll check that it did the right thing. Next semester, we'll start with stationary calls on real devices, then measure the hardware's stopping and privacy behavior before trying supervised following. I still need to review the early-week details and course-week dates; rebuilding these entries does not make them notes written at the time.
