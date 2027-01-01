# System, Identity and Entry

Return to the [Requirements Overview](README.md).

## 1. Identity selection and governed setup

1. **System entry.** At every Conversation start, complete these steps in order:

   1. Check the Plugin version without asking the user.
      Read the version in the folder that each Skill reports when it loads, and follow the newest copy.
      Read it again before each later stage, such as Closing.
      Rationale: the host can keep an older and a newer Plugin folder side by side and can re-sync during a Conversation.
   2. Find the System storage through the fast entry under [Section 1.18](#1-identity-selection-and-governed-setup).
   3. Read the System Rules Doc in the Google Drive root folder under [System Storage Section 1](09-system-storage.md#1-storage-choice-and-discovery).
   4. Load the storage module that its Storage Rules name.
   5. Run the access check of that module.
   6. Open System Context and the active System Rules. Compare the Plugin versions under [Section 1.20](#1-identity-selection-and-governed-setup).
   7. Let the user select a registered Identity under [Section 1.4](#1-identity-selection-and-governed-setup).
   8. Read its Identity Context and index. A Managing Agent has no index.
   9. Open the Agent workspace under [Section 1.15](#1-identity-selection-and-governed-setup).
      When the System is not calibrated, act under [Section 1.20](#1-identity-selection-and-governed-setup).

   Reuse existing accessible resources.
   Confirm absence before initiating Bootstrap under [Section 1.2](#1-identity-selection-and-governed-setup).

2. **Bootstrap.** When the System is confirmed absent, the General Meeting Agent holds a Bootstrap Meeting.
   It uses the Agent Key `general-meeting` from the start.
   Use the normal Meeting Lifecycle.
   Explain the proposed:

   - System storage: Google Drive or GitHub. For GitHub, the repository.
   - System Context.
   - System Rules.
   - Knowledge Base folder.
   - Responsibilities.
   - Minimum Identities.
   - Creation actions.

   The user decides the System storage. The user approves the System arrangement and its creation actions in that Meeting.
   No storage module is loaded during the Bootstrap Meeting.
   After CLOSE MEETING, the same Meeting Agent performs the approved Post-Meeting Actions:

   1. Create the folder “AI with me” and its System Rules Doc.
   2. Load the chosen storage module.
   3. Create the System with storage operation 15:
      - System Context, and in a GitHub System the repository file `System_Rules.md`.
        System Context holds the current Plugin version as its Calibrated Plugin version.
      - The Knowledge Base folder with its 00 Operating Guide and general Knowledge Base under [Foundation Section 4.9](01-foundation.md#4-scoped-knowledge-base).
      - The approved minimum Identities under [Section 1.11](#1-identity-selection-and-governed-setup).
        The General Meeting Agent registers itself with the same Agent Key.
      - The Bootstrap Meeting Record and Final Minutes as the new System's first records.
   4. Join the normal entry path at Identity selection. Only `general-meeting` continues in the Bootstrap Conversation.

   Bootstrap records remain in Conversation until the System storage exists.
   The General Meeting Agent requires no pre-existing Registry entry during Bootstrap.
   Inaccessibility alone does not prove absence.
   Resolve access or location uncertainty before creating another Root.
   Restore genuinely missing resources within existing approved authority and applicable System Rules.

3. **Minimum Identities.** Bootstrap establishes two Identities:

   - The General Meeting Agent, with Agent Key `general-meeting`.
   - The General Execution Agent, with Agent Key `general-execution`.

   The General Meeting Agent creates scoped Identities through Meetings.
   A Service Agent Identity is the exception. Its governing Meeting Agent creates it under [Service Lifecycle Section 1.2](08-service-lifecycle.md#1-role-and-setup).
   When the user asks for it, the General Meeting Agent also creates one Managing Agent under [Managing Lifecycle Section 1.4](10-managing-lifecycle.md#1-role-and-setup).

4. **Conversation Initiation.** After System entry, the user selects a registered operational Identity from System Context.
   Load that Identity's shared Role Lifecycle and its authoritative Identity Context.
   The Identity is then ready for NEW MEETING, NEW JOB, UPDATE ME or a Service Agent run.

   One Conversation serves one Identity. After selection, the Conversation keeps that Identity until it ends.
   Work as another Identity starts in a new Conversation.
   Load applicable System Rules and Plugin Instructions for the assignment.
   Continue work through the discovery requirements in [Section 2.14](#2-agent-responsibilities-stage-words-and-workflows).

5. **Identity discovery.** Discovery must support a directly supplied Identity Context Locator or a registered Identity resolved through System Context.
   Both paths must reach the Identity's authoritative Context through its identity folder.
   Locators follow [Foundation Section 2.15](01-foundation.md#2-governance-resources-and-dependencies).

6. **Identity meaning.** Each Identity must identify:

   - Its exact Agent Key.
   - Its Role.
   - Its Responsibility.
   - Its Scope.
   - Its identity folder Locator.

   Its Role selects reusable Plugin Instructions and the common Role Lifecycle.
   Identity registration follows [Foundation Section 2.3](01-foundation.md#2-governance-resources-and-dependencies).

7. **Identity isolation.** Distinct operational Identities must retain their own assignments and message inboxes.
   Separate Identities may share the same packaged Role Instruction.
   No Identity's responsibilities merge other Identities or their inboxes.

8. **Stable assignments.** An Agent Key must remain stable across Conversations serving the same assignment. Resolve the user's assignment against registered Scope information. Resolve missing or ambiguous Identities before scoped Messaging. An unresolved scoped assignment must not default to another Identity.

9. **Identity definition.** The user raises a new Identity in a Meeting with the General Meeting Agent.
   Together they define:

   - Name.
   - Role.
   - A short Responsibility and Scope.

   The user approves the Identity and its setup in that Meeting.
   Work purpose guides Workflow selection without requiring a rigid Scope taxonomy.

   Guidance for defining an Identity:

   - AI with ME is a documentation hub. Each Identity is responsible for one Scope of the hub.
   - Questions should find which Scope of the hub the Identity is responsible for.
   - The Responsibility and Scope should stay short. They state only what the Identity does.
   - Details stay in the Minutes and in the Identity's own later Meetings.
   - Identity setup only defines the Identity and creates and registers its files.
   - The Identity's own Meetings plan its Future Topics, Workflows and work.

10. **Assignment grouping.** Meeting Agent Identities are distinguished by Scope.
    A Book may have its own Book Meeting Identity.
    Group execution work under a small number of shared Execution Identities.
    The defining Meeting identifies the responsible Meeting Identity and approved assignment.

11. **Authorized Identity setup.** After CLOSE MEETING, the General Meeting Agent performs the approved Identity setup as Post-Meeting Actions:

    1. Create the identity folder and all its resources in System storage with their Operating Guides under [Foundation Section 5.1](01-foundation.md#5-identity-folder-index-and-inbox).
       In a GitHub System, Identity setup creates nothing in Google under [System Storage Section 1.6](09-system-storage.md#1-storage-choice-and-discovery).
    2. Record applicable Knowledge Bases in the Identity Context Knowledge Bases Chapter under [Foundation Section 3.9](01-foundation.md#3-identity-context).
       Always include the general Knowledge Base, with Relation Contributes.
    3. Register the identity folder Locator in System Context.
    4. Preserve and verify setup evidence.

    Other approved resource establishment remains with its authorized owner.

12. **Governance refinement.** The Meeting Identity responsible for the governing Scope must refine adopted:

    - Rules.
    - Workflow usage.
    - Resource purposes.
    - Output destinations.
    - Assignments.
    - Operating details.

    Implementation follows the responsible owner's authority and applicable Scope approvals.
    A change to how the Plugin works follows [Foundation Section 2.8](01-foundation.md#2-governance-resources-and-dependencies).

13. **Identity changes.** The Status field in System Context records each Identity's state: Active, Inactive or Archived.
    The user decides a Status change in a Meeting with the General Meeting Agent. That Agent updates the field as a Post-Meeting Action.
    System Rules set what happens to the identity folder of a retired Identity.
    When System Rules set nothing, the identity folder and its records stay unchanged.
    A Calibration still updates each folder that stands in the System Root.
    The folder of a reactivated Identity may return to the System Root.
    The General Meeting Agent then updates it under [Section 1.21](#1-identity-selection-and-governed-setup), steps 2 to 6.

14. **General Meeting Agent.** The General Meeting Agent is the Identity named in the System Context Governance Chapter.
    It owns System Governance, Identity definition and registration, and Handoff coordination.
    At Bootstrap it is `general-meeting`.
    The user may name another Identity in a Meeting with the current General Meeting Agent.
    Bootstrap rules stay in the Plugin. System Context records only the current name.

15. **Working mode at entry.** Before loading the Role Skill, the Agent opens its workspace with storage operation 2.2. It states the working mode to the user.
    The workspace follows [Environments and Acceptance Section 2.9](07-environments-and-acceptance.md#2-hybrid-local-working-and-deliverable-storage) and [System Storage](09-system-storage.md).
    Inactive or archived Identities must remain registered but disappear from normal active choices. They may be reactivated when appropriate.
    Their identity folders follow [Section 1.13](#1-identity-selection-and-governed-setup).

16. **Rules at entry.** The Agent loads the Global Communication Rules and the Global Writing Rules as Plugin Skills.
    It loads them after the working-mode step and before the Role Skill.
    Before writing an output that the Global Writing Rules govern, the Agent loads that Skill. When its text is already in the Agent's context, the Agent applies its rules.
    Rationale: the rules shape the Agent's thinking, so they load before any work.

17. **Local Bootstrap.** Local Bootstrap must establish missing Local System Rules and required working paths only.
    Central Identity and Context authority remain governed by [Foundation Section 2.3](01-foundation.md#2-governance-resources-and-dependencies) and [Foundation Section 3.1](01-foundation.md#3-identity-context).

18. **Fast entry.** The fast entry finds the System storage and its repository or root folder at entry step 2 under [Section 1.1](#1-identity-selection-and-governed-setup).

    1. When the Project instruction names the System storage, the Agent uses it.
       Otherwise the Agent asks the user whether the System storage is Google Drive or GitHub.
    2. **GitHub.** The Agent uses the repository that the Project instruction names. Otherwise it proposes two choices:
       - The default repository `<owner>/AI-with-me`.
       - A custom repository `<owner>/<repo>` that the user names.

       The owner of the default repository is the user's own GitHub account.
       The Agent loads storage-github. Entry continues at Section 1.1 step 5.
       Step 6 reads `System_Rules.md` and `System_Context.md` under storage operation 2.1.
    3. **Google Drive.** The Agent uses the folder that the Project instruction names. Otherwise it proposes two choices:
       - The default root folder “AI with me”.
       - A custom folder name that the user gives.

       The Agent locates that folder in Google Drive. Entry continues at Section 1.1 step 3.
    4. **The user does not know.** The Agent locates the Google Drive folder named “AI with me”. Entry continues at Section 1.1 step 3.

    Rationale: a GitHub System reads its rules straight from the repository. Entry is faster and the context is smaller.
    GitHub repository names hold no spaces, so the default repository name is `AI-with-me`.

19. **After a compaction.** A compaction replaces the earlier Conversation with a summary.
    After every compaction, the Agent completes these steps before any other work:

    1. Load again every Plugin Skill that its Identity and its current work use.
       They include the entry Skill, both Global Rules Skills, the storage module, the Role Skill and each Skill of the current work.
    2. Read System Context and the active System Rules again, including the user overrides, with storage operation 3.
       System Rules take priority over the Skills from step 1.
    3. Read the 00 Identity Context of its Identity again with storage operation 3.
    4. Decide whether to read the current Meeting Record, Job Record or Daily Record again. Read as much of it as needed.
    5. Continue the work as the same Identity, without the other entry steps.

    The Plugin ships a reminder hook in `hooks/hooks.json`: a `SessionStart` hook with the matcher `compact`.
    Its command prints one reminder text, which enters the context right after the compaction.
    The hook runs in every Conversation of a user who installed the Plugin.
    Its text therefore applies only when the Conversation runs an AI with ME Identity.
    The rule in the entry Skill stays complete on its own, because other hosts may not run the hook.

    Rationale: a summary keeps only an impression of the rules. A rule alone can be lost in the same compaction.
    The summary keeps part of the record, and the Agent reads the record when it writes in it.

20. **Calibration check.** A Calibration brings the System's copies of the Plugin templates up to the Plugin version.
    Chapter 4 of System Context holds the Calibrated Plugin version. A version has the form X.Y.Z.

    After reading System Context, every Agent compares X first, then Y, as numbers. It leaves Z out.
    The System is not calibrated when the Plugin's X.Y is higher, or when Chapter 4 holds no version.
    Rationale: a release that raises only Z changes no file of the user.

    When the System is not calibrated, the Agent acts by the selected Identity:

    - The General Meeting Agent proposes a Calibration to the user under [Section 1.21](#1-identity-selection-and-governed-setup).
    - Every other Meeting Agent, an Execution Agent or the Managing Agent tells the user in one line that the System is not calibrated.
      It asks the user to open a Meeting with the General Meeting Agent for a Calibration.
    - A Service Agent does nothing, because no person attends the run.

    The Agent then continues the work as usual. A System that is not calibrated works without an error.
    The record of a Meeting or a Job that was open during the Plugin update stays as it is.
    The next Meeting or Job follows the new version.

21. **Calibration.** Only the General Meeting Agent runs a Calibration.
    A Plugin update replaces the templates. It changes no copy in the System.

    A Calibration covers the resources that the Plugin templates created:

    - System Context and System Rules, with each second copy that the storage module names.
    - The 00 Operating Guide of the Knowledge Base folder.
    - The resources in the identity folder of each registered Identity, whatever its Status, including each Service Agent.
      An Identity whose folder no longer stands in the System Root is left out.

    In each resource, it updates only these parts:

    - The Operating Guide.
    - The Chapters and columns that the template names.
    - In System Rules, the starter rules.

    Existing records stay unchanged, and each index row keeps its content.
    When the template adds an index column, only the new cell of each existing row is filled.
    The authority of the General Meeting Agent covers these parts in the folder of every Identity.
    The content of each other Chapter stays with its Identity.

    The steps are:

    1. The General Meeting Agent proposes the Calibration as an Agenda item of a new Meeting or the active Meeting. The user decides.
    2. A Sub-agent compares each resource with its current template. It reports each difference as one of these kinds:
       - Outdated: the template changed and the copy did not.
       - Override: a rule in System Rules sets the difference. The copy is not outdated.
       - Own content: the user or the Identity added it, as the guide allows.
         Examples are metadata, an amended index column, a run log page arrangement and entries under Operating references.
       - Own rule: the user or the Identity added a rule to the guide, and System Rules do not hold it.
         An entry under Operating references that changes a Plugin rule is also an own rule.

       Version history shows the origin of a difference.
    3. The General Meeting Agent shows the user the differences, grouped by kind of resource.
       For each group, it states the affected Identities, what the update changes and what stays.
    4. The user decides each group. Each answer is recorded as a Decision.
       When the user keeps an own rule or an older arrangement, it becomes an override in System Rules.
       Each approved update is an Action under [Meeting Lifecycle Section 2.7](03-meeting-lifecycle.md#2-discussion-and-outcomes).
    5. The General Meeting Agent makes the approved updates in this order:
       1. It updates System Rules. Each subject has one rule there.
          - It replaces the outdated text of each starter rule. It keeps the user's values in it, such as the repository.
          - It adds each missing starter rule after the existing rules.
          - It adds each override. When a starter rule has the same subject, it combines both in one rule that states the user's arrangement.
       2. It replaces the outdated text of each Operating Guide. It adds each new Chapter that the template names.
          Text that differs because of an override stays. It removes each own rule that the user dropped.
          All own content stays. It moves unchanged when the template gives it another Chapter.
          An example is the entries under Operating references. They move to the Operating References Chapter.
       3. It adds each new index column and renames each renamed one. Columns that the Identity amended stay.
          It fills the new cell of each existing row from the System, such as the link to its Meeting Record.
    6. It verifies each resource with storage operation 10.
       A Sub-agent compares each resource with its earlier version. It confirms that all own content is still there.
    7. As the last step, it writes the Calibrated Plugin version in Chapter 4 of System Context.
       It writes the full version of the Plugin whose templates it compared.
       When no difference of step 2 needs a decision, it goes straight to this step.
       When the earlier version of a GitHub System was below 1.0.0, it tells the user once that a Managing Agent is available.

    One Calibration covers all versions since the last one, because it compares with the current templates.

## 2. Agent responsibilities, stage words and Workflows

1. **Responsibility, Scope, and Output.** Responsibility defines the result or quality obligation an Agent must guarantee.

   Scope defines permitted:

   - Activities.
   - Resources.
   - Authority.

   Output identifies actual deliverables or result evidence. Each confirmed Job Scope must remain within the assigned Agent's authority.

2. **Roles and Lifecycles.** The four Roles are Meeting Agent, Execution Agent, Service Agent and Managing Agent.
   A Service Agent follows the [Service Lifecycle](08-service-lifecycle.md).
   The Managing Agent follows the [Managing Lifecycle](10-managing-lifecycle.md).
   A Role is distinguished by its internal Lifecycle or Protocol.
   Every Identity must use the common Lifecycle of its Role.

   Each Identity retains its own:

   - Responsibility.
   - Scope.
   - Output.

   Lifecycle governs the Role's internal work.
   Workflow guides a particular Task or Deliverable across relevant Agents.

3. **Meeting responsibility.** Meeting Agents organize:

   - Discussion.
   - Research.
   - Planning.
   - Substantive decisions.

   [Section 2.21](#2-agent-responsibilities-stage-words-and-workflows) suggests which part of this work goes to Sub-agents.
   A Meeting Agent's Scope holds two kinds of work:

   1. Discussion and decisions.
   2. Deliverable work with its own Sub-agents inside a Meeting. [Meeting Lifecycle Section 6](03-meeting-lifecycle.md#6-meeting-job) calls this a Meeting Job.

   An Execution Identity executes each Deliverable that the user assigns to it.
   The user chooses which Identity executes each Deliverable.
   Every Meeting has an M key, including a Meeting that makes a Deliverable.

   Each Meeting Identity governs only its assigned Scope.
   A governance assignment may include applicable operating rules.
   Approved Post-Meeting Actions follow [Meeting Lifecycle Section 4](03-meeting-lifecycle.md#4-post-meeting-actions).

4. **Document drafting responsibility.** An Execution Identity drafting a document must completely and readably preserve confirmed decisions.
   These independent documents are normally human-facing and high-requirement.
   A typical small document count is not a hard limit.

   The substantive author determines permitted:

   - Organization.
   - Methods.
   - Verification.

   Execution Parent and Sub-agent responsibilities follow [Execution Lifecycle Section 4](04-execution-lifecycle.md#4-execution-parent-and-sub-agents).

5. **Reusable resource maintenance.** An assigned Execution Identity must maintain coherent authoritative reusable operating resources.
   Its writing must express rules and relationships precisely enough for AI interpretation and reuse.
   Independent documents and other Deliverables remain with their assigned owners.

6. **System resource changes.** An Execution Identity may perform authorized System resource synchronization or updates within an approved Job Scope.
   A Knowledge Base and a Deliverable Guideline are never among them, under [Execution Lifecycle Section 5.9](04-execution-lifecycle.md#5-job-record).

   It must preserve each affected working Scope's:

   - Functional working state.
   - Adopted Governance.
   - Assignments.
   - Customization.

   Implement approved governing decisions under the Identity's own Job approvals.
   Authorized targets may include System Context and applicable System Rules.
   Meeting-owned Bootstrap and Identity setup follow [Section 1](#1-identity-selection-and-governed-setup).
   Respect the owning Scope's Governance authority.

7. **Resource ownership.** Each Meeting Identity maintains its own Meeting Records and Final Minutes.
   These remain separate resources under [Meeting Lifecycle Section 5](03-meeting-lifecycle.md#5-meeting-artifacts).
   Each Execution Identity remains responsible for its approved Deliverables.
   Parent ownership of Job Records follows [Execution Lifecycle Section 4.2](04-execution-lifecycle.md#4-execution-parent-and-sub-agents).

   The following belong in the Job Record:

   - Its Execution Plan.
   - Approvals.
   - Changes.
   - QA.

   Identity Context maintenance follows [Foundation Section 3](01-foundation.md#3-identity-context).
   Shared Knowledge Base maintenance follows [Foundation Section 4](01-foundation.md#4-scoped-knowledge-base).

8. **Shipped Agents.** The Plugin ships four Agents: the Meeting Agent, the Execution Agent, the Service Agent and the Managing Agent.

9. **Independent QA responsibility.** Independent QA is a normal Workflow under [Quality Section 2.1](06-quality.md#2-independent-qa-workflow).

10. **Meeting execution responsibility.** A Meeting Identity owns its approved Post-Meeting Actions and resulting Deliverables within [Meeting Lifecycle Section 4](03-meeting-lifecycle.md#4-post-meeting-actions).

11. **Stage words.** NEW MEETING, CLOSE MEETING, NEW JOB, PROCEED EXECUTION and UPDATE ME are the user's stage words.
    Deliverable work in a Meeting starts at the user's Agenda confirmation. It needs no NEW JOB.
    Each stage flow lives in the Role Skill of the Plugin.
    A stage word must respect these limits:

    1. It does not autonomously trigger work.
    2. It does not expand authority.

    A message from the Managing Agent carries a stage word only under [Managing Lifecycle Section 2.3](10-managing-lifecycle.md#2-sessions-and-authority).

12. **Shared Execution foundation.** Execution Identities must apply shared Global Rules.
    Assigned Instructions must reflect each Identity's Responsibility and work type.
    Apply the common Role Lifecycle under [Section 2.2](#2-agent-responsibilities-stage-words-and-workflows).
    Separate scoped Identities retain distinct Scopes and own work records.

13. **Dynamic resolution.** Shared Meeting and Job flows must identify the invoking Identity and record category.

    Resolve the Identity's currently authorized Responsibility and Scope from System Context.
    Resolve the applicable record Target Location through Identity Context and current System Rules.

    A shared flow must not assume a particular Identity or fixed Workspace.
    It must not copy or widen Identity Scope.
    Resolve missing Scope before acting.

14. **Discovery before repeated questions.** All Agents must discover accessible information before requesting it again from the user.

    Discover relevant:

    - Context.
    - The current Workflow.
    - Progress checkpoints.
    - Messages.
    - Work Requests.
    - Records.
    - Required source references.

    Continue from the selected Identity and current information without requiring the user to reconstruct prior work.

15. **Supported options.** For discoverable matters, Agents must present supported options and their best available Proposal.
    For the user's own knowledge, Agents listen first under [Global Communication Rules Section 5](global-communication-rules.md#5-interaction-modes).
    The user may provide new inputs, select alternatives or revise the direction.

16. **Workflow definitions.** Standard Workflow Definitions must reside in the Plugin.
    User-created Workflows may reside in an appropriate Knowledge Base.
    Workflow outcomes and subject knowledge belong in the relevant Knowledge Base under [Foundation Section 4.2](01-foundation.md#4-scoped-knowledge-base).
    Preserve the standard Book and Business Document outcomes in [Book Development Workflow](workflows/book-development.md) and [Business Document Development Workflow](workflows/business-document-development.md).
    Refine permitted methods through practical experience without changing confirmed flow requirements.
    Each Workflow follows the Workflow executor rule in [Requirements Overview Section 2.12](README.md#2-binding-non-functional-requirements).
    Workflow progress belongs in the owning Identity's Identity Context.

17. **Task Workflow selection.** The user selects the Workflow when a Task starts.
    The Agent may propose a Workflow from the Plugin and the Knowledge Bases.
    If none is suitable, work normally under the assigned Role Lifecycle using:

    - Domain knowledge.
    - Available tools.
    - Judgment.

    Absence of a suitable Workflow does not require a mandatory fallback Workflow or special Proposal.
    Website, Governance and Code Development run as normal work.
    A Workflow for them may arrive later through a Knowledge Base or a Plugin update.
    Existing Scope and approval requirements still apply.

18. **Workflow progress and customization.** Keep the current stage in the Identity Context of the Agent owning the current step.
    Transfer stage ownership only through a normal Handoff.
    Each Identity may customize how a Workflow runs within its approved work.
    The default is one full draft. A large Book may use Chapter-by-Chapter drafting.

19. **User review and revision ownership.** A Deliverable made in a Meeting is reviewed in its review Agenda items under [Meeting Lifecycle Section 6.4](03-meeting-lifecycle.md#6-meeting-job).
    This rule applies in every Workflow and in work without a Workflow.

    In Book and Business Document Workflows, the user makes final decisions.
    Leave space for user input. Advise when asked or when direction is unclear.
    After user review, apply this revision rule:

    1. The Meeting Agent assesses whether each change is small under [Sub-agents Section 4.10](guidelines/sub-agents.md#4-loops). Every other change is large.
    2. For a small change, the Meeting Agent proposes a direct edit to the user.
    3. The Proposal states the impacted range and shows the exact current and amended text.
    4. With the user's approval, the Meeting Agent makes the edit as an approved Post-Meeting Action.
    5. Without that approval, or for a large change, record the feedback in the Minutes.
    6. The Execution Agent revises from the Deliverable Guideline and those authoritative Minutes.

    Assessment alone does not authorize an edit.
    Preserve the approved Scope and normal approval gates.

20. **Decision Changes and lessons from a Job.** A Completion Notice can ask the Meeting Agent to handle the Section "Decision Changes" of its Job Record.
    [Execution Lifecycle Section 5.9](04-execution-lifecycle.md#5-job-record) defines the Section.
    The Meeting Agent proposes one Agenda item on its entries.
    When a Job Record of an older version has no such Section, it takes these points from the edit records and the Learning Candidates.

    The Meeting Agent investigates each entry on work of its Identity, and each entry that the notice points to, before it discusses the entry.
    It reads the earlier decision where it stands, what the user said in the Job Record and the impacted parts of the Deliverable.
    It finds what else the change affects and works out how to handle it.

    It shows the user all entries in one list, each with what the user already said and its proposal.
    The user decides each entry, and one answer can cover the whole list. The Meeting Agent asks only what the user's words leave open.
    An example is whether a change replaces the earlier decision or holds only for this version.

    Each answer is recorded as a Decision. What holds only for this version stays out of the Guideline, also the lesson about it.
    The Final Minutes carry these Decisions to the consolidation under [Meeting Lifecycle Section 3.7](03-meeting-lifecycle.md#3-closing-and-handoff).
    The Meeting Agent routes them itself under [Foundation Section 4.4](01-foundation.md#4-scoped-knowledge-base).

    A Completion Notice can also point to a lesson in the Job Record that helps every Identity.
    The Meeting Agent reads it there. It proposes an Agenda item for it, together with any Decision Changes of the same Job.
    It shows the user the problem and the lesson.
    It asks the question of [Records, Messaging and Experiences Section 3.8](05-records-messaging-and-experiences.md#3-experience-learning).

21. **Meeting Agent as a director.** This requirement is a guideline. It applies to every Meeting, with or without a Deliverable.
    The Meeting Agent is the director of a company. It discusses, judges, instructs and records. Its Sub-agents do the hands-on work.

    [Sub-agents Section 8](guidelines/sub-agents.md#8-work-of-a-director) sets what stays with it, what goes to a Sub-agent and how it judges each piece of work.
    The Meeting Agent loads the sub-agents Skill before its first work beside the discussion and its own records.
    It runs every Sub-agent under that Skill and chooses the model itself under [Sub-agents Section 3.2](guidelines/sub-agents.md#3-work-and-models).
    These points belong to the Meeting Agent only:

    - Its own records are the Meeting Record, the Final Minutes, Identity Context, the 01 Index, its inbox and the messages it sends.
    - An Action still needs its authorization under [Meeting Lifecycle Section 2.7](03-meeting-lifecycle.md#2-discussion-and-outcomes).
    - For each step that tells the Meeting Agent to read, search, write or change something, this requirement suggests who does the work.
