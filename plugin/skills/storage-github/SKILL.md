---
name: storage-github
description: The AI with ME storage module for a System whose storage is a GitHub repository. Implements the fifteen storage operations with git and the gh CLI. Covers the partial clone, the Write rule, active records and key claims, Verify against origin/main, and assets and review copies in Google Drive. Covers review by GitHub permalink. Load it at entry when the Storage Rules of System Rules name GitHub as the System storage.
compatibility: Requires git and the gh CLI with a writable file system, or a GitHub connector. Also requires Google Drive and Google Docs for assets and for a Google Doc review copy that the user asks for. The Plugin does not ship the connectors.
---

# Storage module: GitHub

The [ai-with-me](../ai-with-me/SKILL.md) Skill loads this module when Storage Rules rule 1 of System Rules names GitHub.
The module serves the whole Conversation. After a compaction, load it again under Section 5.3 of that Skill.
Every Lifecycle and Workflow calls the operations below by number and name.
Each Section number is the number of its operation.

The System storage is the repository that the entry finds. Storage Rules rule 2 names it. Every Agent works on the branch `main`.
The repository holds every System resource as Markdown: System Rules, System Context, Knowledge Bases, identity folders, records and Deliverables in System storage.
The repository root file `System_Rules.md` holds every active rule.

The Google Drive folder “AI with me” holds only two kinds of resources:

1. The Doc “System Rules”. It states that the System storage is GitHub and names the repository.
2. One folder per Agent Key. It has two uses:
   - Assets under Section 11.2 item 4. An asset is a binary file of the Identity, such as an image, a subtitle (.srt) file or an SVG. Google Drive is its authority.
   - A Google Doc review copy under Section 13, when the user asks for one. The draft in the repository is its authority.

   The Agent creates the folder when the Identity first holds assets or needs a Google Doc review copy.

A page is one Markdown file inside a record folder, such as one Meeting in `03-Meeting_Records/`.
A resource without pages is one Markdown file.

## 1. Access check

1. **Google.** Check Google access only when an asset, a Google Doc review copy or the Doc “System Rules” is needed.
   Then confirm a real read of the folder “AI with me”. A review copy also needs Doc creation in the Agent Key folder.
2. **Read.** Run `git ls-remote <repository URL>`, or read `System_Context.md` through a connector.
3. **Write.** `gh api repos/<owner>/<repo> --jq .permissions.push` returns `true`, or the first push succeeds.
4. **Tools.** Use git with the gh CLI. Run `gh auth login`, or use a `GH_TOKEN` from the host. Then run `gh auth setup-git`.
5. **File system.** A clone needs a writable file system that lasts for the Conversation.
   A cloud session or a scheduled-run container qualifies, because every Write is pushed.
   An Agent without one writes under Section 4.4.

## 2. Open System

### 2.1 Read System Context

Read `System_Rules.md` and `System_Context.md` before the clone exists.
Read each one as a raw file through `gh api repos/<owner>/<repo>/contents/<path> -H "Accept: application/vnd.github.raw"` or a connector.

### 2.2 Open workspace

Open the workspace after the user selects an Identity.

1. **Path.** The clone is `<agent-key>/_hub/` in the workspace root. It is this Identity's own clone.
   The [ai-with-me](../ai-with-me/SKILL.md) Skill Section 8.1 sets the root. The paths in this Section show the default root.
   No two Agents share a clone.
2. **First entry on a device.** Make a partial clone with a sparse checkout:

   ```
   gh repo clone <owner>/<repo> ~/ai-with-me/<agent-key>/_hub -- --filter=blob:none --sparse
   git -C ~/ai-with-me/<agent-key>/_hub sparse-checkout set <agent-key> Knowledge_Bases
   ```

   The checkout then holds the root files `System_Rules.md` and `System_Context.md`.
   It also holds this Identity's folder and `Knowledge_Bases/`.
3. **Commit identity.** Set the commit identity of this Identity in the clone:

   ```
   git config user.name "<agent-key>"
   git config user.email "<agent-key>@ai-with-me.local"
   git config pull.rebase true
   git config rebase.autoStash true
   ```

   The email address marks which Identity made each commit. It receives no mail.
4. **Later entries.** Run `git pull` in the clone.
5. **Host clone.** When the host attaches a clone of the repository that can push to `main`, use it in place.
   Set the commit identity in it.
6. **Working folders.** Each Meeting or Job has one working folder beside the clone, named like its record page.
   An example is `~/ai-with-me/general-meeting/2026-10-27-Plugin_Branch_Comparison-M-0257/`.
   It holds research, Sub-agent reports, renders, the Final Minutes draft and clones of other repositories.
   It is outside the clone, so its files are never committed.
7. State the working mode to the user in one line: GitHub mode, with the clone path.

## 3. Read

### 3.1 Read a resource or a page

1. Run `git pull`. Then read the file in the clone.
2. Before the clone exists, read the raw file under Section 2.1.
3. To read a folder outside the sparse checkout, add it first: `git sparse-checkout add <folder>`.
   Examples are another Identity's folder and its records.
4. A resource in another repository is cloned into the working folder of the Meeting or Job.

### 3.2 Check that a page in use is current

1. Run `git fetch`.
2. Run `git diff --quiet HEAD origin/main -- <path>`.
3. When the page changed on `origin/main`, run `git pull` and read it again.

## 4. Write

### 4.1 The Write rule

Every change to every file follows this rule:

```
Write(item):
  1. git pull
  2. base = HEAD; read the item                (a new item has no content)
  3. make the change                           (long work, such as a consolidation with its checking, happens here)
  4. git add <item>; git commit; git push      → accepted → done
  5. rejected → git fetch
       git diff --quiet <base> origin/main -- <item>
         unchanged → git rebase origin/main → git push   (rejected again → step 5)
         changed   → git reset --hard origin/main → step 2: redo the change on the new version
```

1. **Pull first.** Every Write starts with a pull.
   This matters most for a file that several Identities write.
   Examples are `System_Context.md`, a Knowledge Base and another Identity's `02-Inbox.md`.
2. **Sparse checkout.** Before a Write to a path outside the sparse checkout, add its top folder: `git sparse-checkout add <folder>`.
   Examples are another Identity's `02-Inbox.md`, a new identity folder and a Service Agent folder.
3. **One Write at a time.** Before a Write starts, the clone holds no other uncommitted change.
   In the middle of an Agenda item, commit the Meeting Record first. Then start any other Write.
   A reset therefore drops only the current Write's commit.
4. **One commit for the close.** One Write covers several items only at Close record under Section 8 and at Create System under Section 15.
5. **No auto-merge of one file.** Git never merges two changes to the same file.
   Content that changed underneath is read again. The change is redone and checked again.
6. **New files.** A new page or folder has a unique name, so it takes the unchanged branch.
   The key check in Section 7 item 3 is the one exception.
7. **Writing checking.** Run writing checking on the final version before its Write.
   The Final Minutes draft is checked in the working folder.

### 4.2 Commits

1. One Write is one change, one commit and one push. Every save is therefore also a sync.
2. The commit message has the form `<agent-key>: <record key> <what>`.
   An example is `general-meeting: M-0257 close`.
   Rationale: `git log` is the version history, so each message states what changed.
3. Only the Parent commits. Sub-agents write working files only.
4. Every Agent commits straight to `main`. There are no branches and no pull requests.
   Rationale: records are not code to review or merge. A branch would be a second place where the truth could live.
5. A Deliverable in another repository follows that repository's own branch rules.

### 4.3 Where each Write lands

1. Records are written in place in the clone. The clone is the workspace for records.
2. The Final Minutes draft is written in the working folder until Close record.
3. Every other working file stays in the working folder.
4. The Doc “System Rules” in Google Drive is a second copy of Chapter 1 and Storage Rules rules 1 and 2.
   When one of these parts changes in `System_Rules.md`, make the same change directly in the Doc.

### 4.4 Without a clone

An Agent without a clone writes through the GitHub API or a connector. It applies the same idea in its own way.
It reads the file and its `sha`, then writes with that `sha`.
When the `sha` is stale, it reads the file again and redoes the change.

## 5. Delete

1. **Inbox message.** Remove the message's row from `02-Inbox.md`. Write the file under Section 4.
   Only the receiver deletes.
2. **Run log page or Service Job Record.** Remove the file with `git rm`. Commit and push it under Section 4.

## 6. Find latest record and active state

1. Run `git pull` first.
2. **Key.** A key is the trailing letter and number before `.md`, such as `M-0257`. Compare keys by number.
3. **Meeting.** In `03-Meeting_Records/`, take the page with the highest M key.
   When `04-Minutes/` holds a page with that key, the Meeting is closed. Otherwise it is active.
4. **Job.** In the Job Records folder, take the page with the highest J or S key.
   When its Chapter 1 holds the Completion time, the Job is closed. Otherwise it is active.
5. An active record that holds only the Meeting Information or the Job metadata is an entry record only.
6. **Daily Record.** In `01-Daily_Records/`, take the page with the latest date. It has no closed state.
7. **Several Identities.** List the pages of every Identity at once, without adding their folders to the checkout:
   `git -c core.quotepath=off ls-tree -r --name-only origin/main`.
   Read one page with `git show origin/main:<path>`.
   Find the time of its last change with `git log -1 --format=%ci origin/main -- <path>`.

The Final Minutes page enters `04-Minutes/` only in the closing commit under Section 8.

## 7. Open record

1. **Next key.** Keys are per Identity. The next key is the highest key in the 01 Index and in the record folder's page names, plus one.
   D keys come from the 01 Index only.
   The key of a Daily Record is its date in the user's local time. Its entry page holds only the Day Information.
2. **Claim.** Write the entry page under Section 4. The entry page holds only the Meeting Information or the Job metadata.
   The key is claimed when the entry page is on `main`.
3. **Same Identity in two Conversations.** When the entry-page push is rejected, run `git fetch` before rebasing.
   Then run `git ls-tree --name-only origin/main <record folder>/`.
   When a page with the claimed key is already there:
   - Meeting or Job: an active record exists. The active-record step of the Lifecycle applies.
   - Service Job: take the next key, rename the page and push.
   - Daily Record: continue the existing page.
4. Different Identities never compete for a key, because keys are per Identity.
5. State the entry page path to the user. Skip the statement in a Service Agent run.

## 8. Close record

1. **Meeting.** One Write holds two items:
   - The Final Minutes page, moved from the working folder into `04-Minutes/`.
   - The Meeting Record with Status Closed and the Closing Time.
2. **Job.** One Write holds the Completion Report, the QA evidence and the Completion time.
3. Verify the closing commit under Section 10.
4. After verified closure, the Final Minutes page stays unchanged.
   A Meeting Record or a Job Record takes the later entries that its Lifecycle names. Each entry is one Write under Section 4.

## 9. Sync

1. Every Write is pushed, so every save is also a sync.
2. **SYNC ME.** Confirm that the clone is clean and pushed:
   - `git status --porcelain` prints nothing.
   - `git log origin/main..HEAD` prints nothing.

## 10. Verify

1. Run `git fetch`.
2. Run `git diff --quiet origin/main -- <path>`. The file on `origin/main` must equal the local file.
3. Read the file for its content first, then its heading levels.

## 11. Operating Guide and Locator

### 11.1 Where each Operating Guide is

Read a resource's Operating Guide before you write the resource. It states the form and the names.

| Resource | Path | Operating Guide |
| --- | --- | --- |
| System Rules | `System_Rules.md` | Chapter 1 of the file |
| System Context | `System_Context.md` | Chapter 1 of the file |
| Knowledge Base folder and every Knowledge Base | `Knowledge_Bases/` | `Knowledge_Bases/00-Operating_Guide.md` |
| Identity Context | `<agent-key>/00-Identity_Context.md` | Chapter 1 of the file |
| Meeting or Execution index | `<agent-key>/01-Index.md` | Chapter 1 of the file |
| Inbox | `<agent-key>/02-Inbox.md` | Chapter 1 of the file |
| Meeting Records | `<agent-key>/03-Meeting_Records/` | `00-Operating_Guide.md` in the folder |
| Minutes | `<agent-key>/04-Minutes/` | `00-Operating_Guide.md` in the folder |
| Job Records of an Execution Agent | `<agent-key>/03-Job_Records/` | `00-Operating_Guide.md` in the folder |
| Service Agent run log | `<agent-key>/01-Index/` | `00-Operating_Guide.md` in the folder |
| Job Records of a Service Agent | `<agent-key>/02-Job_Records/` | `00-Operating_Guide.md` in the folder |
| Daily Records of the Managing Agent | `<agent-key>/01-Daily_Records/` | `00-Operating_Guide.md` in the folder |
| A Deliverable in System storage | `<agent-key>/05-Deliverables/<Deliverable_Name>/` | `00-Guideline.md`, the Deliverable Guideline |

1. A single file holds its Operating Guide in its Operating Guide Chapter.
2. A folder holds its Operating Guide in `00-Operating_Guide.md`.
3. Every folder holds at least one file, because git keeps no empty folder.
   `05-Deliverables/` is therefore created with its first Deliverable.

### 11.2 Locator

1. **In the System repository.** A Locator is the path with a leading `/`.
   An example is `[M-0257](/general-meeting/04-Minutes/2026-10-27-Plugin_Branch_Comparison-M-0257.md)`.
   GitHub renders this path from the repository root. The Agent uses the same path in its clone.
2. **A place inside a file.** Add the heading anchor to the path.
3. **Outside the System repository.** Use the full GitHub URL on the named branch.
4. **An asset in Google Drive.** The Locator is the Google Drive link of the file in the Agent Key folder.
   A Deliverable or record in the repository links to the asset by this Locator.

## 12. Version history

1. Version history is `git log -- <path>`.
2. The partial clone downloads an earlier version only when it is shown, such as with `git show <commit>:<path>`.

## 13. Review copy

Run this operation wherever a Lifecycle or Workflow shows a text draft to the user.

1. Save the draft in its agreed place and push it. The draft in its agreed place is the authority.
2. Give the user the GitHub permalink of the file at the pushed commit:

   ```
   https://github.com/<owner>/<repo>/blob/<commit hash>/<path>
   ```

   Rationale: the permalink locks the version that the Agent pushed.
3. The user opens the link to review the file. The user gives changes in the Conversation.
4. Apply each agreed change to the draft in its agreed place. Push it and record it as the Lifecycle states.
5. After the push, give the user the new permalink.
6. A Deliverable in another GitHub repository is reviewed by its permalink in the same way.
7. **Google Doc review copy.** Make a Google Doc review copy only when the user asks for one.
   1. When the folder “AI with me” has no folder for this Agent Key, create it.
   2. Create a Google Doc in `AI with me/<agent-key>/`.
      - Name: `<record name> — <Deliverable> — <draft>`.
      - First line: `Review copy. Authority: <Locator>, commit <short hash>.`
      - Body: the draft, converted from Markdown.
   3. Give the user the link.
   4. The user reviews in the way agreed at the time: instructions in the Conversation, comments, or edits in the Doc.
      Whether the Agent reads Doc edits back is agreed with the user at that time.
   5. Apply each agreed change to the draft under item 4.
   6. A record never cites a Google Doc review copy.
   7. After the agreed changes of the review are committed and pushed, move the Doc to the Google Drive trash.
8. A Deliverable in Google Drive is reviewed in place. A non-text Deliverable is reviewed in its own form.

## 14. Workspace cleanup

1. Clean after Close record and its Verify, when each Deliverable is in its agreed place.
2. Delete the working folder of the Meeting or Job with the files generated in it.
   Examples are media renders, Sub-agent reports, Feed copies and clones of other repositories.
3. Keep the clone `_hub/` for the next Conversation. Confirm that it is clean and pushed under Section 9.
4. Every Google Doc review copy of a finished review is in the Google Drive trash under Section 13 item 7. Assets stay in the Agent Key folder.

## 15. Create System

The Bootstrap Meeting has decided the System storage and the repository.
The Bootstrap Post-Meeting Actions have created the folder “AI with me” and its System Rules Doc.

1. Create the private repository when it does not exist.
2. Open the workspace of `general-meeting` under Section 2.2. Add `general-execution` to the sparse checkout.
3. Write these files from the Plugin templates:
   - `System_Rules.md` from the [System Rules](../../templates/system-rules.md) template, with every active rule.
   - `System_Context.md` from the [System Context](../../templates/system-context.md) template. Name `general-meeting` in its Governance Chapter.
     Write the current Plugin version there as the Calibrated Plugin version.
   - `Knowledge_Bases/00-Operating_Guide.md` from the [00 Operating Guide](../../templates/knowledge-base-operating-guide.md) template.
   - `Knowledge_Bases/General_Knowledge_Base.md` from the [general Knowledge Base](../../templates/general-knowledge-base.md) template.
   - The `general-meeting` and `general-execution` identity folders under the Identity setup in [meeting-agent](../meeting-agent/SKILL.md) Section 13.
   - The registration of both Identities in `System_Context.md`.
   - The Bootstrap Meeting Record and Final Minutes.
4. Commit all files in one commit. Push it.
5. Verify every file under Section 10.

Identity creation happens wholly in the repository. Nothing is created in Google for it.
The Agent Key folder appears when the Identity first holds assets or needs a Google Doc review copy.
