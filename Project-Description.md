# In-Home Assistive Robot

Current planning baseline: November 29, 2026. This document consolidates the existing D0-D2 module names and the later hardware direction; it does not claim to reproduce an earlier submitted proposal.

Gavin Lamphier - Industrial Design; Liam Patel - Mechanical Engineering; Austin Heiss - Computer Science.

The robot lets an older or disabled adult at home accept video calls from a caregiver and explicitly request following during the call. The first moving demonstration is supervised on one bounded, dry indoor floor. The resident controls call acceptance, following, stopping and privacy.

The current mechanical direction is the original compact 350 by 300 mm body, two powered front wheels, one rear caster and a powered 7-inch display on an enclosed telescoping mast. Raise only while stopped and inhibit raised driving. Lift travel/clearance, stability and power-off parking require qualification; simulation and CAD are separate evidence from physical tests. No manipulator is selected. Other product ideas remain separate scope decisions.

## Design Diagram modules

| Exact module name | Responsibility | Design lead |
|---|---|---|
| Resident controls | Accessible resident call, follow, stop and privacy interactions | Gavin Lamphier |
| Call manager | Local permission authority, call state and revocation | Austin Heiss |
| Audio/video calling | Accepted-call live media and observed capture shutdown | Austin Heiss |
| Person tracking | Selected-person observation, calibration and freshness | Austin Heiss |
| Motion control | Guarded drive requests, expiry and measured stopping | Liam Patel, with Austin Heiss on software |
| Robot platform | Chassis, enclosed display mast, electronics, sensing and physical fixtures | Liam Patel |
| Call server | Authenticated call requests, pairing and consistent outcomes | Austin Heiss |
| Caregiver app | Accessible caregiver call workflow and visible outcomes | Gavin Lamphier, with Austin Heiss on software |

D2 authentication/pairing, notifications/status, configuration and logging support these modules. Gavin leads interaction and accessibility; Liam leads mechanical design/build/qualification; Austin leads software, communications and sensing. Task-specific primary ownership is defined in [Tasklist.md](Tasklist.md).

## Sources and plan

See [D0](Design_Diagrams/D0_High_Level_Design.tex), [D1](Design_Diagrams/D1_Detailed_Design.tex), [D2](Design_Diagrams/D2_Detailed_Design.tex), the [current hardware direction](https://chatgpt.com/space/page_6abc4505e38881919bd0ed84d20f7bf5), and [implementation plan sources](Planning/README.md). The hardware direction was read on November 29, 2026. All new plan hours and spring dates are proposed for confirmation.
