# Records, Messaging and Experiences

Return to the [Requirements Overview](README.md).

## 1. Records and indexes

1. **Durable records.** Agents should preserve appropriate durable evidence for:

   - Substantive Meetings.
   - Scope establishment.
   - Agent assignments.
   - Identity changes.

   This does not require a separate document for every small action.

2. **Index meaning.** Index rows must reference authoritative content rather than duplicate document bodies.

   Index Chapters and ownership follow [Foundation Section 5.2](01-foundation.md#5-identity-folder-index-and-inbox).

3. **Index verification.** Index rows must use exact authoritative locators and verified keys.
   Previous Job lookup uses the Jobs Chapter of the exact Identity's index.
   Preserve historical sources and unresolved Identity uncertainty.

## 2. Messaging

1. **Identity and routing.** Inbox messages must use exact registered sender and recipient Identities.

   Resolve recipients from the central System Context registry using:

   - Registered Identity.
   - Responsibility.
   - Work type.
   - Scope reference.
   - Relevance.

   Hold ambiguous recipients pending.
   A Service Agent Identity has no inbox under [Service Lifecycle Section 1.1](08-service-lifecycle.md#1-role-and-setup). No Identity sends a message to it.
   The Managing Agent has no inbox either. It instructs sessions directly under [Managing Lifecycle Section 2](10-managing-lifecycle.md#2-sessions-and-authority).

2. **Work Requests.** A Work Request must identify:

   - Its authorized origin.
   - Bounded Scope.
   - The exact recipient.
   - Authoritative sources.

   When the user names a version, the sender keeps the user's exact reference.
   The sender resolves it against the current version series.
   The Handoff gives the exact source locator of that version.

   The recipient must apply its own Scope selection and execution approvals.

3. **Completion Notices.** A Completion Notice must report:

   - Verified completed work.
   - The outcome.
   - The authoritative record.
   - Deliverable references.
   - Recipient relevance.

   Send it only after the full assigned Protocol completes. It must not instruct the recipient or create new execution authority.
   Deliverable work in a Meeting sends no Completion Notice under [Meeting Lifecycle Section 3.7](03-meeting-lifecycle.md#3-closing-and-handoff).

4. **Inbox reading.** Inbox reading follows the start order in [Meeting Lifecycle Section 1.1](03-meeting-lifecycle.md#1-initialization-and-preparation) and [Execution Lifecycle Section 1.3](04-execution-lifecycle.md#1-stages-and-intake).

5. **Sending.** The sender adds one row to the recipient's inbox under [Foundation Section 5.5](01-foundation.md#5-identity-folder-index-and-inbox).
   Ref follows [Foundation Section 5.5](01-foundation.md#5-identity-folder-index-and-inbox) and names a closed record. An Information row may leave Ref empty.
   Announcement follows [Environments and Acceptance Section 2.8](07-environments-and-acceptance.md#2-hybrid-local-working-and-deliverable-storage).

   Verify the saved row.
   A saved row does not prove recipient reading.
   Exact routing Identities do not authenticate individual Agents.

6. **Processing.** The receiver opens the referenced record.
   A Meeting Agent processes every Type in one way under [Meeting Lifecycle Section 1.4](03-meeting-lifecycle.md#1-initialization-and-preparation):

   1. The row's matter gets its place: the Agenda, Future Topics, or no place.
      No place applies when the user says the matter is not needed.
   2. The row is deleted only after its matter has that place.
   3. The matter's work runs inside its Agenda item.
      From a Completion Notice, only the originating Meeting Agent registers Deliverables under [Foundation Section 5.4](01-foundation.md#5-identity-folder-index-and-inbox).

   An Execution Agent routes pending Work Requests to Future Topics under [Execution Lifecycle Section 1.5](04-execution-lifecycle.md#1-stages-and-intake).
   It then deletes the processed row.
   Preserve sources and essential meaning. Present suggested follow-up as a proposal.
   Preserve normal responsibility, Scope and approval boundaries.

7. **Information.** Information is a light message that only informs the recipient.
   Use it for any matter the recipient should know, for example:

   - The sender used the recipient's work or resources.
   - Something the recipient owns may need a change.
   - A Knowledge Base change or a broken link affects the recipient.

   Information does not request work or report a completed Job.
   When a related record exists, Ref names it. Otherwise the Message gives the source link.

   The recipient reads it and updates its own context when relevant. It then deletes the row under [Section 2.6](#2-messaging).
   Information creates no execution authority. Any resulting work follows the recipient's own Lifecycle.

## 3. Experience learning

1. **Advisory status.** Experiences must remain advisory.

   Assess the following against current authoritative requirements:

   - Evidence.
   - Applicability.
   - Freshness.
   - Scope.
   - Limitations.

   They cannot override:

   - Governing decisions.
   - Instructions.
   - Approvals.
   - Assigned Scope.

2. **Execution checkpoints.** After confirmed Job Scope and successful record establishment, search Experiences once before Proposal preparation.
   Search uses the Knowledge Base discovery levels in [Foundation Section 4.10](01-foundation.md#4-scoped-knowledge-base). After verified Job finalization, capture Experience once for the entire Job before After-Job communication.

   Search during work only for one or more of:

   - Genuine difficulties.
   - Corrections.
   - Relevant quality problems.

3. **Meeting checkpoints.** A Meeting searches Experiences at two points:

   1. Step 4 of NEW MEETING, before the Agenda, under [Meeting Lifecycle Section 1.1](03-meeting-lifecycle.md#1-initialization-and-preparation).
   2. Step 3 of CLOSE MEETING under [Meeting Lifecycle Section 3.3](03-meeting-lifecycle.md#3-closing-and-handoff).

   **For a challenger.** This search applies in a Meeting and in a Job.
   Before the challenger loop on a Deliverable starts, find the user's judgments on it and on similar Deliverables.
   This search is separate from the checkpoints above and in Section 3.2. Look in these places:

   - The Learning Candidates of the current Meeting or Job.
   - The Deliverable Guideline of this Deliverable.
   - The Guidelines of similar Deliverables. The Deliverables Chapter of a Meeting Agent's index lists each Deliverable with its Location.
   - The Learning Candidates in the closed Job Records about this Deliverable and similar ones.
     The Jobs Chapter of an Execution Agent's index lists each Job with its Scope and its Job Record.
   - The Important Learning Chapter in the Agent's own Identity Context.
     Read it also in the Identity Context of each Identity that governs or makes this Deliverable or a similar one.
     System Context gives the Location of each identity folder.
   - The general Knowledge Base.

   Rationale: a judgment under Section 3.8 item 1 stays in the Job Record until a later Meeting brings it to the Guideline.

   Each relevant judgment goes to the challenger under [Sub-agents Section 4.5](guidelines/sub-agents.md#4-loops).

   Perform one full-lifecycle Capture after post-closure Knowledge Base consolidation and before the Identity Context update.
   The closing sequence follows [Meeting Lifecycle Section 3.7](03-meeting-lifecycle.md#3-closing-and-handoff).

4. **Capture outcomes.** Compare actual reusable learning with governing sources and existing Knowledge Base content.

   Verify:

   - Evidence.
   - Novelty.
   - Limitations.

   Review every Learning Candidate and the whole Meeting or Job.
   Route each Experience under [Section 3.8](#3-experience-learning).
   Apply each Experience directly to its target. No record stores the routing.
   Consolidate every contribution to the general Knowledge Base or to a Deliverable Guideline under [Foundation Section 4.5](01-foundation.md#4-scoped-knowledge-base).
   No Experience entry is required in closed Job Records or Minutes.

5. **Experience quality.** Experience contributions follow Knowledge Base writing rules under [Foundation Section 4.5](01-foundation.md#4-scoped-knowledge-base).

   Preserve:

   - Circumstances.
   - User intent.
   - The actual result.
   - Evidence.
   - Limitations.
   - Future applicability.

6. **Learning Candidates.** Record each failure or success as a Learning Candidate when it happens.
   A Meeting records it in the Meeting Record. A Job records it in the Job Record.
   The Managing Agent records it in the Daily Record.

   Each Learning Candidate states what happened, the User's words and the lesson or pattern.
   User's words follow [Global Communication Rules Section 2.8](global-communication-rules.md#2-language).
   A Learning Candidate is a working note. It is routed only at capture.

7. **Kinds of Experience.** An Experience concerns the user or a Deliverable.
   A tool error is normal, and the Agent solves it itself. It is neither an Experience nor a Learning Candidate.
   An Experience is one of two kinds:

   1. A failure Experience arises when the user asks for a change or correction, or states that something is wrong or feels wrong.
      When a result has passed a challenger and the user raises a new point, that point is always an Experience.
      Its lesson states where the two judgments differ under [Sub-agents Section 4.14](guidelines/sub-agents.md#4-loops).
      Rationale: the challenger did not find the point. The next challenger must learn it.
   2. A success Experience arises when the user states that something was good.
      Identify the pattern behind the success, such as the planning, the thinking or the method.
      State the pattern so it can apply widely.

8. **Routing test.** Route each Experience by whom it helps:

   1. Experience that helps one kind of Deliverable only goes to its Deliverable Guideline.
      The Meeting Agent that governs the Deliverable writes it there.
      An Execution Agent leaves it as a Learning Candidate in its Job Record. The governing Meeting Agent reads it there under [Execution Lifecycle Section 3.5](04-execution-lifecycle.md#3-completion-and-communication).
   2. Experience that helps this Identity across its Deliverables goes to the Important Learning Chapter of its Identity Context.
   3. Experience that helps every Identity goes to the general Knowledge Base.
   4. External subject knowledge found during the work goes to a scoped Knowledge Base under [Foundation Section 4.4](01-foundation.md#4-scoped-knowledge-base).

   One Experience goes to one target: the widest one that it helps.

9. **Capture timing.** A Meeting captures once after scoped Knowledge Base and Deliverable Guideline consolidation.
   A Job captures once after verified Job finalization.
   In both, capture runs before the Identity Context update.
