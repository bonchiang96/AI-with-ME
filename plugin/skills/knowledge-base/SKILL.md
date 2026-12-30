---
name: knowledge-base
description: Discovers, creates, consolidates and maintains AI with ME scoped Knowledge Bases and Deliverable Guidelines, and runs Experience search, Learning Candidates and Experience capture. Covers semantic routing of Closed Minutes and the routing test for Experiences. Also covers the Knowledge Base folder 00 Operating Guide with its Index, and the Identity Context Knowledge Bases Chapter. Use when a Lifecycle needs subject knowledge, post-closure consolidation, a Deliverable Guideline or Experience learning.
compatibility: Requires the access that the System's storage module states. The Plugin does not ship the connectors.
---

# Knowledge Base

## 1. Purpose

A Knowledge Base stores knowledge for a defined Scope.
There are two kinds:

1. **Scoped Knowledge Bases** store external subject information for a defined Scope.
   Examples are a company, a Brand, a Book or a specialist domain.
   One Scope may hold several scoped Knowledge Bases.
2. **The general Knowledge Base** stores Experience only.
   Each Experience must improve the System across projects, not serve one project only.

Several Identities may use or maintain the same Knowledge Base. No Knowledge Base belongs to an Identity.
Use the storage module loaded at entry for every storage operation.

## 2. Location

1. Every Knowledge Base resides in the Knowledge Base folder under the System Root.
2. The folder holds one [00 Operating Guide](../../templates/knowledge-base-operating-guide.md) for the whole folder. It has two Chapters:
   1. Operating Guide: the format, the writing and the Local QA criteria of every Knowledge Base.
   2. Index: one line per Knowledge Base, with the three columns Name, Location and Description.
3. It holds the [general Knowledge Base](../../templates/general-knowledge-base.md) to which every Identity contributes Experience.
4. It holds every scoped Knowledge Base.
5. When the folder holds a 00 Index and no 00 Operating Guide, rename the 00 Index to 00 Operating Guide.
   Make the rename with storage operation 4.
   Replace its Operating Guide Chapter with the Operating Guide Chapter of the template.
   Rename its Knowledge Bases Chapter to Index.
   Tell the user about the rename in one line.

## 3. Format

A Knowledge Base has a free format. Its headings must be numbered. Use heading levels, not bold text.
A Knowledge Base holds only its Contents Chapter and its content.
Create a new Knowledge Base from the [general Knowledge Base](../../templates/general-knowledge-base.md) layout.

The folder 00 Operating Guide governs every Knowledge Base. Read it before you write a Knowledge Base.
It always keeps the six template items: Purpose, Names, Metadata, Sections, Formatting and Local QA criteria.
The Index Description states the Scope of each Knowledge Base.

## 4. Discovery

Read each level only when needed:

1. The Knowledge Bases Chapter of Identity Context.
2. The Index Chapter of the Knowledge Base folder 00 Operating Guide.
3. The contents list of each Knowledge Base.

Read Knowledge Bases on demand (storage operation 3). A relevant topic, a circumstance or a user request decides when.
Reuse content already loaded in the Conversation. Read it again only when it is not enough or the user asks.

Several Identities write Knowledge Bases, so a Knowledge Base in use can change while you work.
Judge by yourself when to check that the version you use is still current.
Check it with storage operation 3.2.

Execution uses relevant scoped Knowledge Bases for current subject knowledge.
Execution uses the Deliverable Guideline for current Deliverable guidance.
Execution uses the specific Closed Minutes for work instructions.

## 5. Content

A scoped Knowledge Base includes only currently valid content within its Scope:

- Confirmed external subject knowledge.
- User-created Workflows.

The general Knowledge Base includes only currently valid Experience under Section 11.

Preserve adopted future directions as future directions.

When the source records Rationale or Design Intent, keep it with the knowledge it explains.
When the source keeps User's words, keep them with the knowledge they explain.
Keep only the reasons for the current truth. Do not record why older content was replaced.
Exclude exploratory ideas, unresolved choices, superseded content, future Jobs and Deliverable progress.

These never belong in a Knowledge Base:

- Deliverable copy or drafts, such as website text. These belong in the Deliverable.
- Guidance on how to produce a Deliverable. This belongs in its Deliverable Guideline.
- Task assignments, such as who is responsible for an action.
- Job or Meeting status, and statements that a Meeting will decide something.
- Agent instructions and Lifecycle rules. These belong in System Rules, or in the Plugin when the user is its author.
- History and correction wording, such as "previously", "corrected", "legacy", "此前", "最新纠正" or "旧".
- Lists of Minutes links used as a source chapter.

Routing check: when content tells the reader what to do for a Deliverable, it goes to the Deliverable Guideline.

## 6. Maintenance triggers

1. **Discretionary.** An Agent may maintain independently discovered, sufficiently verified subject knowledge whenever useful.
2. **Mandatory.** After a Meeting closes, consolidate qualifying user-confirmed Topic or Scope knowledge from the verified Closed Minutes.
3. **Missing scoped Knowledge Base.** When qualifying knowledge has no applicable scoped Knowledge Base, create one under Section 9.

Execution completion alone does not trigger scoped Knowledge Base maintenance.

## 7. Post-closure consolidation

Flow: verified Closed Minutes → classify each outcome → route each part → consolidate → save and verify.

1. Review the entire Closed Minutes.
2. Classify each confirmed outcome by its actual meaning. One Decision may hold several parts.
3. Route each part to its owner:
   1. External subject knowledge goes to an applicable scoped Knowledge Base.
   2. Guidance for a Deliverable goes to its Deliverable Guideline under Section 12.
   3. Future Topics and High-Priority Items go to Identity Context.
   4. Governance goes to its authoritative resources.
   5. Job-specific instructions remain in the Closed Minutes and Job authority.
4. Mentioning a working Scope does not make an instruction subject knowledge.
5. Save and verify the result independently.
6. Do not reopen or modify the Minutes.

This consolidation is routine post-closure maintenance, not a Post-Meeting Action.
Experience is handled separately under Section 11.

## 8. Consolidation method

1. Read the complete current Knowledge Base (storage operation 3).
   Several Identities write Knowledge Bases. Read the current version right before you write it.
2. For Closed-Minutes-based work, also read the new verified Closed Minutes.
3. Consolidate throughout the complete resource. Do not append. Keep every heading numbered.

   A Sub-agent that consolidates receives these sources:
   - The whole resource and the complete Closed Minutes.
   - The Knowledge Base folder 00 Operating Guide.
   - This Skill, for the format in Section 3 and the content limits in Section 5. For a Guideline, also Section 12.

   It classifies the outcomes for that resource and finds the parts to consolidate itself.
   Follow the [sub-agents](../sub-agents/SKILL.md) Skill Section 7 items 2 and 3.
   Its direction under Section 6 item 6 of that Skill comes from the Scope of the resource and the Closed Minutes.
   The Knowledge Base may still hold an Operating Guide Chapter.
   Move each valid point that only this Chapter holds to the Chapter that owns its meaning.
   Then remove the Operating Guide Chapter. The folder 00 Operating Guide governs the Knowledge Base.
4. Retain all valid knowledge.
5. Integrate newly confirmed subject matter.
6. Replace only genuinely superseded content. Replace its Rationale and Design Intent with those of the new truth.
7. Write in Standard Mode under the [global-writing-rules](../global-writing-rules/SKILL.md) Skill.
   Save the result with storage operation 4.
8. Include useful paragraph-level source references where helpful.
   Place each reference inside its paragraph. Never continue a block with new content after its source line.
9. Scan for duplicates. Each fact appears in one place. Other places use a short cross-reference.
10. Run C1 Writing checking of the [quality-check](../quality-check/SKILL.md) Skill on the complete consolidated text.
11. After the last change, read the complete saved Knowledge Base and verify it (storage operation 10).
    Check it against the folder 00 Operating Guide, its heading levels and its contents list.
12. Verify its line in the Index Chapter of the folder 00 Operating Guide.

Ordinary updates do not require the full Historical Minutes collection.

## 9. Index and Identity Context lines

1. When an Identity creates a Knowledge Base, it adds the Knowledge Base's Index line.
   The Index is Chapter 2 of the folder 00 Operating Guide. The line holds Name, Location and Description.
2. The Description tells an Agent or a person what the Knowledge Base covers.
   When the Knowledge Base's Topic changes, any Identity may update the Description.
   The Description changes only then.
3. Update the Identity Context Knowledge Bases Chapter at these points:
   - Identity setup.
   - Knowledge Base creation.
   - Use of a newly found source.
   - Discovery of a broken link.
4. Each Chapter entry has Name, Location and Relation. Relation is Uses or Contributes.

## 10. Experience search

1. Search through the discovery levels in Section 4.
2. In a Job, search once after Scope confirmation and record establishment, before Proposal preparation.
3. During a Job, search only for genuine difficulties, corrections or relevant quality problems.
4. In a Meeting, search at step 4 of NEW MEETING, before the Agenda, and at step 3 of CLOSE MEETING.
5. **For a challenger.** Before the challenger loop on a Deliverable starts, find the user's judgments on it and on similar Deliverables.
   This search is separate from items 2 to 4. Look in these places:
   - The Learning Candidates of the current Meeting or Job.
   - The Deliverable Guideline of this Deliverable.
   - The Guidelines of similar Deliverables. The Deliverables Chapter of a Meeting Agent's 01 Index lists each Deliverable with its Location.
   - The Learning Candidates in the closed Job Records about this Deliverable and similar ones.
     The Jobs Chapter of an Execution Agent's 01 Index lists each Job with its Scope and its Job Record.
   - The Important Learning Chapter in your own Identity Context.
     Read it also in the Identity Context of each Identity that governs or makes this Deliverable or a similar one.
     System Context gives the Location of each identity folder.
   - The general Knowledge Base.

   Rationale: a judgment under Section 11.3 item 1 stays in the Job Record until a later Meeting brings it to the Guideline.

   Give each relevant judgment to the challenger under the [sub-agents](../sub-agents/SKILL.md) Skill Section 4 item 5.
6. Experiences remain advisory.
7. Assess evidence, applicability, freshness, Scope and limitations against current requirements.
8. Experiences cannot override governing decisions, instructions, approvals or assigned Scope.

## 11. Experience

### 11.1 Kinds of Experience

An Experience concerns the user or a Deliverable.
A tool error is normal, and the Agent solves it itself. Record none as an Experience or a Learning Candidate.

1. **Failure Experience.** It arises when the user asks for a change or correction, or states that something is wrong or feels wrong.
   When a result has passed a challenger and the user raises a new point, that point is always an Experience.
   Its lesson states where the two judgments differ, under the [sub-agents](../sub-agents/SKILL.md) Skill Section 4.2 item 4.
   Rationale: the challenger did not find the point. The next challenger must learn it.
2. **Success Experience.** It arises when the user states that something was good.
   Identify the pattern behind the success, such as the planning, the thinking or the method.
   State the pattern so it can apply widely.

### 11.2 Learning Candidates

1. Record each failure or success as a Learning Candidate when it happens.
2. Record it in the Meeting Record of the Meeting or the Job Record of the Job.
   The Managing Agent records it in the Daily Record.
3. Each Learning Candidate states what happened, the User's words and the lesson or pattern.
   User's words follow the [global-communication-rules](../global-communication-rules/SKILL.md) Skill Section 2.8.
4. A Learning Candidate is a working note. It is routed only at capture.

### 11.3 Routing test

Route each Experience by whom it helps:

1. **Helps one kind of Deliverable only.** It goes to the Deliverable Guideline.
   The Meeting Agent that governs the Deliverable writes it there.
   An Execution Agent leaves it as a Learning Candidate in its Job Record.
   The [meeting-agent](../meeting-agent/SKILL.md) Skill Section 12.1 brings it to the Guideline.
2. **Helps this Identity across its Deliverables.** It goes to the Important Learning Chapter of this Identity's Identity Context.
3. **Helps every Identity.** It goes to the general Knowledge Base.
4. **External subject knowledge** found during the work goes to a scoped Knowledge Base under Section 7.

One Experience goes to one target: the widest one that it helps.

A general Knowledge Base Experience states a project-neutral lesson.
Keep the project name in its Source reference.
Keep a short example only when it helps the reader understand, in one sentence.
Merge Experiences that share one lesson.

### 11.4 Capture

1. In a Meeting, capture once after scoped Knowledge Base and Deliverable Guideline consolidation, before the Identity Context update.
2. In a Job, capture once after verified Job finalization, before the Identity Context update.
3. Review every Learning Candidate and the whole Meeting or Job for further Experience.
4. Compare each Experience with governing sources and existing Knowledge Base content.
5. Verify evidence, novelty and limitations.
6. Apply the routing test in Section 11.3.
7. Consolidate each contribution to the general Knowledge Base or to a Deliverable Guideline under Section 8.
8. Pass each Identity-level Experience to the Identity Context update.
9. Preserve circumstances, user intent, the actual result, evidence, limitations and future applicability.
10. Apply each Experience directly to its target. No record stores the routing.

Closed Job Records and Minutes need no Experience entry.

## 12. Deliverable Guideline

### 12.1 Purpose

A Deliverable Guideline holds the complete current guidance for one Deliverable.
It tells the executing Agent what to produce and why each guidance point exists.
The executing Agent is an Execution Identity or a Meeting Agent that makes the Deliverable in a Meeting.
Every Deliverable has a Guideline, whatever its Workflow, including work done without a Workflow.

### 12.2 Rules

1. Every rule in this Skill for Knowledge Bases applies to the Guideline. It has no separate rule set.
   The one exception is writing checking under Section 8 item 10 of this Skill. The Guideline follows the Global Writing Rules without writing checking.
2. It holds current truth only. Exclude historical and superseded content.
   A user's judgment under item 8 is current truth as long as it guides the next result.
3. Keep Rationale and Design Intent with each guidance point.
4. Use the Knowledge Base format in Section 3. The Guideline holds its Contents and its guidance.
5. Its content depends on the Deliverable. No Workflow fixes a Guideline content template.
6. When a Meeting Agent executes the Deliverable, the Guideline may hold the Execution arrangement.
   The [meeting-agent](../meeting-agent/SKILL.md) Skill Section 7 item 14 lists its content.
7. The Guideline holds the direction of each text it covers. The meeting-agent Skill Section 7 item 16 defines the direction.
8. The Guideline holds the user's judgments on results of this kind of Deliverable that Section 11.3 routes to it.
   Each one states what the user finds wrong or good, the reason and the User's words.
   After a rejection of work that a challenger approved, it also states the lesson that a challenger can judge by.
   Rationale: the challenger of this Deliverable and of each similar one uses them.

### 12.3 Owner and timing

1. The Meeting Agent that governs the Deliverable creates and maintains the Guideline.
2. Discuss its content at the Meeting that decides the Deliverable. The Minutes then hold everything the Guideline needs.
   Create it after that Meeting closes, from the verified Closed Minutes, under the [meeting-agent](../meeting-agent/SKILL.md) Skill Section 10 step 1.
3. Consolidate it after every review Meeting, from the verified Closed Minutes.
4. Guideline consolidation runs beside scoped Knowledge Base consolidation under Section 7.

### 12.4 Arrangement and location

The arrangement is guidance, not a hard rule.
The Meeting Agent proposes the arrangement for each Deliverable. The user confirms it.

1. **Default.** One Deliverable has one Guideline.
   The Guideline is the first page of the Deliverable. Each following page holds one numbered draft.
   - In a Google Docs Deliverable, Tab 1 is the Guideline and the following Tabs hold the drafts.
   - In a folder, such as a GitHub repository, `00-Guideline.md` comes first. Each draft follows as `01-…`, `02-…`.
     The number prefix is fixed. The rest of a draft name is free, such as `01-Draft.md` or `02-Draft_GPT.md`.
   - In another storage place, such as local, the Guideline is a file beside the Deliverable.
2. **System storage.** A Deliverable in System storage lives in the governing Meeting Agent's 05 Deliverables folder.
   The governing Meeting Agent writes the Guideline. The executing Identity writes the drafts.
   Storage operation 11 states the form of the Deliverable in each System storage.
3. **Many Guidelines.** A Deliverable may need many Guidelines, such as a Book drafted Chapter by Chapter.
   One Guideline document may then hold them all. The Deliverable is a separate resource.
4. The Guideline resides in the Deliverable's agreed storage place.
5. The 01 Index registers the Deliverable only. The Guideline needs no separate index entry.

### 12.5 Use in execution

1. The Handoff to the Execution Agent names the Guideline link and the latest Closed Minutes.
   The link is the Locator of the Guideline page (storage operation 11).
2. The Execution Agent produces the Deliverable from the Guideline and the relevant Knowledge Bases.
3. In a Meeting Job, the Meeting Agent reads the Guideline link from Authoritative Sources in the Meeting Record.
   The Sub-agents produce the Deliverable from the Guideline, the relevant Knowledge Bases and the Decisions of this Meeting.
