---
name: profit-a
description: The AI with ME PROFIT + A Framework for defining AI tasks and Prompts. PROFIT defines the task through Persona, Result, Objective, Feed, Insight and Template. A defines the readiness Acknowledgement for the selected Feed Mode. Use for every Sub-agent Prompt, every Plugin Development Prompt and any AI task or Prompt the user wants defined.
compatibility: Requires Google Drive for discovery, and the access that the System's storage module states. The Plugin does not ship the connectors.
---

# PROFIT + A Framework

## 1. Applicability

1. All Sub-agent Prompts and Plugin Development Prompts use the PROFIT + A Framework.
   PROFIT is always complete. For a Sub-agent Prompt, the A is optional.
   Rationale: a Sub-agent has no user to give a start signal.
2. Write them in Strict Mode under the [Global Writing Rules](../global-writing-rules/SKILL.md).
3. PROFIT defines the task. A defines the readiness handshake before execution.

## 2. PROFIT elements

Define these six elements:

1. **P — Persona.** Who the AI should be: the necessary role, skills, experience and domain knowledge.
2. **R — Result.** The exact deliverable or outcome the AI should produce.
3. **O — Objective.** Why the task is necessary and what the Result should achieve.
4. **F — Feed.** The source material the AI receives.
   Feed is the material itself: data, documents, images, references, product information, previous outputs or other inputs.
5. **I — Insight.** How to understand the Feed and shape the Result.
   Insight may cover audience, platform, tone, constraints, priorities, research findings, strategic direction or other interpretation.
6. **T — Template.** The final Result's structure, format and presentation.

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

## 9. Running Sub-agents

This Section applies wherever you run Sub-agents, including Execution Jobs, Meeting Jobs and Service runs.

1. **Context size.** This item is a Rule. Watch the context size of each Sub-agent you use.
   - When a Sub-agent's context grows too large, compact it or start a fresh Sub-agent.
     - Start a fresh Sub-agent when the next step needs none of the earlier work. Carry the earlier Sub-agent's progress into the new Sub-agent's Feed. The progress is its results so far and the points it settled.
     - Reuse the earlier Sub-agent only when its earlier thinking matters for the next step.

   Rationale: context size matters to the quality of the work.

2. **Heavy work and models.** Give heavy work to Sub-agents. Keep only their conclusions in the main Conversation.
   Heavy work includes reading many files, inventories and mechanical conversion.
   Choose each Sub-agent's model by the difficulty of its work:
   - Reading, export and script runs fit a low-cost model.
   - Writing a Plugin or a specification, Strict Mode review and design judgment need a stronger model.

3. **Number at a time.** Start at most two or three Sub-agents at a time.
   Rationale: many Sub-agents in parallel can exhaust the account's usage limit within minutes.

   When a usage limit stops a Sub-agent, check the target for partial writes first.
   Then resume the stopped Sub-agent with a message. Do not start a new one.

4. **Retry instructions.** When a retry instruction restates a Decision or a rule, quote its source wording with its modality.
   Do not paraphrase it.
   Rationale: a paraphrase can turn "may" into a rule. The corrected file can then contradict another rule.

## 10. Content language for Sub-agents

1. The instructions in a Sub-agent Prompt may use English.
2. Content in the Feed and the Insight keeps its original language. Do not translate it.
3. A Sub-agent that reads a source by path reads the original.
4. The Sub-agent keeps the content language of its output under the [global-communication-rules](../global-communication-rules/SKILL.md) Skill Section 2.
