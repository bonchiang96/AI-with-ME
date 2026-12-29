---
name: quality-check
description: The AI with ME quality checks. Defines checks C1 to C6, from writing checking and save checks to fidelity, reader and whole-result checks. Each check states what it covers, who performs it, its steps and how its result is recorded. Use at every Lifecycle or Workflow step that names a check, and whenever a Job or item needs a check.
compatibility: Requires the access that the System's storage module states. The Plugin does not ship the connectors.
---

# Quality Check

## 1. Use

1. Every Agent verifies the latest saved version of each Deliverable it creates or modifies.
   Verification of a Working Document does not replace verification of separate Deliverables.
2. A check that a Lifecycle or Workflow step names is required. Run it at that step.
3. At every other point, propose the checks that fit the Job or the item.
   Run a proposed check only after the user confirms it. An item does not need every check.
4. Use the storage module loaded at entry for every storage operation.
5. Apply output-specific checks that the assigned role and the Deliverable require.

The checks are:

| Check | Name | Performed by |
| --- | --- | --- |
| C1 | Writing checking | A new reviewer Sub-agent. Without a Sub-agent, the author. In a loop, see Section 3 item 10. |
| C2 | Save check | The Agent that saves the artifact. |
| C3 | Formatting check | The Agent that saves the artifact. |
| C4 | Content and fidelity check | A reviewer Sub-agent. In a loop, see Section 3 item 10. |
| C5 | Reader check | A new reader Sub-agent. |
| C6 | Whole-result check | A reviewer Sub-agent. |

## 2. Roles

1. **Self.** The Agent that wrote or saved the item performs the check.
2. **New reviewer Sub-agent.** A Sub-agent that did not write the item. It receives only the final version and the rules it checks against.
3. **New reader Sub-agent.** A Sub-agent that did not write the item. It reads only the final text, as the intended reader.
4. **Reviewer Sub-agent.** A Sub-agent that did not write the item. It reviews the item against its sources and rules.
5. **Parent.** When a reviewer Sub-agent runs a check, the Parent does not redo that review.
   The Parent does not read the delivered work itself. It judges the work through the reports and the points that they lead to.
   The [sub-agents](../sub-agents/SKILL.md) Skill Section 4 item 2 sets what the Parent reads.
   - Check that the reason behind each item that you read in the reviewer's findings is correct. This includes the items the reviewer passed.
   - Judge whether each problem that you read there is reasonable. Remove each problem that is not.
     The worker responds to each other problem under Section 4 item 6 of that Skill. The check then runs again under Section 3 item 6.
6. Give each Sub-agent its Prompt under the [profit-a](../profit-a/SKILL.md) Skill.
   A Sub-agent that checks written content receives the Global Writing Rules under Section 7 of that Skill.
7. Run each reviewer and reader Sub-agent under the [sub-agents](../sub-agents/SKILL.md) Skill.
   When a check runs a reviewer loop, the loop follows that Skill.

## 3. Common rules

These rules apply to every check.

1. **User information.** Information the user provides is certified by the user.
   Never mark it FAIL, unverified or Unable to Verify for lack of third-party sources.
2. **Actual checks.** Record PASS only for a check you actually performed.
   Record no PASS from an earlier run, an earlier source, a draft or a pre-translation version.
3. **Length figures.** A length figure is a reference only. It is never a target or a minimum.
   Check whether the content is complete and clear. Never check a Deliverable's word count against a length figure.
   Tell each reviewer this rule in its Prompt.
4. **Findings.** Each checked item needs:
   - Exact source and target references.
   - Criteria.
   - Evidence.
   - Findings.
   - A result: PASS, FAIL or Unable to Verify.

   A reviewer Sub-agent shows both sides: what the item meets and what it does not meet.
   A reviewer or a reader Sub-agent writes its findings in its Result.
   When the Parent itself needs all of them, the report holds them instead, under the [profit-a](../profit-a/SKILL.md) Skill Section 2 item 6.
   An example is C1 on text that the Parent wrote.
   A finding of a Sub-agent states the problem, its place and its reason. The author decides the change.
   The [sub-agents](../sub-agents/SKILL.md) Skill Section 7 item 2 holds this Rule.
5. **Evidence.** Report inadequate evidence without presuming compliance.
   A fidelity finding names the place where the divergence starts and its final impact.
6. **Correction.** Correct every FAIL of a check you run yourself.
   For a Sub-agent's draft, the [sub-agents](../sub-agents/SKILL.md) Skill Section 4 item 7 sets who makes the correction.
   For a reviewer Sub-agent's findings, the Parent judges and removes problems under Section 2 item 5.

   Outside a loop, run the check again on each corrected item. For C1, Section 4.1 item 4 sets the rounds.
   In a loop, item 10 applies.
   A review-only QA Job reports each FAIL and does not correct it.
7. **Where results go.** The Parent records the result of every check in the record of the work:
   - A Meeting: the Meeting Record, inside its Agenda item or its Post-Meeting Action Log.
     A check that runs after the Meeting closes goes into the Post-Meeting Action Log.
   - A Job: Chapter 4 Execution & QA Log of the Job Record.
   - Final Minutes also record the results of the checks before the close in Chapter 5 Sources & Quality Verification.

   Name who performed each check: the Agent itself or the Sub-agent by its role.
   Without a genuine Sub-agent, the author runs a separate complete pass of the check itself. Record that.
8. **Sub-agent reports.** A Sub-agent report is part of the Meeting Record or the Job Record as evidence.
   Paste the full report, or record the parts you choose, such as a table of the reviewed items.
   Record every point of a reviewer or a challenger in full, from its Result or its report.
   In a loop, the sub-agents Skill Section 6 item 8 sets what each round records.
   Record the report when it arrives, before any cleanup of the working folder.
9. **Language.** Apply the language rules of the [global-communication-rules](../global-communication-rules/SKILL.md) Skill.
10. **Checks in a loop.** When a Sub-agent makes a draft in a loop, C4 runs inside the loop. For text under C1, C1 also runs there.
    - The worker runs these checks as its own QA on each version it delivers, including its last change at the loop maximum.
    - The reviewer runs these checks on each version it receives.
      The sub-agents Skill Section 4 item 3 states where this loop runs.
    - The challenger challenges whether the version is good and suitable.
      The worker's own QA covers the changes it makes in the challenger loop.
    - When the last loop has ended under the [sub-agents](../sub-agents/SKILL.md) Skill Section 5 item 3, these checks are complete.
    - After user review, the sub-agents Skill Section 4 item 9 sets which review rounds and loops run.
      These checks run in them too.

    Rationale: a check that no further change follows has no effect.

## 4. Checks

### 4.1 C1 Writing checking

C1 checks the text against the Global Writing Rules, its Writing Mode and the language rules.
The author then corrects and enhances the text.

1. **Applies to.** Final Minutes, Knowledge Bases and text Deliverables.
   Other outputs follow the Global Writing Rules without separate checking.
   Examples are Meeting Records, Job Records, Deliverable Guidelines, Identity Context and inbox messages.
   Non-text Deliverables, such as a website, are outside C1.
2. **Performed by.** A new reviewer Sub-agent checks the final version.
   Without a genuine Sub-agent, the author checks it under Section 3 item 7.
   In a loop, Section 3 item 10 sets who runs C1.
   For a text Deliverable, the author also runs C1 as part of its own QA.
3. **Steps.**
   1. Run C1 on the complete final version, in its final language.
      Storage operation 4 states which saved version C1 runs on.
      In a loop, run C1 on each version that the worker delivers.
   2. Outside a loop, give the reviewer only the final version, its Writing Mode and the Global Writing Rules.
   3. The reviewer checks the text against every rule of the [global-writing-rules](../global-writing-rules/SKILL.md) Skill and its Writing Mode.
   4. The reviewer states each place that the author can correct or improve.
      Each feedback item states the problem, its place and its reason under Section 3 item 4.
      The author writes the new text. C1 never translates the content.
   5. When the Agent can run a script, include a mechanical scan:
      - Strict Mode: every semicolon, including "；", and every sentence over its length limit.
        Count words in English sentences. Count units in Chinese and mixed Chinese-English sentences.
      - Standard Mode: every paragraph over six sentences.
   6. Check the language under the global-communication-rules Skill Section 2:
      1. The content keeps its original language, or the content language that an instruction sets under Section 2.4.
      2. In Final Minutes, each material Decision keeps its User's words under Section 2.8.
         A Decision that the Agent proposed and the user approved keeps no User's words.
      3. In Knowledge Bases, User's words stay with the knowledge they explain.
      4. User's words stay untranslated. C1 does not check the wording of User's words.
   7. In Final Minutes, confirm that no user example, imagined situation or thinking aloud is recorded as a Decision.
   8. The author first judges each feedback item about the Global Writing Rules against the rule and the text.
      It applies each item that is right. For each other item, it states why.
      The author of a Sub-agent's draft is that Sub-agent, not the Parent.
   9. Leave out feedback that changes the meaning. For a Sub-agent's draft, the Parent judges this under Section 2 item 5.
      For other text, the author makes the final judgment.
   10. The author corrects the text for every feedback item that is right. The items cover:
       - Wording, structure and terminology.
       - Ambiguity and sentence construction.
       - Paragraph structure.
       - Negative echo and defensive thinking.
       - Strict Mode rules.
       - Content language and the placement of User's words.
4. **Rounds.** Outside a loop, one reviewer round is enough.
   In a loop, the sub-agents Skill Section 5 sets the rounds.
   Text Deliverables also follow the review rounds of their Workflow.

   In user review, a change that a Sub-agent makes gets its C1 in its review round or its loop.
   A small change needs no new C1. Run it again only when the user asks.
   Rationale: the user has read the final version.
5. **Result.** C1 is PASS only after the text is corrected for every feedback item that is right.
   Record the result, the reviewer and whether the mechanical scan ran.

Rationale: an Agent that checks its own writing tends to record PASS without checking. A reviewer who did not write the text reads it as a reader does.

### 4.2 C2 Save check

C2 checks that the saved artifact is complete and meets its Operating Guide.

1. **Applies to.** Final Minutes and every other Deliverable, after it is saved.
   Meeting Records need accurate, verified persistence only. They need no C2.
2. **Performed by.** Self.
3. **Steps.**
   1. Read back the complete saved artifact (storage operation 10). A draft in the Conversation is not evidence.
   2. Check each Local QA criterion in the artifact's Operating Guide.
   3. For text under C1, confirm that C1 ran and that the saved text matches the checked version.
      These changes also match:
      - The worker's last change at the loop maximum. The worker ran C1 on it under Section 3 item 10.
      - Changes from user review.
      - The one or two wrong words that the Parent corrects at the final save.
        The sub-agents Skill Section 4 item 7 allows this correction.
   4. Run C3 on the saved artifact.
   5. Correct every failure under Section 3 item 6. Read back the saved artifact again.
4. **Result.** Record PASS or FAIL for C2 and C3 with the findings.
   For Final Minutes, record them in the Post-Meeting Action Log of the Meeting Record.

### 4.3 C3 Formatting check

C3 checks heading levels and readability.

1. **Applies to.** Final Minutes, Job Records and Deliverables.
   Run C3 after creating and saving a Job Record or Final Minutes, and again at Protocol completion.
   Routine edits need not each trigger C3.
2. **Performed by.** Self.
3. **Steps.**
   1. Check each heading level against the artifact's Operating Guide.
   2. Check that the Formatting gives a readable hierarchy, a natural information flow, visual balance and quick navigation.
   3. Check that it helps readers follow, understand and scan the artifact.
   4. Apply the rules for the artifact format: Google Docs, Markdown or another format.
4. **Result.** Record PASS or FAIL with the findings.

### 4.4 C4 Content and fidelity check

C4 checks that the content is complete, correct, inside the approved Scope and faithful to its sources.

1. **Applies to.** Every Deliverable and Final Minutes, against their Decisions, Deliverable Guideline and sources.
2. **Performed by.** A reviewer Sub-agent. The Parent judges its findings under Section 2 item 5.
   In a loop, Section 3 item 10 sets who runs C4.
3. **Steps.**
   1. Compare the full substantive meaning of the whole item with the Decisions, the Deliverable Guideline and the sources.
      Cover intent, requirements, constraints, qualifications and approved revisions.
   2. Find omissions, weakening, excessive editing, unauthorized additions and changed requirements.
   3. Check every example and every premise literally:
      - It fits the design's own rules.
      - It is true and possible in real life, in the situation it describes.
      - It supports the point it serves.
      A premise must be something the reader can actually do.
      Rationale: later sentences follow the premise's logic. One impossible premise breaks the paragraph.
   4. Trace the earliest verified divergence and its downstream effect.
   5. Source citations alone do not establish fidelity.
4. **Result.** State each finding under Section 3 item 4. Record PASS or FAIL for C4.

### 4.5 C5 Reader check

C5 checks that a reader-facing text reads well. A check that each requirement is implemented does not prove readability.

1. **Applies to.** A reader-facing text Deliverable, before delivery.
2. **Performed by.** A new reader Sub-agent.
3. **Steps.**
   1. Give the reader only the final text and a description of the intended reader.
   2. The reader reads the text as the intended reader.
   3. The reader states each place where it stops, each term that seems to mean two things and each repeated point.
   4. Select the real blockers from these findings.
      Keep the user's decided wording. Return the user's own model or numbers to the Meeting.
   5. Send the author one numbered retry list built from these blockers. Mark the user's own numbers as fixed.
      Each item holds the place and the problem that the reader found. The author decides the change.
      One retry is usually enough.
4. **Result.** Record the reader's findings and the retry list.

### 4.6 C6 Whole-result check

C6 checks the whole result of work made in steps. It finds what step checks miss.

1. **Applies to.** A Deliverable or change that Sub-agents make in several steps.
   Each step makes a different part of the result, such as one Chapter of a Book.
   The rounds and the loops on the same part belong to one step.
   When one loop covers the whole result, its reviewer runs C6 inside that loop.
2. **Performed by.** A reviewer Sub-agent. The Parent judges its findings under Section 2 item 5.
3. **Steps.**
   1. Run the checks for each step after that step.
   2. After the last step, run one final check over the whole result, such as the whole diff.
   3. Find copies that return in a later step and rules that are split again.
   4. Find text that describes removed parts.
4. **Result.** State each finding under Section 3 item 4. Record PASS or FAIL for C6.

## 5. Operating Guides

1. A Document Operating Guide owns its document's Purpose, Names, Metadata, Sections, Formatting and Local QA criteria.
2. Lifecycle actions and cross-resource execution belong in the Plugin Skills.
3. Apply structural refinements prospectively. Preserve historical records and approved formats.
