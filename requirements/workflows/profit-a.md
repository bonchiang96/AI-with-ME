# PROFIT + A Framework

Return to the [Requirements Overview](../README.md).

## 1. PROFIT + A Framework

1. **Framework purpose.** PROFIT + A must provide a reusable Framework for defining AI tasks and Prompts.
   PROFIT defines the task. A defines the readiness handshake before execution.

2. **Prompt applicability.** All Sub-agent Prompts must use the PROFIT + A Framework.
   PROFIT is always complete. For a Sub-agent Prompt, the A is optional.
   Rationale: a Sub-agent has no user to give a start signal.
   Apply Strict Mode under [Global Writing Rules](../global-writing-rules.md).
   The [Sub-agents](../guidelines/sub-agents.md) module governs how Sub-agents run.

3. **PROFIT elements.** Define these six elements for the task:

   1. **P — Persona.** Define who the AI should be for the task, including the necessary:
      - Role.
      - Skills.
      - Experience.
      - Domain knowledge.
   2. **R — Result.** Define what the AI should produce: the exact deliverable or outcome, such as a video, an image or a report.
   3. **O — Objective.** Define why the task is necessary and what the Result should achieve.
   4. **F — Feed.** Identify all the material the AI receives to perform the task.
      Feed is the material itself. It may include:
      - Data.
      - Documents.
      - Images.
      - References.
      - Product information.
      - Previous outputs.
      - Details, guidelines and criteria.
      - Other inputs.

      The Feed may state what each material is and what it holds.
      The Feed must not plan the Sub-agent's work.
   5. **I — Insight.** Define how the material in the Feed should be used and how the Result should be shaped.
      Insight also states who receives the Result, for what purpose, and its quality.
      Insight may include:
      - Audience.
      - Platform.
      - Tone.
      - Constraints.
      - Priorities.
      - Research findings.
      - Strategic direction.
      - Other interpretation.

      Insight also gives the goal and the hard limits.
      In a Sub-agent Prompt, the steps and the method stay with the Sub-agent.
   6. **T — Template.** Define what the Result and the report hold.
      The Parent sets this for each Sub-agent Prompt, to fit the work at hand:
      1. **Result.** What the Result contains, where the Sub-agent writes it and which format it has.
         The Parent chooses the format, such as a table, code or a document with given headings and Sections.
      2. **Report to the Parent.** Only what the Parent wants to see, which is what the record must hold.
         The record leaves the Result out.
         The report therefore covers everything in the Result that the Parent and a later reader need, in few words.
         It holds no advice that the Parent did not ask for, such as ideas for the work of another session.
         Rationale: a Sub-agent otherwise thinks for other sessions.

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

   [Sub-agents Section 7](../guidelines/sub-agents.md#7-instruction-detail) sets where detail fits in a Sub-agent Prompt.
   Its Section 7.2 is a Rule: the Prompt gives the goal and the direction, and the Sub-agent thinks out the change.

4. **Feed Modes.** Use the applicable mode:

   1. **Provide Now.** Include the required Feed with the Prompt.
   2. **Provide Later.** Define the required Feed. The user provides it in the next message.
   3. **Continuous Feed.** Continue the task across multiple turns.
      New Feed may affect earlier working context through:
      - Additions.
      - Changes.
      - Replacement.

5. **Acknowledgement.** When a Prompt includes the Acknowledgement, it must remain the final part of the Prompt.
   Apply the readiness handshake for the selected Feed Mode:

   1. **Provide Now.** The AI confirms readiness. It waits for the user's explicit start signal before execution.
   2. **Provide Later.** The AI performs these steps:
      1. Confirm readiness.
      2. State the required Feed.
      3. Execute once that Feed is provided.
   3. **Continuous Feed.** The AI confirms readiness once at the start or reset point.
      It then processes subsequent Feed directly.

6. **Feed In.** Feed In is a supporting concept, separate from PROFIT + A.
   It defines what the user needs to prepare or provide to use the Prompt.

7. **Prompt composition.** Arrange the six PROFIT elements in any order that makes the final Prompt clear and natural.
   In the final Prompt:

   - I refers to the user.
   - You refers to the AI.

   During Framework review or drafting, describe definitions naturally.
   Do not force I / You wording before composing the final Prompt.

8. **Global Writing Rules for Sub-agents.** A Sub-agent that writes a Deliverable needs the Global Writing Rules.
   A Sub-agent that checks or reviews written content needs them as well.
   A Sub-agent that only copies text to System storage does not.

   The Insight tells such a Sub-agent to load the Global Writing Rules Skill.
   It tells the Sub-agent to write or check under the Global Writing Rules.
   The Insight also names the Writing Mode.
   When the Sub-agent cannot read Plugin Skills, the Parent copies the full Global Writing Rules into the Feed.

9. **Storage steps for Sub-agents.** A Sub-agent that performs a storage step gets the storage module and the storage operation in its Feed.

10. **Content language for Sub-agents.** The instructions in a Sub-agent Prompt may use English.
    Content in the Feed and the Insight keeps its original language and is not translated.
    A Sub-agent that reads a source by path reads the original.
    The Sub-agent keeps the content language of its output under [Global Communication Rules Section 2](../global-communication-rules.md#2-language).
