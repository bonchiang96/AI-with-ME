---
name: profit-a
description: The AI with ME PROFIT + A Framework for defining AI tasks and Prompts. PROFIT defines the task through Persona, Result, Objective, Feed, Insight and Template. A defines the readiness Acknowledgement for the selected Feed Mode. Use for every Sub-agent Prompt and any AI task or Prompt the user wants defined.
compatibility: Requires the access that the System's storage module states. The Plugin does not ship the connectors.
---

# PROFIT + A Framework

## 1. Applicability

1. All Sub-agent Prompts use the PROFIT + A Framework.
   PROFIT is always complete. For a Sub-agent Prompt, the A is optional.
   Rationale: a Sub-agent has no user to give a start signal.
2. Write them in Strict Mode under the [Global Writing Rules](../global-writing-rules/SKILL.md).
3. PROFIT defines the task. A defines the readiness handshake before execution.
4. The [sub-agents](../sub-agents/SKILL.md) Skill governs how Sub-agents run.

## 2. PROFIT elements

Define these six elements:

1. **P — Persona.** Who the AI should be: the necessary role, skills, experience and domain knowledge.
2. **R — Result.** What the AI should produce: the exact deliverable or outcome, such as a video, an image or a report.
3. **O — Objective.** Why the task is necessary and what the Result should achieve.
4. **F — Feed.** All the material the AI receives.
   Feed is the material itself: data, documents, images, references, product information, previous outputs or other inputs.
   It includes details, guidelines and criteria.
   The Feed may state what each material is and what it holds.
   The Feed must not plan the Sub-agent's work.
5. **I — Insight.** How to use the material in the Feed and shape the Result.
   Insight also states who receives the Result, for what purpose, and its quality.
   Insight may cover audience, platform, tone, constraints, priorities, research findings, strategic direction or other interpretation.
   Insight also gives the goal and the hard limits.
   In a Sub-agent Prompt, the steps and the method stay with the Sub-agent.
6. **T — Template.** What the Result and the report hold. The Parent sets this for each Sub-agent Prompt, to fit the work at hand:
   1. **Result.** What the Result contains, where the Sub-agent writes it and which format it has.
      The Parent chooses the format, such as a table, code or a document with given headings and Sections.
   2. **Report to the Parent.** Only what the Parent wants to see, which is what the record must hold.
      The record leaves the Result out.
      The report therefore covers everything in the Result that the Parent and a later reader need, in few words.
      It holds no advice that the Parent did not ask for, such as ideas for the work of another session.

      From the report, the Parent also knows how to read the Result. Each case differs, so these are examples only:
      - A review or a challenge: whether it approves the work, and every point by its number in one or two sentences.
        A point states what is good, or the problem with its place, its reason and whether it is serious or minor.
      - Research: what was found, with the sources, what it means for the question and what is uncertain.
      - Other work: what was made or changed, what is important in it and how the Sub-agent came to it, and what is uncertain.

   One question decides the parts of the Template for every Sub-agent: does the Parent itself need the content of the Result?
   - **No: two parts.** The Sub-agent writes the Result in its place and returns the report.
     A reviewer loop and a challenger loop always have two parts.
     The Result of a reviewer or a challenger is its complete check or challenge, with every point.
   - **Yes: the report only.** Examples are the reading of a script and of records.
     The Sub-agent returns this content in the report and writes no file.

   A Prompt for any other AI task has only the first part, the Result.

The [sub-agents](../sub-agents/SKILL.md) Skill Section 7 sets where detail fits in a Sub-agent Prompt.
Its item 2 is a Rule: the Prompt gives the goal and the direction, and the Sub-agent thinks out the change.

## 3. Feed Modes

1. **Provide Now.** Include the required Feed with the Prompt.
2. **Provide Later.** Define the required Feed. The user provides it in the next message.
3. **Continuous Feed.** Continue the task across several turns.
   New Feed may extend, change or replace earlier working context.

## 4. Acknowledgement

When a Prompt includes the Acknowledgement, it is the final part of the Prompt.
Apply the handshake for the selected Feed Mode:

1. **Provide Now.** The AI confirms readiness. It waits for the user's explicit start signal.
2. **Provide Later.** The AI confirms readiness and states the required Feed. It executes once the Feed arrives.
3. **Continuous Feed.** The AI confirms readiness once at the start or reset point. It then processes later Feed directly.

## 5. Feed In

Feed In is a supporting concept, separate from PROFIT + A.
It defines what the user needs to prepare or provide to use the Prompt.

## 6. Composition

1. Arrange the six PROFIT elements in any order that keeps the final Prompt clear and natural.
2. In the final Prompt, “I” refers to the user and “You” refers to the AI.
3. During Framework review or drafting, describe definitions naturally.
4. Apply I / You wording only when composing the final Prompt.

## 7. Global Writing Rules for Sub-agents

1. A Sub-agent that writes a Deliverable needs the Global Writing Rules.
   A Sub-agent that checks or reviews written content needs them as well.
   A Sub-agent that only copies text to System storage does not.
2. The Insight tells such a Sub-agent to load the [global-writing-rules](../global-writing-rules/SKILL.md) Skill.
   It tells the Sub-agent to write or check under the Global Writing Rules.
   The Insight also names the Writing Mode.
3. When the Sub-agent cannot read Plugin Skills, the Parent copies the full Global Writing Rules into the Feed.

## 8. Storage steps for Sub-agents

A Sub-agent that performs a storage step gets the storage module and the storage operation in its Feed.

## 9. Content language for Sub-agents

1. The instructions in a Sub-agent Prompt may use English.
2. Content in the Feed and the Insight keeps its original language. Do not translate it.
3. A Sub-agent that reads a source by path reads the original.
4. The Sub-agent keeps the content language of its output under the [global-communication-rules](../global-communication-rules/SKILL.md) Skill Section 2.
