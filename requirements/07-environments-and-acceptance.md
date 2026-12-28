# Environments and Acceptance

Return to the [Requirements Overview](README.md).

## 1. Environments, result return, and governed changes

1. **Execution environments.** The architecture must support authorized work through:

   - ChatGPT.
   - Local environments.
   - Future independent machines.

   Execution surfaces may use their own Working Documents and assets. Plugin packaging alone does not establish native operation on every host.

2. **Connectors.** Every participating environment must have the access that the System's storage module states under [System Storage Section 2](09-system-storage.md#2-storage-operations-and-modules).
   Host-specific integrations and System Rules select the actual connector.
   Local integration selections remain environment-specific.
   Local Agents use the inbox under [Records, Messaging and Experiences Section 2](05-records-messaging-and-experiences.md#2-messaging). The AI must assess required setup and permissions according to its actual environment.

3. **Governance continuity.** Local and remote work must preserve:

   - Authoritative decisions in System storage.
   - Approved Scope.
   - The Plan.
   - Agent boundaries.
   - Required approvals.

   Local files do not establish independent governance authority.

4. **Result return.** Return the following to the owning workflow in System storage:

   - Required Job Record details.
   - Actual status.
   - Results.
   - Necessary evidence.
   - Deliverable references.

   Local work returns to System storage under [Section 2](#2-hybrid-local-working-and-deliverable-storage).
   Verify required updates before claiming completion.
   Record index rows use accessible, verified Locators.
   Deliverable index rows identify the agreed storage place under [Section 2.6](#2-hybrid-local-working-and-deliverable-storage).
   Full workspace copies and every intermediate asset are not automatically required.
   Their valuable content returns through the Job Record under [Execution Lifecycle Section 5.8](04-execution-lifecycle.md#5-job-record).

5. **Access limitations.** Report unavailable authoritative access or uncompleted required updates accurately. Discuss permitted setup or assistance with the user.
   Access restoration is left to AI judgment under [Requirements Overview Section 2.4](README.md#2-binding-non-functional-requirements).

6. **Governed implementation.** System and Scope changes must follow:

   - Their authorized owner.
   - Source authority.
   - Scope confirmation.
   - The saved Proposal.
   - Execution approval.

   Synchronization must preserve:

   - Current governing decisions.
   - Approved customization.
   - Active work.
   - Records.
   - Valid pending requests.

   Verify affected resources and outcomes independently.

## 2. Hybrid local working and Deliverable storage

1. **Hybrid local working.** Agents may run Meetings, Jobs and development locally.
   System storage remains the authority.

2. **Local System Rules.** Local System Rules reside in the Local System Rules Chapter of System Rules.
   Local System Rules must govern:

   - The local folder and its arrangement.
   - Local file formats.
   - Naming.
   - Directories and working paths.
   - Local Record creation.
   - Local Deliverable creation.
   - When and how work returns to System storage.

3. **Local folder arrangement.** The local root holds one folder per Identity, named by its Agent Key.
   Each Identity folder holds one folder per Meeting or Job.
   Each Meeting or Job folder is named like its record page under [Foundation Section 2.4](01-foundation.md#2-governance-resources-and-dependencies).
   In a GitHub System, each Identity folder also holds the clone `_hub/` under [System Storage Section 4.5](09-system-storage.md#4-github-storage).

4. **System storage resources.** These resources always stay in System storage:

   - System Context.
   - Identity Context.
   - The index.
   - The inbox.

5. **Record return.** Records reach System storage at these points, with storage operation 8:

   1. The Meeting Record and Final Minutes at Meeting close.
   2. The Job Record at Job completion.

   Work after the close is then recorded in System storage directly.
   [Meeting Lifecycle Section 3.3](03-meeting-lifecycle.md#3-closing-and-handoff) and [Execution Lifecycle Section 3.1](04-execution-lifecycle.md#3-completion-and-communication) name the place in each record.

6. **Deliverable storage.** A Deliverable is stored where it fits, such as System storage, Google Drive, GitHub or GitLab.
   A Deliverable in System storage lives in the 05 Deliverables of the governing Meeting Agent under [Foundation Section 4.12](01-foundation.md#4-scoped-knowledge-base).
   The index Location identifies that place.
   The Meeting agrees each Deliverable's storage place with the user.
   The Meeting records that place in the Final Minutes.
   The Execution Plan lists it.

7. **Missing storage place.** When no storage place is recorded, the Execution Agent asks the user at Scope confirmation.

8. **Indexing and announcement.** Nothing is indexed or announced until both conditions are met:

   1. Its record is in System storage.
   2. Its Deliverable is in the agreed place.

9. **Agent workspace.** An Agent workspace is a file system the Agent can write to, in the cloud or on the user's device.
   At entry, the Agent opens it with storage operation 2.2 and states the working mode to the user.
   The default workspace root is `~/ai-with-me/`, with one folder per Identity named by its Agent Key.
   Local System Rules may set another root under Section 2.2.
   When the root is not writable, the Agent chooses another persistent path and states it.
   A temporary folder, such as `/tmp` or a session scratch folder, is never a workspace.
   Rationale: the host may delete a temporary folder at any time, and the working records with it.

10. **Working files.** A Meeting or Job working folder may hold temporary working files.
    Examples are research, Sub-agent reports, Feed copies, renders and repository working copies.
    Their valuable content returns through the Job Record under [Execution Lifecycle Section 5.8](04-execution-lifecycle.md#5-job-record).
    In a Meeting Job, it returns through the Meeting Record under [Meeting Lifecycle Section 6.2](03-meeting-lifecycle.md#6-meeting-job).
    The storage module states where each record and the Final Minutes draft are written.
    Google Drive storage follows [System Storage Section 3.2](09-system-storage.md#3-google-drive-storage). GitHub storage writes records in place in the clone.

11. **Entry record.** At Opening or record establishment, the record is opened with storage operation 7.
    The entry record holds only the Meeting Information or the Job metadata.
    Google Drive storage follows [System Storage Section 3.3](09-system-storage.md#3-google-drive-storage). GitHub storage follows [System Storage Section 4.8](09-system-storage.md#4-github-storage).

12. **Saving.** Each save is a Write with storage operation 4.
    Google Drive sync timing follows [System Storage Section 3.4](09-system-storage.md#3-google-drive-storage).
    In GitHub storage, every Write is pushed.

13. **Manual sync.** SYNC ME is the user's signal for a manual sync with storage operation 9. The bare word sync is not a command.

14. **Close and Verify.** At Meeting close and at Job completion, the record is closed with storage operation 8.
    It is then verified with storage operation 10.
    Google Drive storage follows [System Storage Section 3.5](09-system-storage.md#3-google-drive-storage). GitHub storage follows [System Storage Section 4.10](09-system-storage.md#4-github-storage).
    The Agent handles a sync failure itself.

15. **Active record from another Conversation.** Active Meetings and active Jobs follow [Meeting Lifecycle Section 1.2](03-meeting-lifecycle.md#1-initialization-and-preparation) and [Execution Lifecycle Section 1.3](04-execution-lifecycle.md#1-stages-and-intake).
    An active record may hold only its entry record.
    The Agent then asks the user softly whether the work runs in another Conversation.

    The user continues here, returns to that Conversation, or chooses to restart or continue from what System storage holds.
    This step is a user choice, not failure handling.

16. **Cleanup.** The Agent cleans the working folder of a Meeting or a Job after its record is closed and verified.
    A Meeting or a Job first finishes its consolidation work after the close.
    Cleanup runs only when each Deliverable is in its agreed place.

    Before deleting renders or other candidates shown to the user, the Agent asks the user which to keep. Each kept item is stored as a Deliverable in its agreed place.
    Content shown at a Meeting Job pause point needs no keep question.
    A Service Agent run keeps only the Deliverables that its Service Guideline names.

    Cleanup runs with storage operation 14. Google Drive storage follows [System Storage Section 3.7](09-system-storage.md#3-google-drive-storage). GitHub storage follows [System Storage Section 4.12](09-system-storage.md#4-github-storage).
    Cleanup leaves every record in System storage unchanged.
    When the host blocks deletion, the Agent reports the remaining folder to the user.
    Rationale: at this step, the valuable content is in System storage and each Deliverable is in its agreed place. Nobody reads or reuses the local working files.

## 3. Baseline acceptance

1. **Foundation acceptance.** The initial foundation must provide:

   - A usable Repository entry.
   - A concise README.
   - Consolidated Requirements.
   - Durable source traceability.

   Verify:

   - Confirmed meaning.
   - Current coverage.
   - Authority.
   - Readability.
   - Approved Scope.
   - Actual saved outputs.

   Apply artifact-specific checks for:

   - Content.
   - Writing.
   - Formatting.

2. **Plugin work.** Plugin development must follow the Requirements baseline under an authorized development Job.
