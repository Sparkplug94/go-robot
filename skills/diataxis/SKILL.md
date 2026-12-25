---
name: diataxis
description: Apply Diátaxis whenever creating, revising or reviewing documentation, including tutorials, how-to guides, README sections, setup instructions, technical reference and conceptual explanations.
---

# Write for the reader's immediate need

Use the [Diátaxis framework](https://diataxis.fr/start-here/). Before drafting, identify who is reading, what they can already do, and what they want to be able to do or understand when they leave. Inspect the actual project and its conventions. Preserve the requested format, scope and audience.

## Choose the form

Use two questions. Is the reader learning or working? Are they taking action or seeking knowledge? Follow an explicitly requested form. When several needs share a page, give them separate, clearly named sections or linked destinations. Avoid creating four documents by default.

- [Tutorial](https://diataxis.fr/tutorials/) — learning by doing. Design a guided encounter with one attainable outcome. Use the lesson checks below.
- [How-to guide](https://diataxis.fr/how-to-guides/) — accomplishing a real task. Name the goal in the title. Assume relevant competence. Give the shortest reliable route in working order, with decision points where circumstances matter. Put risks before consequential actions and show how to verify success or recover.
- [Reference](https://diataxis.fr/reference/) — looking up facts during work. Mirror the structure and names of the system. Use consistent entries with exact signatures, defaults, constraints, units, outputs and errors where relevant. Verify against the implementation. Keep examples small and representative.
- [Explanation](https://diataxis.fr/explanation/) — understanding a subject. Frame a question, trace causes and relationships, and explore tradeoffs or alternatives with concrete examples. Distinguish observations from interpretation. Link out for procedures.

## Check every instructional step

Before the reader acts, make both the action and its purpose clear. Tie the purpose to a concrete consequence in this task. For example, “Pass a fake port to the controller so you can inspect the bytes without moving the gripper.” A label like “Configure the port” leaves the reason unstated.

Read each step in sequence and ask “What am I doing, and why now?” If either answer requires guessing, supply the missing context. Prefer one short sentence. Share a rationale across closely related commands when it covers each one. Explain unfamiliar flags where they matter, skip paraphrases of obvious syntax, and cut background that can wait. A result shows whether it worked and cannot replace the reason for doing it.

## Design and rehearse a tutorial

1. Choose a single path and a concrete artifact. Establish the starting state, tools, permissions, working directory and any prior lesson. Choose safe, repeatable practice data and isolate side effects.
2. Give the learner a quick first success. Pair each small action with an observable result. Point to the particular line, value or change worth noticing. Teach through a deliberate variation the learner can undo.
3. Supply exact edits in sequence. Keep filenames, imports, commands and state consistent between steps and lessons. Resolve choices for the learner. Keep explanations brief and local. Move optional detours and background elsewhere.
4. End with evidence of the skill acquired. Restore intentional failures. Leave the learner in a known state and link to the next lesson when useful.
5. Rehearse from the stated starting point in a disposable copy when possible. Follow the published steps, including failures, recovery and handoffs. Check snippets, links, expected output and prerequisites. Fix gaps in the instructions. Report any untested external steps accurately.

For any form, review each paragraph against the reader's immediate purpose. Remove or relocate material that interrupts that purpose. Writing instructions does not authorize carrying out the reader's external actions.
