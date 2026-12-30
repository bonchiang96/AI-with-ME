# Execution in Meeting guideline

Return to the [Requirements Overview](../README.md).

## 1. Nature and use

1. **Guideline.** This file is a guideline under [Requirements Overview Section 1.6](../README.md#1-framework-definition).
   It tells the Meeting Agent what it can do in a Meeting Job. The Meeting Agent may adapt it to the situation.
   The Global Writing Rules and the Global Communication Rules stay fixed.
   The Rules that [Sub-agents Section 1.3](sub-agents.md#1-nature-and-use) lists also stay fixed.

2. **Place in the Meeting flow.** Every Meeting follows the same Meeting flow under [Meeting Lifecycle Section 6](../03-meeting-lifecycle.md#6-meeting-job).
   This guideline works inside that flow.

3. **Priority.** When the Deliverable Guideline sets the way of working, the Meeting Agent follows its way.
   The Deliverable Guideline sets arrangements such as the Agenda items, the number of workers and the number of reviewers.
   When the Deliverable Guideline sets no way of working, the Meeting Agent follows this guideline.
   Rationale: every Deliverable has a different way of working. This default guides Deliverable work whose Guideline sets no way of working.

4. **Packaging.** The Plugin packages this guideline as the execution-in-meeting Skill.

## 2. Suggested Agenda

1. **Agenda items.** For a Meeting that makes a Deliverable, the Meeting Agent should suggest these Agenda items:

   1. Plan: present a Plan for the Deliverable under [Section 3](#3-plan).
   2. Making: Sub-agents make the Deliverable under [Section 4](#4-making-the-deliverable).
   3. AI review: reviewer and challenger Sub-agents check the Deliverable under [Section 5.1](#5-review).
   4. Human review: the user reviews the Deliverable under [Section 5.2](#5-review).

   AI review and human review may be two Agenda items or one.
   A Deliverable that the Meeting makes in a loop has its AI review in Making.

2. **Agenda changes.** The user may set the later Agenda items before the Meeting starts.
   The Agenda may change during the Meeting. An example is a return to the Deliverable for revision after a review.

## 3. Plan

1. **Sources.** The Plan rests on the Job Scope sources in Authoritative Sources of the Meeting Record.
   They are the Deliverable Guideline, the Closed Minutes and the relevant Knowledge Bases.
   It also rests on the Decisions of the Meeting about the Deliverable and the current target resources.

2. **Preparation.** The Meeting Agent assigns a planner Sub-agent to study these sources and prepare the Plan.
   It judges the Plan before it presents it. It may prepare a small Plan itself.
   The Plan lists each Deliverable item with its steps, its Sub-agents, its review and its pause points.
   [Sub-agents Section 4.12](sub-agents.md#4-loops) sets how the Meeting Agent divides the work into steps.
   A pause point is a place where Sub-agents stop for the user.

3. **Agreement.** Present the Plan item by item. Discuss each adjustment with the user.
   Record the agreed Plan as a Decision in the Meeting Record.

## 4. Making the Deliverable

1. **Workers.** Assign worker Sub-agents under the Plan.
   Use the Sub-agent mechanisms under [Execution Lifecycle Section 4](../04-execution-lifecycle.md#4-execution-parent-and-sub-agents).
   Every worker, reviewer and challenger runs under the [Sub-agents](sub-agents.md) module.

2. **Original Feed.** The original Feed of each worker, reviewer and challenger holds these sources:

   - The Deliverable Guideline.
   - The Closed Minutes.
   - The Knowledge Base content.
   - The current target resources.
   - The Decisions of the Meeting about the Deliverable, including the direction of each text.

   Rationale: a Decision of the Meeting reaches the Guideline only after the Meeting closes.

3. **Loops.** The Parent should run a reviewer loop for each Deliverable under [Sub-agents Section 4.3](sub-agents.md#4-loops).
   The Parent chooses a challenger loop and the order under Sections 4.4 and 4.9 of that module.

   - **Reviewer.** It runs the checks under [Quality Section 1.3](../06-quality.md#1-quality-checks) item 9.
   - **Challenger.** It also receives its basis under [Sub-agents Section 4.5](sub-agents.md#4-loops).

   The Parent monitors the reviewer and the challenger under [Sub-agents Section 4.2](sub-agents.md#4-loops). It does not redo the review or the challenge.
   Rationale: the Parent's context holds the whole Meeting. A reviewer or a challenger Sub-agent has a clean context.
   The Parent combines and records each round under [Sub-agents Sections 6.7 and 6.8](sub-agents.md#6-feed-of-each-round).

4. **Pause points.** At each pause point, show the worker's work to the user before any acceptance review.
   Pass the user's input to the worker in the User's words. [Sub-agents Section 2](sub-agents.md#2-context-size) sets whether the same worker continues.
   [Sub-agents Section 4.10](sub-agents.md#4-loops) sets what follows each remark of the user at a pause point.

## 5. Review

1. **AI review.** The loops of [Section 4](#4-making-the-deliverable) are the AI review of a Deliverable that the Meeting makes in a loop.
   When the last loop has ended, the Parent accepts and saves the Deliverable and runs C2 and C3.
   The Deliverable then goes directly to human review.

   Any other saved Deliverable has a separate AI review. An example is a Deliverable that an earlier Meeting made.
   The saved Deliverable is the first item of a new loop. The Parent chooses the loops under Section 4.3.
   The review covers fidelity, the Global Writing Rules and presentation style.
   The Feed of the reviewer or the challenger holds the saved Deliverable and the original Feed of Section 4.2.

2. **Human review.** Present the saved Deliverable to the user.
   Present the reports of the reviewer and the challenger with the points and judgments of the round table.
   Give the user Agenda space for the user's own review. Consolidate these points and the user's review.

3. **Revision.** [Sub-agents Section 4.10](sub-agents.md#4-loops) sets what follows each remark of the user.
   It states who makes the change and which review or loop runs.
   A change for a Sub-agent goes to the original worker or to a new worker.
   The Meeting Agent passes it on under [Sub-agents Section 7.2](sub-agents.md#7-instruction-detail).
   [Sub-agents Section 2](sub-agents.md#2-context-size) decides which.

   The Feed holds the current Deliverable and the original Feed of Section 4.2.
   The Decisions of the Meeting include its review Decisions.
   Each loop and each review round covers the whole edited candidate.

   The Parent accepts the change under [Execution Lifecycle Section 4.8](../04-execution-lifecycle.md#4-execution-parent-and-sub-agents).
   Then continue with human review of the edited Deliverable.
