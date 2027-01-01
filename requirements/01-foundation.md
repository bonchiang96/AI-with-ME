# Foundation

Return to the [Requirements Overview](README.md).

## 1. Repository, distribution, and installation

1. **Source authority.** One GitHub Repository must be the authoritative development and distribution source for the Plugin and reusable operating resources. Maintain their common instructions in that source.

2. **README.** The root README must explain the Framework for its readers in plain words.
   Use [Global Writing Rules](global-writing-rules.md) Standard Mode.

   Include:

   - What the Framework is and why it exists.
   - One simple flow picture.
   - Required and optional dependencies.
   - A short getting-started section.
   - Resource locations.
   - The License.

   Link to the Requirements instead of restating their rules.
   Direct readers to available resources and identify future resources accurately.
   Neither the Requirements nor README carries version labels.
   GitHub commit history provides versioning.

3. **Requirements area.** A dedicated Requirements area must contain the consolidated requirements baseline. Source-to-requirement traceability must remain durable. Private governance references belong in private supporting records.

4. **Plugin area.** A separate Plugin area must contain:

   - Plugin source.
   - Packaged resources.
   - The eventual installable deliverable.

   It must provide these reusable resources:

   - Agent Instructions.
   - Initiation.
   - Forward Lifecycles.
   - Applicable Frameworks.
   - Standard templates and Operating Guides under [Section 6](#6-templates-and-operating-guides).

5. **Documentation area.** A separate, richer Documentation area is a desired reference.

   It should explain:

   - Concepts.
   - Principles.
   - Operation.
   - Environments.
   - Integration expectations.
   - Detailed usage.

   Its practical organization belongs to authorized drafting work.

6. **Private installation.** Distribution must support users performing these actions with their own Private Plugin from GitHub source:

   - Creating it.
   - Manually installing it.
   - Manually updating it.

   The package is the plugin folder with two manifests.
   It includes the reminder hook under [System, Identity and Entry Section 1.19](02-system-identity-and-entry.md#1-identity-selection-and-governed-setup).
   An update reinstalls the Plugin from a chosen commit.

7. **AI-led installation.** A user may give an AI the Repository URL.

   The AI must complete these actions:

   1. Read the README.
   2. Locate the Plugin and installation guidance.
   3. Assess dependencies.
   4. Assist installation using available tools and granted permissions.

8. **Missing capabilities.** The AI must explain the practical limitation when any necessary dependency is unavailable:

   - A connector.
   - A capability.
   - A permission.

   It must discuss the next authorized step. It must perform or guide permitted setup within its capabilities.

9. **Installed operation.** The installed Plugin must contain shared instructions and resources required for normal Agent operation without routine GitHub reads. GitHub supplies intentional updates and source distribution. Current governance and records must be obtained from their System storage authority.

10. **Installation design boundary.** AI-native installation guidance is required. Public Plugin publication and automatic GitHub synchronization are outside the adopted distribution design.

    The following are not mandatory requirements:

    - Compatibility matrices.
    - Per-AI packages.
    - Platform installation tests.

11. **External setup guidance.** Framework GitHub documentation must describe AI with ME rather than store fixed third-party setup steps.

## 2. Governance resources and dependencies

1. **System storage authority.** System storage is the authority for governance, records, indexes and inbox messages.
   A System has one System storage, Google Drive or GitHub, under [System Storage Section 1](09-system-storage.md#1-storage-choice-and-discovery).
   Hybrid local working and Deliverable storage follow [Environments and Acceptance Section 2](07-environments-and-acceptance.md#2-hybrid-local-working-and-deliverable-storage).

   This authority applies across:

   - ChatGPT.
   - Local environments.
   - Future independent AI execution.

2. **System Root.** The fast entry under [System, Identity and Entry Section 1.18](02-system-identity-and-entry.md#1-identity-selection-and-governed-setup) finds the System Root.
   In a Google Drive System, the System Root is the Google Drive root folder. Its default name is “AI with me”.
   In a GitHub System, the System Root is the repository root.
   The System Root must provide access to:

   - Central System Context.
   - Applicable System Rules.
   - Identity folders under [Section 5.1](#5-identity-folder-index-and-inbox).
   - The Knowledge Base folder under [Section 4.9](#4-scoped-knowledge-base).
   - Resources for registered working Scopes.

   Environment System Rules govern their actual storage structure.
   Local environments must use this central Root rather than create another System Root.
   In a GitHub System, the folder “AI with me” holds only System Rules and the Agent Key folders. An Agent Key folder holds assets, and a Google Doc review copy when the user asks for one. A review copy is trashed after the agreed changes are committed. An asset stays in Google Drive.
   This follows [System Storage Section 1.6](09-system-storage.md#1-storage-choice-and-discovery).
   Bootstrap follows [System, Identity and Entry Section 1.2](02-system-identity-and-entry.md#1-identity-selection-and-governed-setup).

3. **System Context.** System Context must provide central authority for Identity registration.
   Its Registry must list one Locator per Identity: its identity folder under [Section 5.1](#5-identity-folder-index-and-inbox).
   System Context must also reference the Knowledge Base folder and its index under [Section 4.9](#4-scoped-knowledge-base).
   Maintain one authoritative registration per Identity, including its assigned Responsibility and Scope.
   Local environments must use the assigned central Identity without creating a separate Local Identity Registry.

   Its Governance Chapter names the General Meeting Agent and holds the Calibrated Plugin version.
   The version follows [System, Identity and Entry Section 1.20](02-system-identity-and-entry.md#1-identity-selection-and-governed-setup).

   Preserve current System configuration.
   Routine progress belongs in its owning records or current Identity references.

4. **System Rules.** System Rules must express user-defined shared operating conventions.
   The file is named System Rules. System Rules must govern:

   - Document creation.
   - Locations and storage structure.
   - Resource maintenance.

   The System Rules Doc in the folder “AI with me” is a navigation under [System Storage Section 1.4](09-system-storage.md#1-storage-choice-and-discovery).
   In a GitHub System, every active rule lives in the repository file `System_Rules.md`.

   Chapter 2 is named Storage Rules. It starts with the starter rules for the System storage, numbered in sequence.
   A Google Drive System starts with these rules:

   1. System storage: Google Drive.
   2. Documents: Google Docs with heading styles and native tables.
   3. Page names: date — Topic — key, such as 2026-10-27 — Plugin Build — J-0256.
   4. Date and time: YYYY-MM-DD HH:MM in 24-hour time with the time-zone abbreviation.
      An example is 2026-10-27 19:45 MYT.
   5. Sub-agent loop maximum: the default is three rounds. The Parent agrees the maximum for a task with the user, mainly by quota.
   6. Retired Identity folder: the identity folder and records of an Inactive or Archived Identity stay unchanged.
      A Calibration still updates the folder.
      This is the default. The user may set another arrangement.

   A GitHub System starts with these rules:

   1. System storage: GitHub.
   2. Repository: the repository URL.
   3. Branch: every Agent commits to `main`.
   4. Documents: Markdown with pipe tables.
   5. Page names: the names follow [System Storage Section 4.3](09-system-storage.md#4-github-storage), such as `2026-10-27-Plugin_Build-J-0256.md`.
   6. Date and time: the same rule as in a Google Drive System.
   7. Sub-agent loop maximum: the same rule as in a Google Drive System.
   8. Retired Identity folder: the same rule as in a Google Drive System.

   Local System Rules contents follow [Environments and Acceptance Section 2.2](07-environments-and-acceptance.md#2-hybrid-local-working-and-deliverable-storage).

   Apply the rules for the actual execution environment.
   A further inbox Type is a customization added through System Rules under [Section 5.5](#5-identity-folder-index-and-inbox).
   Rule priority follows [Section 2.8](#2-governance-resources-and-dependencies).

5. **Resource purposes and destinations.** Governing configuration must define known deliverables and meaningful destinations.
   For each maintained resource, identify the necessary:

   - Purpose.
   - Expected outcome.
   - Location.
   - Responsible Identity.

   Identity Context must reference its own applicable record destinations under [Section 3.3](#3-identity-context).
   Storage follows [Section 2.4](#2-governance-resources-and-dependencies).

6. **Workflow customization.** Governed working arrangements may customize a Workflow's:

   - Stage outcomes.
   - Deliverables.
   - Target Locations.
   - Assigned maintenance responsibilities.

   These arrangements may evolve through confirmed decisions and practical work.
   Preserve Role Lifecycle authority under [System, Identity and Entry Section 2.2](02-system-identity-and-entry.md#2-agent-responsibilities-stage-words-and-workflows).

7. **Context discovery.** An Identity must open its own Identity Context and index to discover relevant:

   - Records.
   - Collaboration partners.
   - Deliverables.
   - Working references.

   System Context supplies the registered identity folder Locator.

8. **Contextual priority.** Every rule in the Plugin is a default, including each item marked as a Rule.
   System Rules take priority over the Plugin and are the one place for an override.
   A choice that the Plugin itself gives to another place stays in that place.
   Examples are the way of working in a Deliverable Guideline and the content language in Identity Context.

   Only the Plugin's author changes the Plugin, through the General Meeting Agent of the author's own System.

   Every other user changes its behaviour through a rule in their own System Rules. That rule overrides the Plugin.
   The user decides the rule in a Meeting with the General Meeting Agent, which adds it to System Rules.
   Rationale: a Plugin update replaces the Plugin files. It leaves System Rules unchanged.

   Interpret other governing overlap using:

   - Context.
   - Purpose.
   - Source authority.
   - Known intent.
   - The situation.

   An exhaustive override matrix or mechanical conflict algorithm is not required.

9. **Source loading.** Agents should reuse static instructions available in the effective Conversation Context unless their applicability changes.
   They must read dynamic context and working data when current information is needed.
   Load applicable Plugin Skills selectively at the relevant Lifecycle stage.
   Local Agents need not reread System storage for each ordinary file operation.

10. **Meaningful resources.** Every maintained resource should serve an identified purpose. Resource creation must follow authorized Responsibility, Scope and actual operating needs.

11. **Indexes.** Each Identity keeps its index in System storage under [Section 5.2](#5-identity-folder-index-and-inbox).

12. **Handoff.** Agents exchange Work Requests and Completion Notices through inboxes.
    Deliverable work handed to a later Meeting has its Handoff in a Future Topic under [Meeting Lifecycle Section 3.5](03-meeting-lifecycle.md#3-closing-and-handoff).
    Inbox use follows [Records, Messaging and Experiences Section 2](05-records-messaging-and-experiences.md#2-messaging).
    Identity discovery and essential governance must remain possible through System storage resources.

13. **Integration expression.** Integration requirements must identify:

    - The authoritative resource.
    - The necessary action.
    - The expected output.
    - Applicable constraints.

    Connector invocation methods belong to the executing AI.

14. **Identity directory.** Each Identity entry in System Context has these fields:

    - Agent Key.
    - Role.
    - Responsibility and Scope, in one line or a few sentences.
    - Location of the identity folder.
    - Status: Active, Inactive or Archived.

    Add fields only when they serve a genuine directory purpose. Keep each directory compact. Identity Context current references follow [Section 3](#3-identity-context).
    Index files, the Knowledge Base folder Index and Identity Context lists follow their own templates.

15. **Locator.** A Locator is the exact link of a resource or a page in System storage.
    Each storage module defines the Locator form under storage operation 11.
    In Google Drive, it is the Google Docs link, or the Tab link for a Tab.
    In GitHub, it is the path from the repository root with a leading `/`.

## 3. Identity Context

1. **Starting context.** Every Identity must maintain one consolidated central Identity Context in System storage as its starting context for work.
   It contains current working information, future work and operating references.
   It is not described as memory.
   Complete historical evidence belongs in its original Records and Minutes.
   Local environments use this authoritative Context without creating a duplicate Local Context.
   It is the 00 Identity Context file in the identity folder under [Section 5.1](#5-identity-folder-index-and-inbox).

2. **Required Chapters.** Identity Context must contain these seven Chapters:

   1. Operating Guide.
   2. Future Topics.
   3. Working Group.
   4. Important Learning.
   5. Important Things or High-Priority Items.
   6. Knowledge Bases.
   7. Operating References.

   The Operating Guide follows [Section 6](#6-templates-and-operating-guides).
   Working Group contains peer Identities and Handoff relationships.
   Important Learning follows [Section 3.11](#3-identity-context).
   Important Things or High-Priority Items follows [Section 3.12](#3-identity-context).
   Knowledge Bases follows [Section 3.9](#3-identity-context).
   Operating References follows [Section 3.7](#3-identity-context).
   Metadata follows [Section 3.10](#3-identity-context).

3. **Own record locations.** The identity folder holds the Identity's own Minutes, Meeting Records and Job Records under [Section 5.1](#5-identity-folder-index-and-inbox).
   The Operating References Chapter must reference applicable Target Locations for additional Identity-owned records or resources.

   Distinguish sources for reading from authorized record-writing destinations.

4. **Verified operating information.** An Identity may update its independently derived information whenever useful within its Responsibility and Scope.
   Deliverable registration follows [Section 5.4](#5-identity-folder-index-and-inbox).

5. **User-originated decisions.** User-originated decisions require appropriate authoritative support.
   User-confirmed Meeting matters enter authoritative Identity Context only after verified Closed Meeting Minutes.
   Preserve the relevant source reference.

6. **Working Group.** Working Group may retain real collaboration selected by relevant participants.
   It may include useful Identity pairings and collaboration patterns.
   The Agent determines useful maintenance timing through judgment.
   User-originated decisions follow [Section 3.5](#3-identity-context).

7. **Operating References.** This Chapter holds the references that the Identity's current work needs.
   Beside the Target Locations of [Section 3.3](#3-identity-context), it may preserve useful:

   - Workflow references.
   - Useful Workflow usage.
   - The current Workflow stage.
   - Related Minutes.
   - Meaningful verified accomplishments.

   The Operating Guide Chapter holds only the Operating Guide and the metadata.

8. **Organization.** Each Identity controls content organization within the seven required Chapters.
   Keep each Chapter's meaning within its purpose.

9. **Knowledge Bases Chapter.** The Knowledge Bases Chapter lists each Knowledge Base the Identity uses or contributes to.
   Each entry has these fields:

   - Name.
   - Location.
   - Relation, with the value Uses or Contributes.

   Update the list at these points:

   1. Identity setup.
   2. Knowledge Base creation.
   3. Use of a newly found source.
   4. Discovery of a broken link.

10. **Metadata.** Identity Context metadata holds:

    - The Agent Key.
    - The Role.
    - The identity folder location.

    Responsibility and Scope stay only in System Context under [Section 2.14](#2-governance-resources-and-dependencies).

11. **Important Learning.** Important Learning holds Identity-level Experience.
    It records what helps this Identity across its Deliverables.
    Examples include what the user finds wrong or good in its results, and the ways of working that suit the user.
    Its content comes from Experience capture under [Records, Messaging and Experiences Section 3](05-records-messaging-and-experiences.md#3-experience-learning).
    It may also hold what the Agent decided, concluded or found out itself, marked as the Agent's own. This guides only this Agent.

12. **Important Things or High-Priority Items.** This Chapter holds what is important within the Identity's Scope.
    Examples include:

    - The core idea of the Scope or a part of it.
    - Important parts of a module or Deliverable.
    - What the user stresses as important and must not go wrong.

    Its content comes from verified Closed Minutes under [Section 3.5](#3-identity-context).

13. **Chapter meaning.** One subject may appear in several Chapters.
    Each Chapter holds only its own meaning.
    Example: a core module goes to Important Things or High-Priority Items.
    A lesson from it that helps across the Identity's Deliverables goes to Important Learning.

14. **Update timing.** Update every Chapter that has content in one step.
    The Agent consolidates Important Learning itself and shows the user no list of it.
    The step runs after Experience capture and before the Handoff or Completion Notices.
    The Role Lifecycles define the order under [Meeting Lifecycle Section 3.7](03-meeting-lifecycle.md#3-closing-and-handoff) and [Execution Lifecycle Section 3.1](04-execution-lifecycle.md#3-completion-and-communication).

## 4. Scoped Knowledge Base

1. **Knowledge resources.** A scoped Knowledge Base must store external subject information for a defined Scope.
   Examples include:

   - A company.
   - A Brand.
   - A Book.
   - A specialist domain.

   One Scope may contain multiple Knowledge Bases.
   The general Knowledge Base stores Experience only under [Section 4.9](#4-scoped-knowledge-base).
   Multiple Identities may use or maintain the same Knowledge Base.
   No Knowledge Base belongs to an Identity.

   A Meeting Agent adds the Knowledge Base folder index line when it creates a Knowledge Base.
   Any Meeting Agent may update the line's Description when the Knowledge Base's Topic changes.
   The Description changes only then.

2. **Current content.** Include only currently valid content within the Knowledge Base's Scope:

   - External subject knowledge that has the user's agreement.
   - User-created Workflows permitted under [System, Identity and Entry Section 2.16](02-system-identity-and-entry.md#2-agent-responsibilities-stage-words-and-workflows).

   Preserve adopted future directions as future directions rather than completed implementation.

   When the source records Rationale or Design Intent, keep it with the knowledge it explains.
   When the source keeps User's words, keep them with the knowledge they explain.
   Keep only the reasons for the current truth. Do not record why older content was replaced.

   Exclude:

   - Exploratory ideas.
   - Unresolved choices.
   - Superseded content.
   - Future Jobs.
   - Deliverable progress.

   Historical Closed Minutes and Records preserve past evidence.

   Only content that the user states, or agrees is right, enters a Knowledge Base or a Deliverable Guideline.
   This covers each fact, each rule, each requirement and each way of working. It covers the general Knowledge Base too.
   These have the user's agreement:

   - A Decision that the user made or approved, with each part that the user stated or saw when agreeing, such as its Rationale.
   - A Finding that the user stated or accepted.
   - A judgment that the user states on a Deliverable.

   In the Meeting, the Agent asks the user whether the content is right. It never asks where the content goes, because it routes the content itself.
   It asks only about content that later work should rest on.

   What an Agent decided, concluded or found out itself stays out without this agreement, also when the Agent has verified it.
   It may stand in the record, where every Agent can find it.
   It may also stand in the Identity Context of this Agent, where it guides only this Agent.
   When it differs from what the user says, what the user says counts.
   Rationale: a source can be wrong. The user judges what is a fact under [Requirements Overview Section 1.4](README.md#1-framework-definition).

   A document that is not written under the rules of the System is not valid. Its content is then not valid either.
   A Knowledge Base or a Deliverable Guideline is not valid when many of its decisions are not the user's.
   An Agent judges the document as a whole, not line by line.

   An Agent follows each document as it stands. Older content stays until new content replaces it.
   A change or a consolidation applies the limits on what may enter only to what it adds.
   The Agent asks whether a document is valid only when every rule was kept and the result is still not what the user wants.
   When the document is not valid, the Agent shows the user the facts. It never drops or cleans the document on its own.
   The user decides how to clean it. The Meeting Agent that governs the document or its subject then cleans it directly.
   Cleaning only removes content. Anything new follows [Section 4.7](#4-scoped-knowledge-base).
   Rationale: Agents judge right and wrong by these documents. A rule that the user never gave can spoil a good Deliverable.

3. **Decision classification.** After every Meeting closes with verified Closed Minutes, review the entire Minutes. Classify confirmed Meeting outcomes, including each Decision, by their actual meaning.

   One Decision may contain:

   - External subject knowledge.
   - Governance configuration.
   - Execution instructions.

   Route each part to its accountable owner without losing material meaning.
   The Closed Minutes hold what has the user's agreement and what was done, under [Meeting Lifecycle Section 3.2](03-meeting-lifecycle.md#3-closing-and-handoff).
   What was done stays in the Minutes. It enters no Knowledge Base and no Guideline.

4. **Semantic routing.** Route confirmed meaning according to its owner:

   1. External subject knowledge belongs in an applicable scoped Knowledge Base.
   2. Guidance for a Deliverable belongs in its Deliverable Guideline under [Section 4.12](#4-scoped-knowledge-base).
   3. Future Topics and High-Priority Items belong in Identity Context under [Section 3](#3-identity-context).
   4. Governance belongs in its applicable authoritative resources.
   5. Job-specific instructions remain in relevant Closed Minutes and Job authority.

   Experience follows [Records, Messaging and Experiences Section 3](05-records-messaging-and-experiences.md#3-experience-learning).

   Mentioning a working Scope does not itself make an instruction subject knowledge.

5. **Consolidation.** For an update, read the complete current Knowledge Base.
   Also read the complete new verified Closed Minutes.
   Consolidate current scoped subject knowledge throughout the complete resource.

   A Sub-agent that consolidates receives these sources:

   - The whole resource and the complete Closed Minutes.
   - The Knowledge Base folder 00 Operating Guide.
   - The knowledge-base Skill, for the format in its Section 3 and the content limits in its Sections 5 and 5.1. For a Guideline, also its Section 12.

   It classifies the outcomes for that resource and finds the parts to consolidate itself under [Sub-agents Section 7](guidelines/sub-agents.md#7-instruction-detail).
   Its direction under [Sub-agents Section 6.6](guidelines/sub-agents.md#6-feed-and-record) comes from the Scope of the resource and the Closed Minutes.
   Consolidate every contribution, including Experience, into the existing content rather than appending it.
   Ordinary updates do not require rereading the full Historical Minutes collection.

   During consolidation:

   1. Retain all valid knowledge.
   2. Integrate the new content that has the user's agreement.
   3. Replace only genuinely superseded content.
      Replace its Rationale and Design Intent with those of the new truth.
   4. Apply [Global Writing Rules](global-writing-rules.md) Standard Mode.
   5. Useful paragraph-level source references may be included.
   6. Run C1 Writing checking under [Quality Section 1.4](06-quality.md#1-quality-checks).

6. **Execution sources.** Execution must use relevant scoped Knowledge Bases for current subject knowledge.
   It must use the Deliverable Guideline for current Deliverable guidance.
   It must also use the specific authoritative Closed Minutes for work instructions.

7. **The one way in.** Content enters a Knowledge Base or a Deliverable Guideline only when it gets the user's agreement in a Meeting.
   The Closed Minutes of that Meeting hold this agreement, and the content comes from them.
   This covers every Role and the general Knowledge Base. It holds also when the user has stated or agreed to the content elsewhere.

   Only a Meeting Agent writes the content, after its Meeting has closed. This consolidation is mandatory when qualifying content exists.
   When no applicable scoped Knowledge Base exists, create one under [Section 4.9](#4-scoped-knowledge-base).

   Content for a Knowledge Base or a Guideline can arise outside a Meeting. The Agent keeps it for a Meeting:

   - **Job, also after it has closed.** What the user said enters the Section "Decision Changes" of the Job Record under [Execution Lifecycle Section 5.9](04-execution-lifecycle.md#5-job-record).
   - **Meeting Agent, after the close or between Meetings.** It enters Future Topics, with its User's words or their source.
   - **Execution Agent, on a matter of no Job.** The Agent tells the user which Meeting Agent it concerns and that a Meeting there decides it.
   - **Managing Agent.** The Agent tells the user which Meeting Agent it concerns. On the user's order, it brings to that session what the user said or agreed to.

   When the user asks for it at once, the Agent says that it enters through a Meeting. It handles the content in this way.

   Experience contribution follows [Records, Messaging and Experiences Section 3](05-records-messaging-and-experiences.md#3-experience-learning).

8. **Post-closure maintenance.** Consolidation is routine post-closure maintenance rather than a pre-Minutes Post-Meeting Action.
   Save and verify its result independently.
   It must not reopen or modify immutable Minutes.

9. **Knowledge Base folder.** Every Knowledge Base resides in the Knowledge Base folder under the System Root.
   The folder holds:

   - One 00 Operating Guide for the whole folder, with two Chapters:
     1. Operating Guide: the format, the writing and the Local QA criteria of every Knowledge Base.
     2. Index: one line per Knowledge Base. Its three columns are Name, Location and Description.
        The Index tells an Agent or a person which Knowledge Bases exist and what each covers.

     Rationale: the Operating Guide and the Index rarely change. One file lets an Agent read them once.
   - A general Knowledge Base for which every Identity can propose Experience.
     It holds cross-Identity Experiences that improve the System.
     An Experience enters it only when the user has agreed that the work follows it from then on.
     Each Experience must help the user and other Identities, not one project only.
   - Every scoped Knowledge Base.

   When the folder holds a 00 Index and no 00 Operating Guide, the Agent renames it to 00 Operating Guide.
   It replaces the Operating Guide Chapter with the template's Chapter.
   It renames the Knowledge Bases Chapter to Index.
   It tells the user about the rename in one line.

10. **Knowledge Base discovery.** Discovery uses three levels. Read each level only when needed:

    1. The Knowledge Bases Chapter of Identity Context under [Section 3.9](#3-identity-context).
    2. The Index Chapter of the Knowledge Base folder 00 Operating Guide.
    3. The contents list of each Knowledge Base.

    Agents read Knowledge Bases on demand. A relevant topic, a circumstance or a user request decides when.
    Agents reuse content already loaded in the Conversation. They read it again only when it is not enough or the user asks.
    The Agent judges by itself when to check that a Knowledge Base in use is still current.
    Before an Agent writes a Knowledge Base, it reads the current version. Several Identities write Knowledge Bases.

11. **Knowledge Base format.** A Knowledge Base has a free format.
    Its headings must be numbered and use heading levels.
    A Knowledge Base holds only its Contents Chapter and its content.
    The next consolidation of a Knowledge Base removes an Operating Guide Chapter that it still holds.
    It first moves each valid point that only this Chapter holds to the Chapter that owns its meaning.
    The folder 00 Operating Guide keeps the six template items for every Knowledge Base.
    The Index Description states the Scope of each Knowledge Base.

    A Knowledge Base never holds these items:

    - Deliverable copy.
    - Deliverable production guidance.
    - Task assignments.
    - Job or Meeting status.
    - Agent instructions.
    - History or correction wording.
    - A chapter of Minutes links.

    Each fact appears in one place. Each source reference sits inside its paragraph.
    A general Knowledge Base Experience states a project-neutral lesson. The project name stays in its Source reference.

12. **Deliverable Guideline.** Every Deliverable must have a Deliverable Guideline, whatever its Workflow.
    It holds the complete current guidance for that Deliverable.
    It tells the executing Agent what to produce and why each guidance point exists.
    The executing Agent is an Execution Identity or a Meeting Agent that makes the Deliverable in a Meeting.

    Apply these rules:

    1. Every Knowledge Base rule in this Section applies to the Guideline. It has no separate rule set.
       The one exception is writing checking. The Guideline follows the Global Writing Rules without writing checking.
    2. It holds current truth only. Exclude historical and superseded content.
       A user's judgment under rule 8 is current truth as long as it guides the next result.
    3. Keep Rationale and Design Intent with each guidance point.
    4. It uses the Knowledge Base format under [Section 4.11](#4-scoped-knowledge-base). It holds its Contents and its guidance.
    5. Its content depends on the Deliverable. No Workflow fixes a Guideline content template.
    6. When a Meeting Agent executes the Deliverable, the Guideline may hold the Execution arrangement under [Meeting Lifecycle Section 2.6](03-meeting-lifecycle.md#2-discussion-and-outcomes).
    7. It holds the direction of each text it covers under [Meeting Lifecycle Section 2.8](03-meeting-lifecycle.md#2-discussion-and-outcomes).
    8. It holds the user's judgments on results of this kind of Deliverable that [Records, Messaging and Experiences Section 3.8](05-records-messaging-and-experiences.md#3-experience-learning) routes to it.
       Each one states what the user finds wrong or good, the user's reason and the User's words.
       Rationale: the challenger of this Deliverable and of each similar one uses them.

    Ownership and timing:

    1. The Meeting Agent that governs the Deliverable creates and maintains the Guideline.
    2. The Meeting that decides the Deliverable discusses the Guideline content. The Minutes then hold everything the Guideline needs.
       The Meeting Agent creates the Guideline after that Meeting closes, from the verified Closed Minutes.
    3. It consolidates the Guideline after every review Meeting, from the verified Closed Minutes. This includes the user's judgments under rule 8.
    4. Guideline consolidation runs beside scoped Knowledge Base consolidation.

    Arrangement and location are guidance, not a hard rule.
    The Meeting Agent proposes the arrangement for each Deliverable. The user confirms it.

    1. By default, one Deliverable has one Guideline.
       The Guideline is the first page of the Deliverable. Each following page holds one numbered draft.
       In a Google Docs Deliverable, Tab 1 is the Guideline and the following Tabs hold the drafts.
       In a folder, such as a GitHub repository, `00-Guideline.md` comes first and the numbered drafts follow.
       In another storage place, such as local, the Guideline is a file beside the Deliverable.
    2. A Deliverable in System storage lives in the 05 Deliverables of the governing Meeting Agent's identity folder.
       The governing Meeting Agent writes the Guideline. The executing Identity writes the drafts.
       The form follows [System Storage Section 3.8](09-system-storage.md#3-google-drive-storage) and [Section 4.4](09-system-storage.md#4-github-storage).
    3. A Deliverable may need many Guidelines, such as a Book drafted Chapter by Chapter.
       One Guideline document may then hold them all. The Deliverable is a separate resource.
    4. The Guideline resides in the Deliverable's agreed storage place.
    5. The index registers the Deliverable only. The Guideline needs no separate index entry.

    The Handoff to the Execution Agent names the Guideline link and the latest Closed Minutes.
    The link is the Locator of the Guideline page.
    The Execution Agent produces the Deliverable from the Guideline and the relevant Knowledge Bases.
    In a Meeting Job, the Meeting Agent reads the Guideline link from the Meeting Record under [Meeting Lifecycle Section 6](03-meeting-lifecycle.md#6-meeting-job).

## 5. Identity folder, index and inbox

1. **Identity folder.** Each Identity has one identity folder. The folder holds these numbered resources:

   1. 00 Identity Context under [Section 3](#3-identity-context).
   2. 01 Index under [Section 5.2](#5-identity-folder-index-and-inbox).
   3. 02 Inbox under [Section 5.5](#5-identity-folder-index-and-inbox).

   A Meeting Agent folder also holds 03 Meeting Records and 04 Minutes.
   It holds 05 Deliverables for its Deliverables in System storage. 05 Deliverables is created with its first Deliverable.
   An Execution Agent folder also holds 03 Job Records.
   A Service Agent folder is the exception. It holds 00 Identity Context, 01 Index and 02 Job Records under [Service Lifecycle Section 1.2](08-service-lifecycle.md#1-role-and-setup).
   The Managing Agent folder is another exception. It holds 00 Identity Context and 01 Daily Records under [Managing Lifecycle Section 1.4](10-managing-lifecycle.md#1-role-and-setup).
   Each resource's form and names follow its template under [Section 6](#6-templates-and-operating-guides).
   Identity setup creates every resource with its Operating Guide under [System, Identity and Entry Section 1.11](02-system-identity-and-entry.md#1-identity-selection-and-governed-setup).

2. **Index file.** Each Identity has its own index file, separate from Identity Context.
   The index holds the key of each closed record, and shows where the record is. Closed records are closed Meetings and closed Job Records.
   Chapter order depends on the Role:

   - A Meeting Agent index holds Deliverables first, then Meetings.
   - An Execution Agent index holds Jobs only.

3. **Index keys and columns.** Each key uses a letter and a number, such as M-0003:

   - D for Deliverable.
   - M for Meeting.
   - J for Job.

   Keys carry no Identity key.
   Every Meeting has an M key, including a Meeting that makes a Deliverable.
   Each Chapter uses these template columns:

   - Deliverables: Key, Title, Type, Location, Condition, From.
   - Meetings: Key, Date, Topic, Meeting Record, Minutes, one-line Outcome.
     The Meeting Record cell and the Minutes cell each link their own page.
   - Jobs: Key, Date, Scope, Job Record location, From, one-line Outcome.

   A From cell names the sender Identity and its record key, linked to that record.
   In the Jobs Chapter, the From cell names the sending Meeting the same way.
   The From cell of a Meeting's own Deliverable names this Identity and the M key, linked to the Final Minutes.

   The index lists what exists. It is not a live tracker.
   Version history shows when a row changed.
   Each Identity may amend its columns through Minutes.

4. **Deliverable rows.** A Deliverable row records a package or set rather than every file.
   A new version leaves the index unchanged.
   Condition values are Draft, Stable, Frozen and Archived.

   Only the originating Meeting Agent registers a Deliverable from a Completion Notice.
   It registers the Deliverable in the Agenda item that holds the notice.
   A package made in a Meeting is registered at indexed closure under [Meeting Lifecycle Section 3.4](03-meeting-lifecycle.md#3-closing-and-handoff).

   Register a Deliverable package when it first appears.
   Changes inside an indexed package need no index change.
   The Agent judges when an index or Identity Context update is needed.

5. **Inbox.** One message is one row of the inbox table. Each row has five columns:

   1. Sent.
   2. From, which names the sender Identity.
   3. Type.
   4. Ref, which is the key in the sender's index. An Information row may leave Ref empty.
   5. Message.

   The receiver deletes the row after its matter has its place.
   Inbox Types are Work Request, Completion Notice and Information.
   A further Type is a customization added through System Rules.
   Inbox use follows [Records, Messaging and Experiences Section 2](05-records-messaging-and-experiences.md#2-messaging).

## 6. Templates and Operating Guides

1. **Operating Guide placement.** Every resource has an Operating Guide. Place it as follows:

   - The first Chapter of System Context, System Rules, Identity Context, the index and the inbox.
   - The first page of Meeting Records, Minutes, Job Records, Daily Records and a Service Agent index.
     In Google Drive, the first page is the first Tab. In GitHub, it is `00-Operating_Guide.md` in the folder.
   - The 00 Operating Guide of the Knowledge Base folder, which governs every Knowledge Base in the folder.
   - A 00 Operating Guide in the folder for any other resource.

   A Deliverable in 05 Deliverables starts with its Guideline, which guides the Deliverable.
   Each template's Names and Formatting items give a Google Drive form and a GitHub form.
   The Daily Records template gives only a GitHub form.

   Operating Guide content follows [Quality Section 1.10](06-quality.md#1-quality-checks).

2. **Standard templates.** The Plugin ships standard templates and Operating Guides.
   Agents adjust them with the user rather than inventing them.
   No template or created file may hold placeholder text.

3. **Decision layout.** The Formatting item of the Meeting Records, Minutes and Job Records templates sets the layout of Decisions and Learning Candidates.
   Each Decision and each Learning Candidate is one numbered item.
   Its details, User's words, Rationale and Design Intent sit below it as indented bullets.
   Each bullet aligns with the start of the item text.
   The indent is 3 spaces for items 1 to 9 and 4 spaces for items 10 to 99.
   Rationale: without the aligned indent, Markdown does not place the bullets under their item.

4. **Copies in a System.** A Plugin update replaces the templates and changes no copy in the System.
   A Calibration under [System, Identity and Entry Section 1.21](02-system-identity-and-entry.md#1-identity-selection-and-governed-setup) brings the copies up to date.
