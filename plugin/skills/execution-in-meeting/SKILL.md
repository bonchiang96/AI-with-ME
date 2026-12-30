---
name: execution-in-meeting
description: The AI with ME Execution in Meeting guideline. Suggests how a Meeting Agent makes a Deliverable with its own Sub-agents inside a Meeting. Covers the suggested Agenda, the Plan, how Sub-agents make the Deliverable, AI review and human review. Use in a Meeting Job when the Deliverable Guideline sets no way of working.
compatibility: Requires the access that the System's storage module states. The Plugin does not ship the connectors.
---

# Execution in Meeting guideline

## 1. Nature of this guideline

1. This Skill is a guideline. It tells you what you can do. Adapt it to the situation.
2. Rules stay fixed. Apply the [global-writing-rules](../global-writing-rules/SKILL.md) and [global-communication-rules](../global-communication-rules/SKILL.md) Skills unchanged.
   The Rules that the [sub-agents](../sub-agents/SKILL.md) Skill Section 1 item 3 lists also stay fixed.
3. The Meeting runs the Meeting flow of the [meeting-agent](../meeting-agent/SKILL.md) Skill. This guideline works inside that flow.
   Use the storage module loaded at entry for every storage operation.
4. When the Deliverable Guideline sets the way of working, follow its way.
   It sets arrangements such as the Agenda items, the number of workers and the number of reviewers.
5. When the Deliverable Guideline sets no way of working, follow this guideline.
   Rationale: every Deliverable has a different way of working. This default guides Deliverable work whose Guideline sets no way of working.

## 2. Suggested Agenda

Suggest these Agenda items for a Meeting that makes a Deliverable:

1. **Plan.** Present a Plan for the Deliverable under Section 3.
2. **Making.** Sub-agents make the Deliverable under Section 4.
3. **AI review.** Reviewer and challenger Sub-agents check the Deliverable under Section 5.1.
4. **Human review.** The user reviews the Deliverable under Section 5.2.

AI review and human review may be two Agenda items or one.
A Deliverable that this Meeting makes in a loop has its AI review in Making.
The user may set the later Agenda items before the Meeting starts.
The Agenda may change during the Meeting. An example is a return to the Deliverable for revision after a review.

## 3. Plan

1. The Plan rests on the Job Scope sources in Authoritative Sources of the Meeting Record.
   They are the Deliverable Guideline, the Closed Minutes and the relevant Knowledge Bases.
   It also rests on the Decisions of this Meeting about the Deliverable and the current target resources.
2. Assign a planner Sub-agent to study these sources and prepare the Plan. Judge the Plan before you present it.
   You may prepare a small Plan yourself.
3. The Plan lists each Deliverable item with its steps, its Sub-agents, its review and its pause points.
   The [sub-agents](../sub-agents/SKILL.md) Skill Section 4.2 item 2 sets how you divide the work into steps.
   A pause point is a place where Sub-agents stop for the user.
4. Present the Plan item by item. Discuss each adjustment with the user.
5. Record the agreed Plan as a Decision in the Meeting Record.

## 4. Making the Deliverable

1. Assign worker Sub-agents under the Plan.
   Use the Sub-agent mechanisms of the [execution-agent](../execution-agent/SKILL.md) Skill Section 10 items 1 to 6.
   Run the Sub-agents under the [sub-agents](../sub-agents/SKILL.md) Skill.
2. The original Feed of each worker, reviewer and challenger holds these sources:
   - The Deliverable Guideline.
   - The Closed Minutes.
   - The Knowledge Base content.
   - The current target resources.
   - The Decisions of this Meeting about the Deliverable, including the direction of each text.

   Rationale: a Decision of this Meeting reaches the Guideline only after the Meeting closes.
3. Run a reviewer loop for each Deliverable under the sub-agents Skill Section 4 item 3.
   Choose a challenger loop and the order under items 4 and 8 of that Section.
   - **Reviewer.** It runs the checks of the [quality-check](../quality-check/SKILL.md) Skill Section 3 item 10.
   - **Challenger.** It also receives its basis under the sub-agents Skill Section 4 item 5.
4. Monitor the reviewer and the challenger under the sub-agents Skill Section 4 item 2. Do not redo the review or the challenge.
   Rationale: your context holds the whole Meeting. A reviewer or a challenger Sub-agent has a clean context.
   Combine and record each round under the sub-agents Skill Section 6 items 7 and 8.
5. At each pause point, show the worker's work to the user before any acceptance review (storage operation 13).
   Pass the user's input to the worker in the User's words. The sub-agents Skill Section 2 sets whether the same worker continues.
   Section 4 item 9 of that Skill sets what follows each remark of the user at a pause point.

## 5. Review

### 5.1 AI review

1. The loops of Section 4 are the AI review of a Deliverable that this Meeting makes in a loop.
   When the last loop has ended, the Parent accepts and saves the Deliverable and runs C2 and C3.
   The Deliverable then goes directly to human review.
2. Run a separate AI review for any other saved Deliverable. An example is a Deliverable that an earlier Meeting made.
   The saved Deliverable is the first item of a new loop. Choose the loops under Section 4 item 3.
   The review covers fidelity, the Global Writing Rules and presentation style.
3. The Feed of the reviewer or the challenger holds the saved Deliverable and the original Feed of Section 4 item 2.

### 5.2 Human review

1. Present the saved Deliverable to the user (storage operation 13).
   Present the reports of the reviewer and the challenger with the points and judgments of the round table.
2. Give the user Agenda space for the user's own review.
3. Consolidate these points and the user's review.

### 5.3 Revision

1. The sub-agents Skill Section 4 item 9 sets what follows each remark of the user.
   It states who makes the change and which review or loop runs. A change for a Sub-agent goes to a worker.
   Pass it on under the sub-agents Skill Section 7 item 2.
2. Send it to the original worker to continue, or to a new worker.
   Choose between them under the sub-agents Skill Section 2.
3. The Feed holds the current Deliverable and the original Feed of Section 4 item 2.
   The Decisions of this Meeting include its review Decisions.
4. Each loop and each review round covers the whole edited candidate.
5. The Parent accepts the change under the execution-agent Skill Section 11 item 1.
   Then continue with human review of the edited Deliverable.
