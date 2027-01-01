# Execution Lifecycle

Return to the [Requirements Overview](README.md).

## 1. Stages and intake

1. **Shared forward flow.** The Execution Parent must use this sequence:

   1. NEW JOB / Information Intake.
   2. Scope Confirmation and Job Record.
   3. Proposal / Execution Plan.
   4. Execution Approval.
   5. Execution, with authoring, review, saving and recording of accepted Deliverables.
   6. Completion, with verification and Job finalization.
   7. Context maintenance, Experience Capture and final communication under [Section 3](#3-completion-and-communication).

   Each step preserves its assigned owner and approval boundaries.
   A Meeting Agent uses the Sub-agent mechanisms of [Section 4](#4-execution-parent-and-sub-agents) in a Meeting Job.
   [Meeting Lifecycle Section 6](03-meeting-lifecycle.md#6-meeting-job) holds the Meeting Job.

2. **Two approvals.** Obtain explicit confirmation of the selected Job Scope. Obtain separate PROCEED EXECUTION approval for the latest saved Execution Plan.

   Scope confirmation permits the following without another approval:

   - Record establishment.
   - Applicable Context maintenance.
   - Experience search.
   - Proposal preparation.

3. **Intake identity and sources.** Resolve identity during Initialization.
   An active Job is a Job whose Job Record does not yet hold its Completion time. A Job whose Job Record holds its Completion time is closed.
   At NEW JOB, use this start order:

   1. Find the latest page of 03 Job Records and its active state with storage operation 6.
   2. Read the inbox under [Records, Messaging and Experiences Section 2.6](05-records-messaging-and-experiences.md#2-messaging).
   3. Review Future Topics.
   4. Establish the Scope.

   Before interpreting a candidate's substantive Scope, read:

   - Relevant Identity Context.
   - Relevant Knowledge Bases, on demand under [Foundation Section 4.10](01-foundation.md#4-scoped-knowledge-base).
   - Work Requests.
   - The candidate's authoritative Closed Minutes.

4. **Previous checkpoint.** Consult the immediately preceding Job's last processed request or source checkpoint for the same exact Identity.
   Use the Jobs Chapter of the Identity's index when locating that record. Compare identifiers only within the same sequence. Preserve valid pending or excluded work.

5. **Future Execution work.** Automatically retain every valid Work Request not wholly incorporated into a confirmed Job.
   Keep pending work in the Execution Identity's Future Topics Chapter.
   Preserve each originating Identity and relevant source relationship.
   Remove unincorporated work only through explicit user direction.

6. **Pending entry content.** Each entry must contain:

   - Its Work Request Ref and From values.
   - A specific Agent-authored Description.
   - Exact sources.
   - Relevant prerequisites.

   Derive the Description from the request and its Minutes. Keep it sufficient for continuation without duplicating the Minutes.

7. **Dependencies.** Verify dependencies against:

   - Completion Notices for the correct predecessor Agent or Job.
   - Requirements.
   - Sources.

   Classify each dependency using one of these states:

   - Completed.
   - Pending.
   - Unverified.

   Present unmet or unverified dependencies before Scope selection. The user may authorize earlier progress within actual technical and authority limits. Preserve the dependency's true state.

8. **Consolidated Job.** A Job may contain multiple confirmed Scopes from different originating Work Requests and Identities.
   Consolidate selected eligible Work Requests into the confirmed Job.
   The Job may contain multiple Deliverables.

   Reconcile:

   - Dependencies.
   - Overlap.
   - Supersession.
   - Conflict.

   Each Scope retains its originating Closed Minutes, source material and dependencies.
   Every Deliverable must retain its originating Identity, Work Request and source references.
   Present eligible Scope and useful combinations for the user's selection.
   Assign substantive execution under [Section 4](#4-execution-parent-and-sub-agents).

9. **Scope transition.** At Scope confirmation, confirm each Deliverable's storage place under [Environments and Acceptance Section 2.7](07-environments-and-acceptance.md#2-hybrid-local-working-and-deliverable-storage).
   After Scope confirmation, establish and verify the Working Document. The Working Document is a new page of 03 Job Records, opened with storage operation 7.
   Name the page under the page name pattern in [Foundation Section 2.4](01-foundation.md#2-governance-resources-and-dependencies). Remove only incorporated portions from the retained future work after successful establishment. Retain partial and unselected remainders.

10. **Working Document.** Use “Working Document” as an environment-neutral term. Its physical form may differ by execution environment. A Job may use a fresh Conversation Context while preserving the durable Execution Identity Context.
    Apply the authoritative result-return requirements in [Environments and Acceptance Section 1](07-environments-and-acceptance.md#1-environments-result-return-and-governed-changes).

## 2. Proposal and execution

1. **Proposal preparation.** Prepare one comprehensive Execution Plan for the entire Job:

   1. Read current target resources.
   2. Analyze every included Scope and its dependencies.
   3. Prepare the complete Execution Plan.
   4. Save the Plan.
   5. Present the saved Plan for approval.

   Every included Scope must be adequately planned before Job-level approval.
   The responsible author determines substantive organization and permitted implementation methods.
   Apply the Parent and Sub-agent responsibilities in [Section 4](#4-execution-parent-and-sub-agents).

2. **Plan content.** For each confirmed Scope, the saved Plan must identify:

   - Affected files or resources.
   - Planned impacts and their reasons.
   - Expected Deliverables and Outcomes.
   - Each Deliverable's storage place.
   - Dependencies.
   - Sub-agent assignments and number.
   - Model choice.
   - User Review value.
   - The direction of each text Deliverable.
   - PROFIT + A definitions.
   - QA criteria.
   - Completion conditions.

   The direction comes from the Deliverable Guideline.
   When the Guideline holds none, the Execution Agent proposes it from the Guideline's content and the Closed Minutes.
   It shows the direction to the user with the item. PROCEED EXECUTION then agrees it with the Plan.
   [Section 5.9](#5-job-record) brings this direction to a Meeting.

   Include ordered execution steps covering the entire Job.
   [Sub-agents Section 4.12](guidelines/sub-agents.md#4-loops) sets how the work on a Deliverable is divided into steps.
   Preserve the authorship boundary in [Section 4.3](#4-execution-parent-and-sub-agents).

   Present the Plan in the Conversation, item by item.
   State how many items the Job Scope holds.
   Each item shows at least six elements.
   They are the Deliverable, its storage location, the final outcome, the sources, the model and User Review.
   Other elements may be added. None of the six may be omitted.

   The Execution Agent proposes each item's User Review value from past Jobs. User Review belongs to the item, not to the whole Job.
   The final outcome states in a few sentences the most important thing this round must show.
   A first draft states the idea of the whole document.
   A later draft states what must improve or appear, based on the feedback.

   The Execution Agent decides how to group items.
   This is the expected content, not a fixed template.

3. **Plan approval.** PROCEED EXECUTION approves the complete current saved Execution Plan once for the entire Job.
   Before approval, the user may adjust each item's sources, final outcome, storage location, model and User Review value.
   The user never approves part of a Job.
   Ordinary refinements may remain within approved requirements.
   Material Scope changes require a new Scope decision.
   Material changes to approved implementation require renewed Plan approval.

4. **Execution.** Check the approved Plan and required current resources. Perform only authorized work.

   Preserve:

   - Unrelated content.
   - Applicable Governance.
   - Child responsibility boundaries.

5. **Results.** Preserve the following in the Job Record:

   - Actual changes.
   - Outcomes.
   - Deliverable types.
   - Authoritative locations.
   - Necessary evidence.

   Mandatory persistence checkpoints follow [Section 5.7](#5-job-record).

6. **Deliverable recording.** Record each Deliverable in the Job Record as soon as it is accepted and saved.
   Include its exact location, source and originating Identity.
   Result return and verified Locators follow [Environments and Acceptance Section 1.4](07-environments-and-acceptance.md#1-environments-result-return-and-governed-changes).
   The originating Meeting Agent registers the Deliverable under [Foundation Section 5.4](01-foundation.md#5-identity-folder-index-and-inbox).

7. **Decision gaps.** A missing substantive decision must return to the Meeting process. Suspend the affected action until authoritative Closed Minutes resolve it. Preserve completed in-scope work. Deliverable organization and permitted implementation methods remain execution judgments.

8. **Deliverable Guideline.** Execution must read the Deliverable Guideline named in the Handoff.
   Supply it to each Sub-agent with the other required sources.
   Review each candidate against it under [Foundation Section 4.12](01-foundation.md#4-scoped-knowledge-base).

9. **Execution user review.** An item with User Review No is complete when its candidate is accepted and saved.
   An item with User Review Yes goes to Execution user review after acceptance. It is complete when the user says that it is OK.
   During Execution user review, [Sub-agents Section 4.10](guidelines/sub-agents.md#4-loops) sets what follows each remark of the user.
   It states who makes the change and which review or loop runs.

   Changes start from the Decisions in the Closed Minutes. An earlier decision is a Decision in the Closed Minutes, a Knowledge Base or the Deliverable Guideline.
   The user may decide a change that differs from an earlier decision.

   A round is one user instruction and the resulting change.
   Each round is an edit record in the Job Record. An edit record holds the item, the time, the User's words and the change.
   When the change differs from an earlier decision, it also gets an entry under [Section 5.9](#5-job-record).

   After the user's OK, no further C1 Writing checking runs unless the user asks.
   An edit record holds the change and is not a Learning Candidate. The point that the user raises is a Learning Candidate under Section 2.10.
   Rationale: a change can suit one Deliverable only. The user decides in a Meeting whether it replaces the earlier decision.

10. **Learning Candidates.** Record each user correction or stated success as a Learning Candidate in the Job Record when it happens.
    Learning Candidates follow [Records, Messaging and Experiences Sections 3.6 and 3.7](05-records-messaging-and-experiences.md#3-experience-learning).
    What the user says is wrong or feels wrong about a result also goes to each later challenger under [Sub-agents Section 4.5](guidelines/sub-agents.md#4-loops).

## 3. Completion and communication

1. **Completion sequence.** Complete these actions in order:

   1. For a Deliverable made in several steps, run C6 under [Quality Section 1.9](06-quality.md#1-quality-checks) after the last step, before C2.
      Run C2 Save check under [Quality Section 1.5](06-quality.md#1-quality-checks) on each saved Deliverable. Verify their Job Record entries.
   2. Verify that every item is complete. Verify the complete final Job Record.
      Review the whole Job for entries that [Section 5.9](#5-job-record) still lacks.
   3. Finalize the Job Record with the Completion Report, QA evidence and the actual Completion time. Close the record with storage operation 8.
   4. Add one Jobs row to the index under [Foundation Section 5.3](01-foundation.md#5-identity-folder-index-and-inbox). Verify the row.
      Indexing follows [Environments and Acceptance Section 2.8](07-environments-and-acceptance.md#2-hybrid-local-working-and-deliverable-storage).
   5. Perform full-lifecycle Experience Capture under [Records, Messaging and Experiences Section 3](05-records-messaging-and-experiences.md#3-experience-learning).
      It writes only into the Agent's own Identity Context, in step 6.
      When a lesson that the Agent concluded helps every Identity, the Agent also writes it complete into Chapter 4 of the Job Record.
      It states which problem it met and what it learned from it.
   6. Update Identity Context in one step under [Foundation Section 3.14](01-foundation.md#3-identity-context).
   7. Clean the Job's working folder under [Environments and Acceptance Section 2.16](07-environments-and-acceptance.md#2-hybrid-local-working-and-deliverable-storage).
   8. Send relevant Completion Notices last as inbox rows.

   After the Completion time, the Job Record stays open for new entries at the end of its Chapter 4.
   Everything done for the Job is recorded there when it happens, each entry with its time.
   Examples are each round of a loop, each check result, the outcome of steps 4 to 8 and work after the Completion Notices.
   Rationale: later work on the Job needs a record, as in the Meeting Record after a Meeting closes.
   The Section under [Section 5.9](#5-job-record) also takes new entries then.

   Apply System Rules to actual persistence and indexing.

2. **Proof of Job.** A completed Working Document must preserve:

   - Approved Scope.
   - The source chain.
   - The Plan.
   - Approvals.
   - Actual changes.
   - Evidence.
   - Completion results.

   Where required, preserve actual times for:

   - Approval.
   - Execution.
   - Completion.

   What the record holds when it closes under Section 3.1 step 3 is the concise Proof of Job. It stays unchanged.

3. **Distinct outcomes.** Work across multiple Scopes or originating Identities must preserve each Deliverable's actual outcome and verification status.

4. **Completion authority.** Each executing Agent must perform its own internal QA under [Quality Section 1](06-quality.md#1-quality-checks). This QA covers C1 Writing checking and C2 Save check. Self-verification does not replace an independent QA Workflow under [Quality Section 2.1](06-quality.md#2-independent-qa-workflow). Delegated execution also requires the Parent's independent acceptance under [Section 4](#4-execution-parent-and-sub-agents).

5. **After-Job recipients.** After verified formal Job closure, send a relevant Completion Notice to each originating Identity.
   Determine notices through each Deliverable's original Scope and Identity.
   Review every incorporated Work Request and its authoritative sources.
   Notify other directly related registered Identities when their current Responsibilities intersect the completed outcome.

   Each Completion Notice links the Job Record.
   When the Section "Decision Changes" has entries on work of the recipient, the notice asks the recipient to handle this Section.
   The notice to one originating Meeting Agent also asks it to handle these points, and points to each one:

   - An entry that concerns every Identity.
   - A lesson under Section 3.1 step 5.

   A Job that was open during the Plugin update may have no such Section.
   The notice then asks the recipient to take the user's changes from the edit records and the Learning Candidates.

   The notice repeats no entry and no lesson. One added after the notice needs a new notice.
   The Meeting Agent handles them under [System, Identity and Entry Section 2.20](02-system-identity-and-entry.md#2-agent-responsibilities-stage-words-and-workflows).

   Resolve exact Identities and relevance.
   Avoid unrelated or duplicate notices.
   Inbox use follows [Records, Messaging and Experiences Section 2](05-records-messaging-and-experiences.md#2-messaging).

## 4. Execution Parent and Sub-agents

The [Sub-agents](guidelines/sub-agents.md) module governs every Sub-agent of the Execution Lifecycle.
It covers context size, models, the loops, who edits a draft and the loop maximum.
It also covers the Feed of each round, what the record holds of each Sub-agent and the instruction detail.

1. **Substantive authorship.** When genuine Sub-agents are available, assign each Deliverable to a distinct genuine Sub-agent.
   Check actual creation and supervision capabilities.
   When the environment cannot create genuine Sub-agents:

   1. The Execution Parent authors the Deliverable.
   2. It performs a separate complete review pass.
   3. It labels the work as not delegated in the Job Record.

   Report actual capability limits accurately.
   A simulated Child must never be represented as genuine delegation.

2. **Parent control.** The Parent coordinates:

   - Job Scope.
   - Impact assessment.
   - The Execution List.
   - The managerial Proposal.

   It owns:

   - Approval gates.
   - Actual source collection.
   - Delegation.
   - Job supervision.

   Its final control responsibilities are:

   - Independent review.
   - Feedback.
   - Formal acceptance.
   - Final save/publication authorization.
   - Job closure.

   The Parent exclusively owns and writes the append-oriented Job Record.
   Sub-agents return candidates and evidence without modifying that Record.

3. **Execution List.** The Parent's Execution List identifies expected impact. Identify applicable targets from:

   - Files.
   - Documents.
   - Folders.

   It must not prescribe the Child's internal:

   - Chapters.
   - Sections.
   - Content plan.
   - Deliverable structure.

   An expressly prescribed structure in authoritative Minutes remains binding.

4. **Sources and authorship.** The Parent supplies complete applicable:

   - Scoped subject knowledge.
   - Instruction-bearing Closed Minutes.
   - Constraints.
   - Supporting sources.

   The approved Plan holds the direction of each text under Section 2.2.
   Each Sub-agent of a loop receives the direction under [Sub-agents Section 6.6](guidelines/sub-agents.md#6-feed-and-record).

   The Child independently determines:

   - Substantive revisions.
   - Wording.
   - Organization.
   - Permitted implementation methods.

5. **Child submission.** The Child must:

   1. Author the substantive Deliverable.
   2. Perform its own QA. This covers C4 under [Quality Section 1.7](06-quality.md#1-quality-checks).
      For a text Deliverable, it also covers C1 Writing checking under [Quality Section 1.4](06-quality.md#1-quality-checks).
   3. Return the complete candidate.

   Each Sub-agent Prompt uses [PROFIT + A](workflows/profit-a.md). The A is optional.
   The Parent gives each writing or reviewing Sub-agent the Global Writing Rules under PROFIT + A.

6. **Independent review.** The Child is the worker of each loop.
   Each Deliverable has a reviewer loop under [Sub-agents Section 4.3](guidelines/sub-agents.md#4-loops).
   The Parent chooses a challenger loop and the order under Sections 4.4 and 4.9 of that module.
   It monitors the reviewer and the challenger under Section 4.2 of that module.
   It records each round under [Sub-agents Sections 6.7 and 6.8](guidelines/sub-agents.md#6-feed-and-record).

   In each round of a challenger loop, a challenger Sub-agent challenges the entire candidate.
   Its basis follows [Sub-agents Section 4.5](guidelines/sub-agents.md#4-loops).

   In each round of a reviewer loop, a reviewer Sub-agent checks the entire candidate.
   It runs the checks that [Quality Section 1.3](06-quality.md#1-quality-checks) item 9 names.

   The reviewer compares the candidate with:

   - Complete sources.
   - Requirements.
   - [Global Writing Rules](global-writing-rules.md).
   - Applicable artifact quality rules.

7. **Feedback and retries.** A FAIL requires specific feedback: each problem under [Sub-agents Section 7.2](guidelines/sub-agents.md#7-instruction-detail).
   Under [Sub-agents Section 4.7](guidelines/sub-agents.md#4-loops), the Child answers each point that it receives.
   The loop maximum and the end of the loop follow [Sub-agents Section 5](guidelines/sub-agents.md#5-loop-maximum).
   The Parent must not assume the Child's substantive authorship.

8. **Acceptance gate.** Only a fully accepted candidate may proceed to:

   - Authoritative saving.
   - Publication.
   - Recording in the Job Record.
   - Completed Job status.

   The Parent accepts a candidate at one of these points:

   - **Work of a Sub-agent.** Each loop and each review round that it needs has ended under Sections 4 and 5 of the [Sub-agents](guidelines/sub-agents.md) module.
   - **Work of the Parent without genuine Sub-agents.** The separate complete review pass has ended.
   - **Small change.** The Parent has made the change exactly as the user stated it.

   Temporary review copies are not accepted Deliverables.

9. **Delegation arrangement.** Follow model decisions from authoritative Minutes where specified.
   Otherwise the Execution Agent chooses each model under [Sub-agents Section 3.2](guidelines/sub-agents.md#3-work-and-models).
   The user may adjust it in the Plan under Section 2.3.
   Past model choices and delivery methods may inform nonbinding advisory Proposals.
   Reasoning level and technical arrangements follow applicable user decisions and available capabilities.

   The loop maximum applies to genuine delegated execution.

## 5. Job Record

1. **Required Chapters.** The append-oriented Job Record must have five Chapters:

   1. Job Information.
   2. Confirmed Scope & Sources.
   3. Execution Plan & Approval.
   4. Execution & QA Log.
   5. Completion & Handoff.

   Parent writing authority follows [Section 4.2](#4-execution-parent-and-sub-agents).

2. **Job Information.** Chapter 1 must centralize essential Job Metadata and actual times for:

   - Scope Confirmation.
   - Plan Approval.
   - Execution Start.
   - Completion.

   This Chapter must not repeat Responsibility or the Record's own Locator.

3. **Confirmed Scope & Sources.** Chapter 2 must record each confirmed Scope and its exact:

   - Work Requests.
   - Closed Minutes.
   - Sources.
   - Dependencies.

4. **Execution Plan & Approval.** Chapter 3 must preserve the comprehensive Plan and its approval.
   Per-Scope Plan content follows [Section 2.2](#2-proposal-and-execution).

5. **Execution & QA Log.** Chapter 4 must contain the chronological execution and QA account in one Chapter.
   The Parent determines when to append interim:

   - Observations.
   - Submissions.
   - Reviews.
   - Retries.
   - Progress.

   Each accepted Deliverable must retain relevant execution and QA evidence.
   Reports and other valuable content follow [Section 5.8](#5-job-record).
   Full review and retry requirements follow [Section 4](#4-execution-parent-and-sub-agents).

6. **Completion & Handoff.** Chapter 5 must report completed work through each Deliverable, its corresponding Scope and actual Activity.
   The Parent determines remaining evidence, detail and organization.
   The account must remain accurate, complete and verifiable without a rigid field-by-field template.

7. **Mandatory persistence.** Save and verify these checkpoints:

   1. Scope confirmation.
   2. The complete Execution Plan.
   3. Plan approval.
   4. Accepted Deliverable results and relevant evidence.
   5. Final Job Completion.

8. **Job Record content.** The Job Record must carry all content of lasting value. It sets no limit on the kind of content.
   The Parent records this content:

   - Every report that a Sub-agent returns and what the Parent decided from it, under [Sub-agents Sections 6.7 and 6.8](guidelines/sub-agents.md#6-feed-and-record).
   - The Parent's own research and reports that later work can use.
   - Valuable information from discussion with the user.

   The Parent judges which of its own research and which discussion has lasting value.
   The Job Record holds this content itself. A local path alone does not preserve it.

   The Parent records each report when it arrives. It records discussion with the user as it happens, as far as practical.
   Rationale: a working folder can sit on another machine or in a closed container. Every Agent can read System storage.
   The Meeting Agent learns from the Job Record what the Job did and what happened.

9. **Decision Changes.** An Execution Agent writes nothing into a Knowledge Base or a Deliverable Guideline.
   This holds also when the user agrees in the Job. [Foundation Section 4.7](01-foundation.md#4-scoped-knowledge-base) requires a Meeting for it.
   The Section "Decision Changes" in Chapter 5 of the Job Record brings what the user said in the Job to that Meeting.

   The Agent adds an entry when the user asks for something that differs from an earlier decision. It holds:

   - The earlier decision and where it stands, such as a point in the Closed Minutes, a Knowledge Base or the Guideline.
   - What the user asked to change it from and to.
   - The parts of the Deliverable that this impacted.

   The Agent also adds an entry when the user said or agreed to something new that later work should rest on.
   Examples are a fact, a judgment on a result and a direction that the Plan agreed.
   The entry states that no earlier decision covers it, what the user said and the impacted parts. When the Agent is unsure, it adds the entry.

   One entry covers one point, with every edit record and Learning Candidate about it.
   An entry says nothing on how to handle it, and the Agent does not ask the user about it.
   The Meeting Agent investigates it and settles it with the user.
   What an Agent found or concluded alone is no entry. It stays in the record as the Agent's own.
   Section 3.1 step 5 brings one kind of it to a Meeting: a lesson that helps every Identity.
