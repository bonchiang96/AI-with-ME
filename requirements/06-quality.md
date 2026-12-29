# Quality

Return to the [Requirements Overview](README.md).

## 1. Quality checks

1. **Actual artifacts.** Every Agent must verify the latest saved version of each Deliverable it creates or modifies.
   Verification of a Working Document does not replace verification of separate Deliverables.

   Final Minutes and other Deliverables require full verification under the checks of this Section.
   Meeting Records require accurate, verified persistence under [Meeting Lifecycle Section 2.4](03-meeting-lifecycle.md#2-discussion-and-outcomes).
   They require neither mandatory [Global Writing Rules](global-writing-rules.md) document QA nor a Quality Checklist.

   The Plugin holds the checks in the quality-check Skill. A change to quality checking changes only this Section and that Skill.

2. **Required and optional checks.** A check that a Lifecycle or Workflow step names is required at that step.
   At every other point, the Agent proposes the checks that fit the Job or the item. A proposed check runs only after the user confirms it.
   An item does not need every check.

   The checks are:

   | Check | Name | Performed by |
   | --- | --- | --- |
   | C1 | Writing checking | A new reviewer Sub-agent. Without a Sub-agent, the author. In a loop, see Section 1.3 item 9. |
   | C2 | Save check | The Agent that saves the artifact. |
   | C3 | Formatting check | The Agent that saves the artifact. |
   | C4 | Content and fidelity check | A reviewer Sub-agent. In a loop, see Section 1.3 item 9. |
   | C5 | Reader check | A new reader Sub-agent. |
   | C6 | Whole-result check | A reviewer Sub-agent. |

   A reviewer Sub-agent is a Sub-agent that did not write the item.
   When a reviewer Sub-agent runs a check, the Parent does not redo that review.
   The Parent does not read the delivered work itself. It judges the work through the reports and the points that they lead to, under [Sub-agents Section 4](guidelines/sub-agents.md#4-loops).

   The Parent checks that the reason behind each item that it reads in the reviewer's findings is correct, including the items the reviewer passed.
   The Parent judges whether each problem that it reads there is reasonable. It removes each problem that is not.
   The worker responds to each other problem under [Sub-agents Section 4.7](guidelines/sub-agents.md#4-loops). The check then runs again under Section 1.3 item 6.

   Reviewer and reader Sub-agents run under the [Sub-agents](guidelines/sub-agents.md) module. When a check runs a reviewer loop, the loop follows that module.
   Each check states what it checks, what it applies to, who performs it, its steps and how its result is recorded.

3. **Common rules.** These rules apply to every check:

   1. Information the user provides is certified by the user under [Requirements Overview Section 1.4](README.md#1-framework-definition).
      A check must not mark it FAIL, unverified or Unable to Verify for lack of third-party sources.
   2. A check records PASS only for a check actually performed. An earlier run, source, draft or pre-translation version is not evidence.
   3. A length figure is a reference only, never a target or a minimum. Reviewers check whether the content is complete and clear. Never check a Deliverable's word count against a length figure.
   4. Each checked item has exact source and target references, criteria, evidence, findings and a result: PASS, FAIL or Unable to Verify.
      A reviewer Sub-agent shows both sides: what the item meets and what it does not meet.
      A reviewer or a reader Sub-agent writes its findings in its Result.
      When the Parent itself needs all of them, the report holds them instead, under [PROFIT + A Section 1.3](workflows/profit-a.md#1-profit--a-framework).
      An example is C1 on text that the Parent wrote.
      A finding of a Sub-agent states the problem, its place and its reason.
      The author decides the change under [Sub-agents Section 7.2](guidelines/sub-agents.md#7-instruction-detail).
   5. A report states inadequate evidence without presuming compliance. A fidelity finding identifies the place where the divergence starts and its final impact.
   6. Correct every FAIL of a check you run yourself.
      For a Sub-agent's draft, [Sub-agents Section 4.8](guidelines/sub-agents.md#4-loops) sets who makes the correction.
      For a reviewer Sub-agent's findings, the Parent judges and removes problems under Section 1.2.

      Outside a loop, run the check again on each corrected item. For C1, Section 1.4 item 5 sets the rounds.
      In a loop, item 9 applies.
      A review-only QA Job reports each FAIL and does not correct it.
   7. The Parent records the result of every check in the record of the work.
      A Meeting: the Meeting Record, inside its Agenda item or its Post-Meeting Action Log. A Job: the Job Record.
      A check that runs after the Meeting closes goes into the Post-Meeting Action Log.
      Final Minutes also record the results of the checks before the close in Chapter 5.
      The record names who performed each check: the Agent itself or the Sub-agent by its role.
      Without a genuine Sub-agent, the author runs a separate complete pass of the check, and the record states that.
   8. A Sub-agent report is part of the Meeting Record or the Job Record as evidence.
      The Parent pastes the full report or records the parts it chooses, such as a table of the reviewed items.
      It records every point of a reviewer or a challenger in full, from its Result or its report.
      In a loop, [Sub-agents Section 6.8](guidelines/sub-agents.md#6-feed-of-each-round) sets what each round records.
      The report reaches the record when it arrives, before any cleanup of the working folder.
   9. **Checks in a loop.** When a Sub-agent makes a draft in a loop, C4 runs inside the loop. For text under C1, C1 also runs there.
      - The worker runs these checks as its own QA on each version it delivers, including its last change at the loop maximum.
      - The reviewer runs these checks on each version it receives.
        [Sub-agents Section 4.3](guidelines/sub-agents.md#4-loops) states where this loop runs.
      - The challenger challenges whether the version is good and suitable.
        The worker's own QA covers the changes it makes in the challenger loop.
      - When the last loop has ended under [Sub-agents Section 5.3](guidelines/sub-agents.md#5-loop-maximum), these checks are complete.
      - After user review, [Sub-agents Section 4.10](guidelines/sub-agents.md#4-loops) sets which review rounds and loops run.
        These checks run in them too.

      Rationale: a check that no further change follows has no effect.

4. **C1 Writing checking.** C1 checks text against the Global Writing Rules, its Writing Mode and the language rules.
   The author then corrects and enhances the text.

   1. It applies to Final Minutes, Knowledge Bases and text Deliverables.
      Other outputs follow the Global Writing Rules without separate checking. Examples are Meeting Records, Job Records, Deliverable Guidelines, Identity Context and inbox messages.
      Non-text Deliverables, such as a website, are outside C1.
   2. It runs on the complete final version in its final language. Each storage module states which saved version C1 runs on.
      Google Drive storage follows [System Storage Section 3.6](09-system-storage.md#3-google-drive-storage).
      In a loop, C1 runs on each version that the worker delivers. Section 1.3 item 9 sets who runs it.
   3. Outside a loop, a new reviewer Sub-agent receives only the final version, its Writing Mode and the Global Writing Rules.
      It states each place that the author can correct or improve.
      Each feedback item states the problem, its place and its reason under Section 1.3 item 4.
      The author writes the new text. C1 never translates the content.
   4. The author first judges each feedback item about the Global Writing Rules against the rule and the text.
      It applies each item that is right. For each other item, it states why.
      The author of a Sub-agent's draft is that Sub-agent, not the Parent.

      Feedback that changes the meaning is left out. For a Sub-agent's draft, the Parent judges this under Section 1.2.
      For other text, the author makes the final judgment.
   5. Outside a loop, one reviewer round is enough. In a loop, [Sub-agents Section 5](guidelines/sub-agents.md#5-loop-maximum) sets the rounds.
   6. For a text Deliverable, the author also runs C1 in its own QA.
      Text Deliverables also follow the reviewer roles under [Execution Lifecycle Section 4](04-execution-lifecycle.md#4-execution-parent-and-sub-agents) and the review rounds of their Workflow.
      In a Meeting Job, they follow the way of working under [Meeting Lifecycle Section 6.1](03-meeting-lifecycle.md#6-meeting-job).
   7. When the Agent can run a script, C1 includes a mechanical scan.
      Strict Mode: every semicolon and every sentence over its length limit. Standard Mode: every paragraph over six sentences.
   8. It includes a language check under [Global Communication Rules Section 2](global-communication-rules.md#2-language). The content keeps its original language, or the content language that an instruction sets under Section 2.4 of those rules. In Final Minutes, each material Decision keeps its User's words. In Knowledge Bases, User's words stay with the knowledge they explain. User's words stay untranslated. C1 does not check the wording of User's words.
   9. In Final Minutes, C1 confirms that no user example, imagined situation or thinking aloud is recorded as a Decision.
   10. The author corrects the text for every feedback item that is right.
       The items cover wording, structure, terminology, ambiguity and sentence construction.
       They also cover paragraph structure, negative echo, defensive thinking, Strict Mode rules, content language and the placement of User's words.
       The result of C1 is PASS only after the text is corrected for every feedback item that is right.
   11. In user review, a change that a Sub-agent makes gets its C1 in its review round or its loop.
       A small change needs no new C1. It runs again only when the user asks.
       Rationale: the user has read the final version.

   Rationale: an Agent that checks its own writing tends to record PASS without checking. A reviewer who did not write the text reads it as a reader does.

5. **C2 Save check.** C2 applies to Final Minutes and every other Deliverable, after it is saved. The saving Agent performs it:

   1. Read back the complete saved artifact. A draft in the Conversation is not evidence.
   2. Check each Local QA criterion in the artifact's Operating Guide.
   3. For text under C1, confirm that C1 ran and that the saved text matches the checked version. Changes from user review also match.
      The worker's last change at the loop maximum also matches. The worker ran C1 on it under Section 1.3 item 9.
      The one or two wrong words that the Parent corrects at the final save under [Sub-agents Section 4.8](guidelines/sub-agents.md#4-loops) also match.
   4. Run C3 on the saved artifact.
   5. Correct every failure under Section 1.3 item 6. Read back the saved artifact again.
   6. Record PASS or FAIL for C2 and C3 with the findings.
      For Final Minutes, record them in the Post-Meeting Action Log of the Meeting Record.

6. **C3 Formatting check.** The saving Agent checks each heading level against the Operating Guide. It checks that the artifact is easy to read.
   C3 runs after creating and saving Job Records and Final Minutes, and again at Protocol completion.
   Routine edits need not each trigger C3.
   Meeting Records follow [Section 1.1](#1-quality-checks).

   Formatting must provide:

   - Readable hierarchy.
   - Natural information flow.
   - Visual balance.
   - Quick navigation.

   It must help intended readers follow, understand and scan the artifact.
   Apply the rules for whichever artifact format applies: Google Docs, Markdown or other formats.

7. **C4 Content and fidelity check.** A reviewer Sub-agent compares the whole Deliverable or the whole Final Minutes with its Decisions, Deliverable Guideline and sources.
   In a loop, Section 1.3 item 9 sets who runs C4.
   Content includes completeness, correctness, approved Scope and source fidelity.

   Compare full substantive meaning, including:

   - Intent.
   - Requirements.
   - Constraints.
   - Qualifications.
   - Approved revisions.

   Identify:

   - Omissions.
   - Weakening.
   - Excessive editing.
   - Unauthorized additions.
   - Changed requirements.

   The reviewer checks every example and every premise literally. Each fits the design, holds in real life and supports its point.
   A premise must be something the reader can actually do.
   Trace the earliest verified divergence and its downstream effect. Source citations alone do not establish fidelity.

8. **C5 Reader check.** Before delivery, a new reader Sub-agent reads only the final text of a reader-facing Deliverable, as the intended reader.
   It states stops, terms that seem to mean two things and repeated points.
   The author fixes real blockers and keeps the user's decided wording. The user's own model or numbers return to the Meeting.

   The author receives one numbered retry list built from the real blockers, with the user's own numbers marked as fixed.
   Each item holds the place and the problem that the reader found. The author decides the change.

9. **C6 Whole-result check.** For a Deliverable or change that Sub-agents make in several steps, each step has its own checks.
   Each step makes a different part of the result, such as one Chapter of a Book.
   The rounds and the loops on the same part belong to one step.
   When one loop covers the whole result, its reviewer runs C6 inside that loop.
   After the last step, a reviewer Sub-agent runs one final check over the whole result, such as the whole diff.
   It looks for copies that return in a later step, rules split again and text that describes removed parts.

10. **Operating Guides.** A Document Operating Guide must own its document's:

    - Purpose.
    - Names.
    - Metadata.
    - Sections.
    - Formatting.
    - Local QA criteria.

    Lifecycle actions and cross-resource execution belong in the Plugin Skills. Apply structural refinements prospectively while preserving historical records and approved formats.
    Placement and standard templates follow [Foundation Section 6](01-foundation.md#6-templates-and-operating-guides).

11. **Writing meaning.** Written outputs must preserve meaning under [Global Writing Rules](global-writing-rules.md).

12. **Writing clarity.** Written outputs must meet the clarity and structure rules in [Global Writing Rules](global-writing-rules.md).

13. **Strict Mode.** Apply Strict Mode to the artifacts that [Global Writing Rules](global-writing-rules.md) assigns to Strict Mode.

14. **Language.** Apply the language rules in [Global Communication Rules](global-communication-rules.md).

Requirements inspection follows [Requirements Overview Section 2.9](README.md#2-binding-non-functional-requirements).

## 2. Independent QA Workflow

1. **Independent QA Workflow.** Independent QA is a normal Workflow.
   The executing Agent runs it as a Job Scope, usually through a Sub-agent.
   [Meeting Lifecycle Section 2.6](03-meeting-lifecycle.md#2-discussion-and-outcomes) decides who executes.
   It may be review-only. It may run periodically.
   The user requests a QA Job through a Meeting or directly.

   Its assessments and reports must be independent, complete and objective.
   It must inspect every approved item at the authorized depth.
   It may inspect other working Scopes only within specifically approved Job Scope.

   Possible dimensions include:

   - Structure.
   - Operating Guide compliance.
   - Requirement fidelity.
   - Decision-to-Deliverable Fidelity.
   - Context authority.

   C1 is compulsory for substantively inspected or authored documents that C1 applies to under [Section 1.4](#1-quality-checks).
   Fidelity inspection follows C4 under [Section 1.7](#1-quality-checks). Reporting follows [Section 1.3](#1-quality-checks).

2. **Independent QA limits.** Complete every approved audit item without cached PASS reuse or automatic skipping. A review-only QA Job does not edit inspected resources. QA reports identify deficiencies but do not authorize correction. A completed audit may contain failed or unverifiable findings.
