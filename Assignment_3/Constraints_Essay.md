# In-Home Assistive Robot

**Assignment 3 - Project Constraints Essay**  
**Team:** Gavin Lamphier - Industrial Design; Liam Patel - Mechanical Engineering; Austin Heiss - Computer Science  
**Prepared:** November 29, 2026

## Economic

Economic constraints apply because our custom-built robot needs a chassis, motors, battery protection, depth sensing, a display, and call hosting, while no final budget amount or complete bill of materials is recorded. We will compare hardware and recurring-service estimates before selecting the onboard computer, keeping the first demonstration to one resident, one caregiver, and one supervised indoor route. The cost-versus-security trade-off is that onboard stopping and privacy controls require local hardware resources, but we retain them locally so network loss or a paid service cannot prevent the resident from stopping movement or capture.

## Ethical

Ethical constraints apply because video calling and person tracking occur inside the homes of older or disabled adults, where residents and visitors need control over observation. Our design requires separate resident permission for each call and for following, local Stop and Privacy controls, and no automatic restart after permission is withdrawn. The initial prototype will store no call audio or video and will exclude bathrooms from its permitted route and camera view, limiting remote check-in convenience to protect household privacy.

## Security

Security constrains the caregiver app, call server, and robot because a remote account must not gain camera or movement access merely by connecting. The deployment design requires authenticated caregiver accounts, active caregiver-robot pairing, and encrypted signaling and media, while the robot checks the resident's current permissions locally. Because the current call bench uses fixture identities on one computer, remote authentication, permission revocation, and network-failure tests must pass before a real household trial.

## Diversity and Cultural

Diversity and Cultural constraints apply because our intended resident users include people with limited reach, dexterity, vision, hearing, or familiarity with smartphones. Resident controls must therefore work from a seated position through plainly labeled large buttons, scalable high-contrast text, and status cues that do not rely on color alone or require a resident-owned smartphone. Gavin will evaluate call acceptance, Stop, and Privacy with varied text size, reach, and assistance needs before we claim that the interface serves the intended users.
