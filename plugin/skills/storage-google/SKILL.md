---
name: storage-google
description: The AI with ME storage module for a System whose storage is Google Drive. Implements the fifteen storage operations with Google Drive and Google Docs. Covers the Agent workspace with Workspace mode and Google mode, the entry record, sync and readback. Load it at entry when the Storage Rules of System Rules name Google Drive as the System storage.
compatibility: Requires the Google Drive and Google Docs connectors through the host. The Plugin does not ship the connectors.
---

# Storage module: Google Drive

The [ai-with-me](../ai-with-me/SKILL.md) Skill loads this module when Storage Rules rule 1 of System Rules names Google Drive.
The module serves the whole Conversation. After a compaction, load it again under Section 5.3 of that Skill.
Every Lifecycle and Workflow calls the operations below by number and name.
Each Section number is the number of its operation.

Google Drive / Docs is the authority for governance, records, indexes and inbox messages.
The System Root is the Google Drive folder that the entry finds. Its default name is “AI with me”.
The Doc “System Rules” in that folder holds every active rule.

A page is one Tab of a Google Docs file with Tabs.
A resource without Tabs is one Google Docs file.

## 1. Access check

1. Check actual Google Drive and Google Docs access for the action you need.
2. A connected tool name does not prove access. Confirm access by a real read.
3. When a connector, capability or permission is unavailable, explain the practical limitation to the user.
4. Discuss the next authorized step.
5. Perform or guide permitted setup within your capabilities.
6. Do not claim that an incomplete action succeeded.

Missing Google access limits governed work. It never blocks installation of the Plugin.
Access restoration is left to your judgment within authorized Scope.

## 2. Open System

### 2.1 Read System Context

Open the System Context Doc in the System Root.
The entry flow has already read the System Rules Doc in the same folder.

### 2.2 Open workspace

An Agent workspace is a file system the Agent can write to, in the cloud or on the user's device.
Google Drive remains the authority.

1. At this step, the Agent judges by itself whether it has a workspace.
2. It may confirm by writing a file.
3. With a workspace, the Agent must use it for the working records under Section 4 item 2.
4. Without a workspace, the Agent works in the Google style. It writes every record directly to Google.
5. The Agent states the working mode to the user in one line:
   - Workspace mode, with the workspace path.
   - Google mode.
6. The workspace root and its folders follow the [ai-with-me](../ai-with-me/SKILL.md) Skill Section 8.1.

## 3. Read

### 3.1 Read a resource or a page

Read the Google Docs file, or the Tab of the page.
Read the Doc in Google each time current information is needed.
In Workspace mode, read an active working record from its workspace file until Close record.

### 3.2 Check that a page in use is current

Read the Doc or the Tab again from Google. Use the new version when it changed.

## 4. Write

1. Write the Doc, the Tab or the table row in Google.
   Use the Google Docs heading styles and native tables.
2. In Workspace mode, these working records are written in the workspace until Close record:
   - The Meeting Record of a Meeting Agent.
   - The Job Record of an Execution Agent or a Service Agent.
   - The Final Minutes draft of a Meeting Agent.
3. Every other resource is written in Google.
   Examples are System Context, Identity Context, the 01 Index, the inbox and Knowledge Bases.
   After Close record, write each later entry of a Meeting Record or a Job Record in Google.
4. Rationale: working records take the most writes.
   Keeping them in the workspace removes most Google writes and the Google output from the Conversation.
5. Writing checking runs on the complete final version.
   In Workspace mode, run it on the workspace version before the sync.
   In Google mode, write the final version to Google first. Then run the checking on the Google version.

## 5. Delete

1. To delete an inbox message, remove its row from the 02 Inbox table.
2. To clean a run log page or a Service Job Record, remove its Tab.

## 6. Find latest record and active state

1. **Meeting.** Take the latest Tab of the 03 Meeting Records file.
   When the 04 Minutes file holds a Tab with the same M key, the Meeting is closed. Otherwise it is active.
2. **Job.** Take the latest Tab of the Job Records file.
   When its Chapter 1 holds the Completion time, the Job is closed. Otherwise it is active.
3. An active record that holds only the Meeting Information or the Job metadata is an entry record only.

## 7. Open record

1. **Next key.** Take the next key from the 01 Index.
   A Meeting takes it from the Meetings Chapter. A Job takes it from the Jobs Chapter.
   A Service Job takes it from the Job column of the run log.
2. **Entry record.** Create the record's Tab in Google first, as its Operating Guide states (Section 11.1).
   Name it with the page name pattern in System Rules.
   The entry record holds only the Meeting Information or the Job metadata.
3. **Working file.** In Workspace mode, then create the working file in the workspace. State its path to the user.
   Write every further change in the workspace until a sync.
4. Verify the new Tab under Section 10.

## 8. Close record

1. **Hard rule.** In Workspace mode, sync at Meeting close and at Job completion.
   At that point the Final Minutes or the Completion Report exist.
2. Run the completion sync under Section 9.
   After the Sub-agent's readback, the Agent does its own readback and confirms the result.
3. In Google mode, the final records are already in Google. Read them back under Section 10.

## 9. Sync

1. **Agent judgment.** Between Opening and close, the Agent judges by itself when to sync.
   Reasons include long content, the container lifetime and a risk of disposal.
   No fixed trigger applies, such as each Agenda item.
2. **User command.** SYNC ME is the user's signal for a manual sync. The bare word sync is not a command.
3. **Performer.** When the Agent can use a Sub-agent, a Sub-agent performs the sync.
   The Sub-agent uses the cheapest model available. Otherwise the Agent performs the sync itself.
4. **Check.** The performer of every sync does a readback in Google under Section 10.
5. **Interim sync.** A sync before close needs only the Sub-agent's readback. The Agent does no readback.
   Rationale: after the completion sync, all further work uses the Google record. A second readback in between costs time and tokens.
6. **Failure.** The Agent handles a sync failure itself.

## 10. Verify

Read the saved resource back where storage operation 4 wrote it.

- Before Close record, a working record in Workspace mode is read from the workspace file.
- Every other resource, and every record after Close record, is read back in Google.

The readback checks in this order:

1. The content is complete and correct.
2. The heading styles are correct.

## 11. Operating Guide and Locator

### 11.1 Where each Operating Guide is

Read a resource's Operating Guide before you write the resource. It states the form and the names.

| Resource | Operating Guide |
| --- | --- |
| A Doc without Tabs, such as System Rules, System Context, 00 Identity Context, 01 Index and 02 Inbox | Chapter 1 of the Doc |
| A Doc with Tabs, such as 03 Meeting Records, 04 Minutes, 03 Job Records, 02 Job Records and a Service Agent 01 Index | The first Tab |
| The Knowledge Base folder and every Knowledge Base in it | The 00 Operating Guide Doc in the folder |
| A Deliverable in 05 Deliverables | The Deliverable's Tab 1, which holds its Guideline |

### 11.2 Layout

1. The System Root holds System Rules, System Context, the Knowledge Base folder and one identity folder per Identity.
2. Each identity folder is named by its Agent Key.

### 11.3 Locator

1. A Locator is the Google Docs link of a file.
2. For a Tab, the Locator is the Tab link.

## 12. Version history

Use Google Docs version history.

## 13. Review copy

1. Give the user the link of the saved draft in its agreed place.
2. A Deliverable in Google Drive is reviewed in place.
3. A non-text Deliverable is reviewed in its own form.

## 14. Workspace cleanup

1. Clean the workspace folder of a Meeting or a Job after its completion sync.
2. Clean only when both conditions hold:
   1. The Agent's own readback confirms that the Google record is complete and correct.
   2. Each Deliverable is in its agreed place.
3. Delete the whole Meeting or Job folder, including the working record file.
   Delete renders, repository working copies, Feed copies, reports and every other working file.
4. Cleanup removes local files only. Every Google record stays unchanged.
5. When the host blocks deletion, report the remaining folder to the user.
6. Rationale: after the sync, the valuable content is in Google and each Deliverable is in its agreed place.
   Nobody reads or reuses the local working files.

## 15. Create System

The Bootstrap Post-Meeting Actions have created the folder “AI with me” and the System Rules Doc.
Complete these creation actions in Google:

1. Create System Context from the [System Context](../../templates/system-context.md) template.
   Name `general-meeting` in its Governance Chapter.
   Write the current Plugin version there as the Calibrated Plugin version.
2. Create the Knowledge Base folder with its [00 Operating Guide](../../templates/knowledge-base-operating-guide.md) and [general Knowledge Base](../../templates/general-knowledge-base.md).
3. Establish the two minimum Identities under the Identity setup in [meeting-agent](../meeting-agent/SKILL.md) Section 13:
   - The General Meeting Agent, with Agent Key `general-meeting`.
   - The General Execution Agent, with Agent Key `general-execution`.
4. Save the Bootstrap Meeting Record and Final Minutes as the System's first records.
5. Verify each created resource under Section 10.
