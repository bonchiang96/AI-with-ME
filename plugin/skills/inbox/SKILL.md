---
name: inbox
description: Reads, processes and sends AI with ME inbox messages. Covers Work Requests, Completion Notices and Information between registered Identities through each Identity's 02 Inbox. Use when an Agent Lifecycle reads its inbox at NEW MEETING or NEW JOB, or sends a Handoff or Completion Notice.
compatibility: Requires the access that the System's storage module states. The Plugin does not ship the connectors.
---

# Inbox

## 1. Purpose

Agents exchange Work Requests, Completion Notices and Information through inboxes.
Each Identity has its own 02 Inbox. No Identity merges another Identity's inbox.
Use the storage module loaded at entry for every storage operation.

A Service Agent Identity and the Managing Agent are the exceptions. They have no inbox. No Identity sends them an inbox message.
The inbox follows the [Inbox template](../../templates/inbox.md). One message is one row.

Flow, part 1: sender writes one row → sender verifies the row.
Flow, part 2: receiver reads at start → the row's matter gets its place → receiver deletes the row.

## 2. Routing

1. Use exact registered sender and recipient Identities.
2. Resolve recipients from the System Context registry by Identity, Responsibility, work type, Scope reference and relevance.
3. Hold ambiguous recipients pending.
4. Exact routing Identities do not authenticate individual Agents.

## 3. Message types

The inbox Types are Work Request, Completion Notice and Information.
A further Type is a customization added through System Rules.

1. A Work Request identifies its authorized origin, bounded Scope, exact recipient and authoritative sources.
   When the user names a version, keep the user's exact reference. Resolve it against the current version series.
   Give the exact source locator of that version in the Handoff.
2. The recipient applies its own Scope selection and execution approvals.
3. A Completion Notice reports verified completed work, the outcome, the authoritative record, Deliverable references and recipient relevance.
   It also says when the Job Record has Decision Changes or a lesson for the recipient to handle.
   The [execution-agent](../execution-agent/SKILL.md) Skill Section 13 item 6 holds this rule.
4. Send a Completion Notice only after the full assigned Protocol completes.
5. A Completion Notice gives the recipient no other instruction. It creates no execution authority.
6. Information only informs the recipient. Use it for any matter the recipient should know.
   Examples: you used the recipient's work, or something the recipient owns may need a change.
7. Information does not request work or report a completed Job. It creates no execution authority.
8. A Service Agent hands a fallback back to its governing Meeting Agent as Information under the [service-agent](../service-agent/SKILL.md) Skill Section 7.
   Ref is the Service Job key. The Message links the Job Record page.

## 4. Sending

1. Add one row to the recipient's 02 Inbox (storage operation 4).
   Several Identities write the same inbox, so the Write starts from its current version.
2. Fill Sent, From, Type, Ref and Message.
   Write Sent in the date and time format of System Rules.
3. Ref is the key of a closed record in the sender's 01 Index.
   For Information without a related record, leave Ref empty and give the source link in the Message.
4. Write the Message in Strict Mode under the [Global Writing Rules](../global-writing-rules/SKILL.md).
   Keep the Message a short pointer to the record, which holds the complete content.
   Never copy a document body into the Message.
   Send only after the record is in System storage and its Deliverable is in the agreed place.
5. Verify the saved row (storage operation 10).
6. A saved row does not prove that the recipient has read it.

## 5. Reading and processing

Read the inbox at the start order step of the [meeting-agent](../meeting-agent/SKILL.md) or [execution-agent](../execution-agent/SKILL.md) Lifecycle (storage operation 3).

1. Open the record that each row references.
2. A Meeting Agent processes every Type in one way, under the meeting-agent Skill Section 4 item 9:
   1. Give the row's matter its place: the Agenda, Future Topics, or no place.
      No place applies when the user says the matter is not needed.
   2. Delete the row only after its matter has that place (storage operation 5).
      The meeting-agent Skill Sections 6 and 10 set when.
   3. Do the matter's work inside its Agenda item.
      From a Completion Notice, only the originating Meeting Agent registers the Deliverables in the 01 Index.
      For Decision Changes and a lesson from a Job, follow the meeting-agent Skill Section 12.1.
      For Information, update your own context when relevant.
      For a Service Agent fallback, read the Job Record.
3. An Execution Agent routes the outcome to every relevant place:
   - Route pending Work Requests to Future Topics under the execution-agent Lifecycle.
   - For Information, update your own context when relevant. Any resulting work follows your own Lifecycle.

   Then it deletes the processed row (storage operation 5).
4. Preserve sources and essential meaning.
5. Present suggested follow-up as a proposal.
6. Preserve normal responsibility, Scope and approval boundaries.

An unwritable inbox is left to your judgment. Act within authorized Scope and report necessary assistance.
