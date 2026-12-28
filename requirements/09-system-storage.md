# System Storage

Return to the [Requirements Overview](README.md).

## 1. Storage choice and discovery

1. **One System storage.** A System has one System storage: Google Drive or GitHub.
   The choice applies to the whole System. Identities do not choose separately.
   Rationale: one storage keeps one source of truth for each resource.

2. **Authority.** System storage is the authority for governance, records, indexes and inbox messages.
   Every Lifecycle, flow and Workflow works the same way in both storages under [Requirements Overview Section 2.11](README.md#2-binding-non-functional-requirements).

3. **Entry.** The fast entry finds the System storage under [System, Identity and Entry Section 1.18](02-system-identity-and-entry.md#1-identity-selection-and-governed-setup).
   A GitHub entry reads `System_Rules.md` and `System_Context.md` directly from the repository.
   A Google Drive entry reads the Doc “System Rules” in the root folder. Its Storage Rules name the System storage.
   When the user does not know the storage, entry starts in the Google Drive folder named “AI with me”.

4. **System Rules as navigation.** In a Google Drive System, the System Rules Doc holds every active rule.
   In a GitHub System, the System Rules Doc states only that the storage is GitHub and names the repository.
   Every active rule of a GitHub System lives in the repository root file `System_Rules.md`.
   The Doc is a second copy of Chapter 1 and Storage Rules rules 1 and 2.
   When one of these parts changes in `System_Rules.md`, the Agent makes the same change directly in the Doc.

5. **Rename at entry.** When the folder holds a Doc named “Google System Rules” and none named “System Rules”, the entry renames it to “System Rules”.
   The Agent tells the user about the rename in one line.

6. **Google folder in a GitHub System.** The folder “AI with me” holds only two kinds of resources:

   1. The System Rules Doc.
   2. One folder per Agent Key. It has two uses:
      - Assets: binary files of the Identity, such as images, subtitle (.srt) files and SVG files. Google Drive is their authority. A Deliverable or record in the repository links to an asset by its Google Drive Locator.
      - A Google Doc review copy under [Section 4.9](#4-github-storage), when the user asks for one.

   An Agent Key folder is created when its Identity first holds assets or needs a Google Doc review copy.
   Identity creation happens wholly in the repository. Nothing is created in Google for it.
   Every other resource lives in the repository. Examples are System Context, Knowledge Bases and all records.

## 2. Storage operations and modules

1. **Storage modules.** The Plugin ships two storage modules as Skills: storage-google and storage-github.
   Each module implements the same fifteen storage operations, with one Section per operation.
   The entry Skill loads the module that Storage Rules rule 1 names. The module serves the whole Conversation.
   After a compaction, the Agent loads it again under [System, Identity and Entry Section 1.19](02-system-identity-and-entry.md#1-identity-selection-and-governed-setup).
   No module is loaded during the Bootstrap Meeting.

2. **Operations.** The storage operations are:

   | # | Operation |
   | --- | --- |
   | 1 | Access check |
   | 2 | Open System: 2.1 read System Context, 2.2 open workspace and state the working mode |
   | 3 | Read: 3.1 read a resource or a page, 3.2 check that a page in use is current |
   | 4 | Write a resource, a page, a row or a message |
   | 5 | Delete an inbox message, a run log page or a Service Job Record |
   | 6 | Find latest record and active state |
   | 7 | Open record: next key, entry record and claim |
   | 8 | Close record |
   | 9 | Sync, including SYNC ME |
   | 10 | Verify by readback |
   | 11 | Operating Guide and Locator |
   | 12 | Version history |
   | 13 | Review copy |
   | 14 | Workspace cleanup |
   | 15 | Create System |

   A future storage adds one module with these operations. The Lifecycles stay unchanged.

3. **Calls.** A Lifecycle or Workflow calls an operation by number and name, such as "Write the Meeting Record (storage operation 4)".
   It never refers to a module's Section.
   A Sub-agent Prompt that performs a storage step names the module and the operation in its Feed.

4. **Page.** "Page" is the storage-neutral word for one part of a record resource.
   In Google Drive, a page is a Tab. In GitHub, a page is a Markdown file in a record folder.
   Lifecycles and Workflows name resources and pages, never Tabs or files of System storage.

5. **Form and names.** Each resource's own Operating Guide states its form and its names.
   Each template's Names and Formatting items give a Google Drive form and a GitHub form.

6. **Operating Guide location.** Each storage module states where each resource's Operating Guide is found:

   - Google Drive: the Operating Guide Chapter of a Doc, or the first Tab of a Doc with Tabs.
   - GitHub: the Operating Guide Chapter of a single file, or `00-Operating_Guide.md` in a folder.

   Rationale: the Agent finds the Operating Guide first. It then knows the form of each page.

7. **Mechanics.** A storage module holds only the storage mechanics and the Operating Guide locations.
   Examples are Drive and Docs operations, `git pull`, `git push` and the Write rule.

## 3. Google Drive storage

1. **Agent workspace.** An Agent workspace is a file system the Agent can write to, in the cloud or on the user's device.
   At entry, the Agent judges by itself whether it has one. It may confirm by writing a file.
   With a workspace, the Agent must use it for its working records. This is Workspace mode.
   Without a workspace, the Agent writes every record directly to Google. This is Google mode.
   The Agent states the working mode to the user at entry, and the workspace path at Opening or record establishment.

2. **Workspace content.** Until close, the workspace holds these working records:

   - The Meeting Record.
   - The Job Record.
   - The Final Minutes draft.

   Every other resource stays in Google. After close, each later entry of a record is written in Google.
   Before close, Read and Verify use the workspace file for a working record. They use Google for every other resource, and for every record after close.
   Rationale: working records take the most writes, so the workspace removes most Google writes from the Conversation.

3. **Entry record.** At Opening or record establishment, the record's Tab is created in Google first.
   It holds only the Meeting Information or the Job metadata.
   The working file is then created in the workspace.

4. **Sync timing.** A sync is required at Meeting close and at Job completion.
   Between them, the Agent judges by itself when to sync.
   Reasons include long content, the container lifetime and a risk of disposal.
   No fixed trigger applies, such as each Agenda item.
   Rationale: a fixed trigger would sync every time and remove the value of the workspace.

5. **Sync performer and check.** When the Agent can use a Sub-agent, a Sub-agent performs the sync with the cheapest model available.
   Otherwise the Agent performs the sync itself.
   The performer of every sync does a readback in Google. The readback checks the content first, then the heading styles.

   After the Sub-agent's readback at the completion sync, the Agent does its own readback and confirms the result.
   An interim sync needs only the Sub-agent's readback.
   Rationale: after the completion sync, all further work uses the Google record. A second readback in between costs time and tokens.

6. **Writing checking version.** In Workspace mode, writing checking runs on the workspace version before the sync.
   In Google mode, the final version is written to Google first. The checking then runs on the Google version.

7. **Cleanup.** After the completion sync and the Agent's own readback, cleanup deletes the whole Meeting or Job folder.
   This includes the working record file, renders, repository working copies and every other working file.
   Cleanup removes local files only. Every Google record stays unchanged.

8. **Deliverables in System storage.** A Meeting Agent identity folder holds a 05 Deliverables folder.
   Each Deliverable in it is one Doc. Tab 1 is its Guideline and the following Tabs hold its drafts.
   It has no separate Operating Guide Doc.

## 4. GitHub storage

1. **Repository and branch.** The System storage is one private repository on the branch `main`.
   Storage Rules name the repository. Every resource is Markdown with pipe tables.
   Every Agent commits straight to `main`, without branches or pull requests.
   Rationale: records are not code to review or merge. A branch would be a second place where the truth could live.

2. **Layout.** A Google resource without Tabs is one Markdown file. A Google resource with Tabs is a folder, and each page is one file.

   - The root holds `System_Rules.md`, `System_Context.md` and `Knowledge_Bases/`.
   - Each identity folder is named by its Agent Key.
   - Meeting Records, Minutes and Job Records are folders. Each Meeting or Job is one page in them.
   - The Service Agent index is a folder. Each run log page is one file.
   - The Daily Records of the Managing Agent are a folder. Each day is one page.
   - The inbox is one file, `02-Inbox.md`, with one pipe table of the five inbox columns. One message is one row.
   - Every folder holds at least one file, because git keeps no empty folder.

3. **Names.** A number prefix ends with a dash, such as `00-`, `01-` and `02-`.
   Words inside one part are joined with an underscore.
   The parts of a page name are separated by a dash, such as `2026-10-27-Plugin_Branch_Comparison-M-0257.md`.
   Rationale: dashes already appear in names, so underscores keep the words of one part apart.

4. **Deliverables in System storage.** A Deliverable in System storage lives at `<agent-key>/05-Deliverables/<Deliverable_Name>/` of the governing Meeting Agent.
   `00-Guideline.md` comes first. Each draft follows with a number prefix, such as `01-Draft.md` and `02-Draft_GPT.md`.
   The number prefix is fixed. The rest of a draft name is free.
   Rationale: the fixed number makes each draft easy to find. The free name can show the model or the approach.

5. **Clone.** Each Identity works in its own clone at `<agent-key>/_hub/` in the workspace root.
   [Environments and Acceptance Section 2.9](07-environments-and-acceptance.md#2-hybrid-local-working-and-deliverable-storage) sets the root.
   The clone is a partial clone with `--filter=blob:none` and a sparse checkout.
   The checkout holds the Identity's own folder, `System_Rules.md`, `System_Context.md` and `Knowledge_Bases/`.
   Another folder is added when a Read or a Write needs it. Earlier versions are downloaded only when they are needed.
   Each Meeting or Job working folder sits beside the clone. Its files are never committed.
   Rationale: the Agent fetches only what it uses, so a growing repository does not slow it.

6. **Commit identity.** Each Agent commits with `user.name` set to its Agent Key.
   It sets `user.email` to `<agent-key>@ai-with-me.local`. This address receives no mail. It marks which Identity made each commit.
   The commit message has the form `<agent-key>: <record key> <what>`.
   Only the Parent commits. Sub-agents write working files only.
   Rationale: `git log` is the version history, so each commit shows its Identity and its change.

7. **Write rule.** Every change to every file follows one Write rule:

   1. Pull and read the item.
   2. Make the change.
   3. Commit and push.
   4. When the push is rejected and `main` did not change the item, rebase and push.
   5. When the push is rejected and `main` changed the item, reset, read the item again and redo the change.

   Git never auto-merges two changes to the same file.
   One Write is one change, one commit and one push. The closing commit and the Create System commit are the only Writes that cover several items.
   In the middle of an Agenda item, the Meeting Record is committed before any other Write.
   An Agent without a clone applies the same idea through the GitHub API or a connector in its own way.

8. **Active records and keys.** A Meeting is active while `04-Minutes/` holds no page with its M key.
   The Final Minutes page enters `04-Minutes/` only in the closing commit. Until then, it is drafted in the working folder.
   After verified closure, the Final Minutes page stays unchanged. A Meeting Record or a Job Record takes the later entries that its Lifecycle names.
   A Job is active until its Job Record holds its Completion time.
   Keys stay per Identity. The next key is the highest key in the 01 Index and the record page names, plus one.
   A key is claimed when its entry page is on `main`.
   When the entry-page push is rejected and `origin/main` already holds a page with that key, a Meeting or a Job meets an active record.
   A Service Job takes the next key.
   The key of a Daily Record is the date on which its day started. When its page exists, the Managing Agent continues it.
   It has no closed state.
   The pages of several Identities are listed and read from `origin/main`, without adding their folders to the checkout.
   The commit history gives the time of the last change of a page.

9. **Review copy.** A text draft shown to the user is saved and pushed in its agreed place first. That draft is the authority.
   The Agent gives the user the GitHub permalink of the file at the pushed commit: `https://github.com/<owner>/<repo>/blob/<commit hash>/<path>`.
   The user opens the link to review the file. The user gives changes in the Conversation.
   The Agent applies each agreed change to the draft in its agreed place and pushes it.
   After the push, the Agent gives the user the new permalink.
   A Deliverable in another GitHub repository is reviewed by its permalink in the same way.
   Rationale: the permalink locks the version that the Agent pushed.

   The Agent makes a Google Doc review copy in `AI with me/<agent-key>/` only when the user asks for one.
   How the user reviews the copy, and whether the Agent reads Doc edits back, is agreed with the user at the time.
   Every agreed change reaches the draft in its agreed place. A record never cites a Google Doc review copy.
   After the agreed changes are committed and pushed, the Agent moves the review Doc to the Google Drive trash.
   Assets are originals. They stay in the Agent Key folder.

10. **Sync and Verify.** Every Write is pushed, so every save is also a sync.
    SYNC ME confirms that the clone is clean and that nothing is unpushed.
    Verify fetches `origin/main` and confirms that the item there equals the local file. The Agent then reads the item.

11. **Currency check.** Several Identities write common files, such as System Context and Knowledge Bases.
    The Agent judges by itself when to check that a Knowledge Base in use is still current. A `git fetch` is enough for the check.
    Before the Agent writes a common file, it always pulls first.
    Rationale: reading an outdated version is rare. Writing from an outdated version would overwrite another Identity's change.

12. **Cleanup.** Cleanup mainly removes the files generated in the working folder, such as media renders.
    The clone stays for the next Conversation.
    Rationale: generated working files take space. Their valuable content is already in the records and Deliverables.

13. **Access.** A GitHub System needs git and the gh CLI, or a GitHub connector, and push access to `main`.
    The Agent checks Google access only when an asset, a Google Doc review copy or the System Rules Doc is needed.
    A clone needs a writable file system that lasts for the Conversation, such as a cloud session or a scheduled-run container.
    An Agent without a clone writes through the GitHub API or a connector under [Section 4.7](#4-github-storage).
