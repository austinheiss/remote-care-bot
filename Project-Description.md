# In-Home Assistive Robot

Current design plan: November 29, 2026; wording updated December 2. This is the current summary, not a claim that it was submitted earlier in the semester.

Gavin Lamphier - Industrial Design; Liam Patel - Mechanical Engineering; Austin Heiss - Computer Science.

We're building a small robot that lets an older or disabled adult accept a caregiver video call and ask it to follow during the call. The resident chooses when to accept, follow, stop, end the call and use Privacy. The first moving demo is supervised on one short, dry indoor route.

The current plan is a 350 by 300 mm body, two powered front wheels, one rear caster and a 7-inch screen on an enclosed powered mast. The mast only rises while stopped; the robot only drives with the mast stowed. We still need to check mast travel, clearance, stability and power-off parking on the real hardware. There is no arm in this version.

[Current D0-D2](Design_Diagrams/Final_Design_Baseline.md) / [PDF](Design_Diagrams/Final_Design_Baseline.pdf) shows the design. Earlier D0-D2 files keep the details and reasons behind past choices.

## Main components

| Exact module name | Job | Design lead |
| --- | --- | --- |
| Resident controls | Show call/device states and provide clear call, Follow, Stop and Privacy inputs. | Gavin Lamphier |
| Call manager | Own local permission, call state and permission cancellation. | Austin Heiss |
| Audio/video calling | Handle accepted calls and confirm camera/microphone shutdown. | Austin Heiss |
| Person tracking | Track the selected resident with current, calibrated sensor readings. | Austin Heiss |
| Motion control | Check drive requests and deadlines, and measure stopping. | Liam Patel, with Austin Heiss on software |
| Robot platform | Hold the chassis, mast, electronics, sensors, power and test setup. | Liam Patel |
| Call server | Check account access, pairings and call outcomes. | Austin Heiss |
| Caregiver app | Provide the caregiver call screens and clear results. | Gavin Lamphier, with Austin Heiss on software |

Account access, notifications, settings and logs support these components. Gavin leads CAD, interaction and accessibility; Liam leads the hardware and parts work; I lead software, calls and sensing. [Tasklist.md](Tasklist.md) assigns the individual tasks.

## Sources and plan

The earlier [D0](Design_Diagrams/D0_High_Level_Design.tex), [D1](Design_Diagrams/D1_Detailed_Design.tex) and [D2](Design_Diagrams/D2_Detailed_Design.tex) contain the detailed design history. The [hardware notes](https://chatgpt.com/space/page_6abc4505e38881919bd0ed84d20f7bf5) were read November 29. The [implementation plan](Planning/README.md) gives the next tasks. Its future hours and spring dates are estimates to confirm.
