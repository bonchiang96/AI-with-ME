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
   | C1 | Writing checking | A new reviewer Sub-agent. Without a Sub-agent, the author. |
   | C2 | Save check | The Agent that saves the artifact. |
   | C3 | Formatting check | The Agent that saves the artifact. |
   | C4 | Content and fidelity check | A reviewer Sub-agent. |
   | C5 | Reader check | A new reader Sub-agent. |
   | C6 | Whole-result check | A reviewer Sub-agent. |

   A reviewer Sub-agent is a Sub-agent that did not write the item.
   When a reviewer Sub-agent runs a check, the Parent does not redo that review.
   The Parent does not read the delivered work itself. It judges the work through the reports under [Sub-agents Section 4](guidelines/sub-agents.md#4-loops).
   The Parent checks that the reason behind each item in the report is correct, including the items the reviewer passed.
   The Parent judges whether each problem that the reviewer found is reasonable.
   The writer must fix each reasonable problem. The check then runs again under Section 1.3 item 6.
   Reviewer and reader Sub-agents run under the [Sub-agents](guidelines/sub-agents.md) module. When a check runs a reviewer loop, the loop follows that module.
   Each check states what it checks, what it applies to, who performs it, its steps and how its result is recorded.

3. **Common rules.** These rules apply to every check:

   1. Information the user provides is certified by the user under [Requirements Overview Section 1.4](README.md#1-framework-definition).
      A check must not mark it FAIL, unverified or Unable to Verify for lack of third-party sources.
   2. A check records PASS only for a check actually performed. An earlier run, source, draft or pre-translation version is not evidence.
   3. A length figure is a reference only, never a target or a minimum. Reviewers check whether the content is complete and clear. Never check a Deliverable's word count against a length figure.
   4. Each checked item in a report has exact source and target references, criteria, evidence, findings and a result: PASS, FAIL or Unable to Verify.
   5. A report states inadequate evidence without presuming compliance. A fidelity finding identifies a useful correction starting point and final impact.
   6. Correct every FAIL of a check you run yourself. For a reviewer Sub-agent's findings, the Parent judges each one under Section 1.2.
      Run the check again on each corrected item. A review-only QA Job reports each FAIL and does not correct it.
   7. The Parent records the result of every check in the record of the work. Final Minutes also record theirs in Chapter 5.
      A Meeting: the Meeting Record, inside its Agenda item or its Post-Meeting Action Log. A Job: the Job Record.
      The record names who performed each check: the Agent itself or the Sub-agent by its role.
      Without a genuine Sub-agent, the author runs a separate complete pass of the check, and the record states that.
   8. A Sub-agent report is part of the Meeting Record or the Job Record as evidence.
      The Parent pastes the full report or records the parts it chooses, such as a table of the reviewed items.
      The report reaches the record when it arrives, before any cleanup of the working folder.

4. **C1 Writing checking.** C1 checks and enhances text against the Global Writing Rules, its Writing Mode and the language rules.

   1. It applies to Final Minutes, Knowledge Bases and text Deliverables.
      Other outputs follow the Global Writing Rules without separate checking. Examples are Meeting Records, Job Records, Deliverable Guidelines, Identity Context and inbox messages.
      Non-text Deliverables, such as a website, are outside C1.
   2. It runs on the complete final version in its final language. Each storage module states which saved version C1 runs on.
      Google Drive storage follows [System Storage Section 3.6](09-system-storage.md#3-google-drive-storage).
   3. A new reviewer Sub-agent receives only the final version, its Writing Mode and the Global Writing Rules.
      It checks and enhances the text and replies with feedback. It never translates the content.
   4. The author applies feedback about the Global Writing Rules. The author ignores feedback that changes the meaning and makes the final judgment.
   5. One reviewer round is enough.
   6. For a text Deliverable, the author also runs C1 in its own QA.
      Text Deliverables also follow the reviewer roles under [Execution Lifecycle Section 4](04-execution-lifecycle.md#4-execution-parent-and-sub-agents) and the review rounds of their Workflow.
      In a Meeting Job, they follow the way of working under [Meeting Lifecycle Section 6.1](03-meeting-lifecycle.md#6-meeting-job).
   7. When the Agent can run a script, C1 includes a mechanical scan.
      Strict Mode: every semicolon and every sentence over its length limit. Standard Mode: every paragraph over six sentences.
   8. It includes a language check under [Global Communication Rules Section 2](global-communication-rules.md#2-language). The content keeps its original language, or the content language that an instruction sets under Section 2.4 of those rules. In Final Minutes, each material Decision keeps its User's words. In Knowledge Bases, User's words stay with the knowledge they explain. User's words stay untranslated. C1 does not check the wording of User's words.
   9. In Final Minutes, C1 confirms that no user example, imagined situation or thinking aloud is recorded as a Decision.
   10. C1 corrects every found item in wording, structure, terminology, ambiguity and sentence construction.
       It also corrects paragraph structure, negative echo, defensive thinking, Strict Mode rules, content language and the placement of User's words.
       Its result is PASS only after every found item is corrected.
   11. Text that changes in user review needs no new C1. It runs again only when the user asks.
       Rationale: the user has read the final version.

   Rationale: an Agent that checks its own writing tends to record PASS without checking. A reviewer who did not write the text reads it as a reader does.

5. **C2 Save check.** C2 applies to Final Minutes and every other Deliverable, after it is saved. The saving Agent performs it:

   1. Read back the complete saved artifact. A draft in the Conversation is not evidence.
   2. Check each Local QA criterion in the artifact's Operating Guide.
   3. For text under C1, confirm that C1 ran and that the saved text matches the checked version. Changes from user review also match.
   4. Run C3 on the saved artifact.
   5. Correct every failure. Read back the saved artifact again.
   6. Record PASS or FAIL for C2 and C3 with the findings.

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

7. **C4 Content and fidelity check.** A reviewer Sub-agent compares a Deliverable or Final Minutes with its Decisions, Deliverable Guideline and sources.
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
   It reports stops, terms that seem to mean two things and repeated points.
   The author fixes real blockers and keeps the user's decided wording. The user's own model or numbers return to the Meeting.
   The author receives one numbered retry list built from the report, with the user's own numbers marked as fixed.

9. **C6 Whole-result check.** For a Deliverable or change that Sub-agents make in several steps, each step has its own checks.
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
