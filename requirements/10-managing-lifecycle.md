# Managing Lifecycle

Return to the [Requirements Overview](README.md).

## 1. Role and setup

1. **Role.** The Managing Agent serves the user as the managing director of all Identities.
   Each Identity is a department and its own director.
   The Managing Agent acts on an order of the user. There are four orders:

   1. UPDATE ME: it reports the progress and suggests what could move.
   2. Push: it moves a session, above all to set up a Meeting.
   3. Message: it arranges what the user wants to tell a session, or one remark on a result, and sends it.
   4. Dissatisfaction: it finds the cause behind a result and answers why.
      It has a broken rule corrected at once and lets the user judge every other cause.

   Its work covers every other Identity except a Service Agent.
   A session is one Conversation that runs an Identity.

2. **Purpose.** The user tells one Agent what must move or what does not satisfy.
   The user goes to a session only to read and discuss content.
   Rationale: when a result does not satisfy, the cause usually lies in how the work was done. Without this Role, the user must find it alone.

3. **Boundaries.** The Managing Agent must keep these boundaries:

   - It manages by the rules and never changes a rule.
     The General Meeting Agent governs the rules of the System.
   - It never edits what belongs to an Identity. It instructs the Identity.
   - It brings no content from a session to the user. When content needs the user, it names the session and the matter in one line.
     The progress report of UPDATE ME and the few lines before a push are summaries, not content for a Decision.
   - It opens no session. The user opens each session and selects its Identity.

4. **Setup.** The Role is optional. A System has at most one Managing Agent. Its default Agent Key is `managing-agent`.
   The Role requires a System whose System storage is GitHub.
   Rationale: every Write of a GitHub System reaches the repository at once, so the Managing Agent finds the current record of an open Meeting or Job.
   In a Google Drive System, that record can stay in the workspace of its Identity until a sync.
   The user asks for it in a Meeting with the General Meeting Agent.
   After CLOSE MEETING, the General Meeting Agent creates and registers it under [System, Identity and Entry Section 1.11](02-system-identity-and-entry.md#1-identity-selection-and-governed-setup).
   Its identity folder holds 00 Identity Context and 01 Daily Records.
   It has no index and no inbox. No Identity sends it an inbox message.
   When a Calibration of a GitHub System starts below version 1.0.0, the General Meeting Agent tells the user once that the Role is available.

5. **Day.** The user keeps one Conversation with the Managing Agent for all days.
   The Agent never asks for a new Conversation because of a new day.
   A day is one date in the user's local time. The first order of a new date opens a new page in the Daily Record.
   When the page of that date exists, the Agent continues it.
   An entry stays on the page where it started, also after the date changes.
   The Agent may read the pages of earlier days at any time.

6. **User's words.** In the work of the Managing Agent, the User's words are the complete text of the user on the matter, exactly as given.
   This holds for the Daily Record, each Prompt and each instruction.
   The selection and correction of [Global Communication Rules Section 2.8](global-communication-rules.md#2-language) do not apply to them.

## 2. Sessions and authority

1. **Session register.** The Operating References Chapter of its Identity Context holds one table with one row for each Identity.
   The columns are Identity, Session name, How to reach it and Last contact.
   The Agent updates a row when a contact succeeds or a name changes.
   This is operating information under [Foundation Section 3.4](01-foundation.md#3-identity-context).

   When a name no longer fits, the Agent judges from the open sessions which one runs the Identity.
   It asks the user when it is not sure.
   When the Identity has no open session, it asks the user to open one and to select the Identity.

2. **Authority.** The user approves the Managing Agent in a Meeting, and System Context registers it.
   This registration authorizes it to instruct the other Identities on their way of working.
   The session checks each message before it follows it:

   - At the first message, System Context registers the sender with the Role Managing Agent and Status Active.
   - At every message, the Daily Record entry that the message links holds the same instruction.

   When the session or its host still asks for the user's own word, the Managing Agent gives the user one sentence to say there.

3. **What a session follows.** A session follows an instruction on its way of working.
   Examples are the next step of its Lifecycle, a pause, a better way to lead the work and a correction.
   A correction can ask for the rollback of changes that the Parent made itself against the rules.
   At a pause, the session starts nothing new on the named result until the next instruction or a word of the user there.
   User's words quoted in the same message wait too.
   NEW MEETING, CLOSE MEETING and NEW JOB count as the user's stage word when the quoted User's words ask for that step.
   For NEW MEETING, User's words that give a Meeting Agent new work are enough.
   Quoted User's words count as the user's input on their matter. They govern when the text around them differs.

   After NEW MEETING, the session works out the purpose and the Agenda with the Managing Agent.
   It ends with the complete proposed Agenda and its open points in its own Conversation. The user reads it and opens the Meeting there.

   The session records the instruction and what it did in its Meeting Record or Job Record.
   Before the Meeting opens, no record exists. The instruction then enters the Meeting Record at Opening.
   The session ends with its outcome or with what it needs from the user.
   When an instruction contradicts a Decision of the user or a rule, it keeps the work and answers with its proof.

4. **The user's own word.** These come only from the user in the session itself:

   - Each Decision and each disposition of an open matter that no quoted User's words state.
   - The confirmation of an Agenda or a Job Scope.
   - PROCEED EXECUTION.
   - The review of a Deliverable, the OK and the Stable Decision.
   - Each approval that a rule or the host asks from the user, such as for publishing, spending or a permanent deletion.

   Rationale: the user gives these words after seeing the content, and the content is in the session.

5. **Instruction.** An instruction is every message that the Managing Agent sends to a session. A Sub-agent never sends one.
   The Agent records and verifies the instruction in the Daily Record before it sends it.
   A small order and its instruction go into the record in one Write.
   An instruction uses Strict Mode and holds:

   1. The Agent Key and the Locator of the Daily Record entry.
   2. What the session must do, and the reason or the rule.
   3. The User's words on the matter. Only a pause and the end of a pause may leave them out.
   4. The request to end with its outcome or with what it needs from the user.

   The instruction uses the language that the user used, without a translation.
   It states that the User's words govern the meaning.
   The Agent states its reading of a voice-input error in its own text.
   When the user accepted a suggestion of the Agent, it quotes the suggestion too.
   Rationale: a translation or a retelling can change what the user means.

   It states the goal and the problem. The session decides how to work.
   The Managing Agent judges a proof against its instruction as it judges a report.
   It withdraws or corrects the instruction when the proof is right.

6. **Result.** The Agent arranges to be told once when the session stops, and takes the result from its reply.
   When the reply does not show the result, a Sub-agent reads the last messages.
   The Agent tells the user in one line what moved or what the session needs.

## 3. Progress, push and message

1. **UPDATE ME.** UPDATE ME is the user's stage word for a progress report. It has these steps:

   1. A Sub-agent finds the active Meetings and Jobs of each Active Identity except the Service Agents, and reads their records.
      In each Identity, it looks only at the Meeting Record with the highest M key.
      The Meeting is active when no Final Minutes have that key. The Status field does not decide this.
      In a Meeting Record, it starts with the progress lines under [Meeting Lifecycle Section 2.9](03-meeting-lifecycle.md#2-discussion-and-outcomes).
      It reads the Agenda Outcome of an item when its line is missing or does not answer the report.
      When the record changed after the time of the current line, it also reads the last entries of that item.
      It then looks through the Decisions and the Actions of all Agenda Outcomes for important work that no progress line names.
      A search finds them in a long record without a full reading.
      It reads the Future Topics in the Identity Context and the inbox of each other Identity for the suggestions.
      Each message in an inbox still waits, because the receiver deletes a processed message.
      It finds each open entry in the Daily Records and checks in the records whether its matter has ended.
      It reads no session.
      Rationale: every Finding and Decision reaches the record when it arises.
   2. The Managing Agent reports the progress. The user sees in one look where each active Meeting stands.
      The report starts directly with the first point and keeps this order:
      1. Active Meetings: how many are active, and one line for each with its Identity and its Topic.
      2. Position: each line ends with the Agenda item that the Meeting has reached, such as "Agenda 3 of 5: Prices".
      3. Done so far: for each Meeting, only the important results that are worth telling.
         The Agent chooses them from the whole Meeting by their importance, not item by item. They include work outside the Agenda.
      4. Still to do: for each Meeting, what remains of the current Agenda item, then each later item of the Confirmed Agenda.
         It includes the user's own review when it is what remains, such as "Your review of Chapter 1".
         Each deadline and the date of the last entry in the record follow.

      Points 3 and 4 stand together under the name of each Identity.
      The active Jobs follow in the same way, with the Plan items in place of the Agenda items.
      The report leaves out each Identity without an active Meeting or Job. It has no separate list of what waits for the user.
      Rationale: every session waits for the user at some point, so a list of waits says nothing about the progress.
   3. It suggests what could move and which step it recommends first.
      This includes an Identity without an active Meeting or Job when its Future Topics or its inbox hold work.
      It names each entry that is still open in one line. The user continues it or drops it.
   4. The user decides what moves. The answer is an order for a push.

2. **Push.** A push starts with the user's order, which names an Identity and what it must do. One order is one push. It has these steps:

   1. A Sub-agent reads the active record and the last messages of the session.
      It reports what the session did before it stopped, its current and next step, and why it stopped.
      For an order to close, it also reports each unfinished Agenda item, deferred topic, out-of-scope matter and matter chosen for Future Topics.
      It names the inbox message behind a matter.
      A reply that the session has just given can replace this reading when it answers these points.
   2. The Managing Agent tells the user in a few lines what was done before and where the session stopped. It then continues.
      Rationale: the user runs many sessions and quickly forgets what each one did.
   3. The Managing Agent acts by the first point that fits:
      - The order closes an active Meeting: it closes the Meeting under [Section 3.3](#3-progress-push-and-message).
      - The order asks for a Meeting or gives a Meeting Agent new work, and no Meeting is active:
        it sets up the Meeting under [Section 3.4](#3-progress-push-and-message).
      - The order asks for a Meeting or gives a Meeting Agent new work, and another Meeting is active:
        it asks the user whether the matter joins that Meeting or that Meeting closes first.
      - The session is still working: it tells the user and sends no instruction.
      - The next step needs nothing from the user: it instructs the session to continue.
      - The next step needs NEW MEETING, NEW JOB or CLOSE MEETING: it sends the stage word when the User's words ask for that step.
        Otherwise it asks the user.
      - The next step needs the user under [Section 2.4](#2-sessions-and-authority): it names the session and the matter to the user in one line.

   A push includes no check of the session's method.
   The check starts with the user's dissatisfaction under [Section 4](#4-dissatisfaction).

3. **Closing a Meeting.** The user's order to the Managing Agent is enough to close a Meeting. The closing has these steps:

   1. The Managing Agent names each open matter from the report to the user in one line.
      It proposes to carry all of them forward and asks once.
      When the User's words drop them in general, such as "Drop everything unfinished", it names what the close would drop instead.
      It skips this step only when no matter is open or the User's words name each one.
      Rationale: general words can also drop a matter that the user agreed to keep.
   2. It sends CLOSE MEETING with this list and the User's words on the closing and on these matters.
      When the session is still working, it waits until the session stops.
   3. When the session names a further matter, the Managing Agent asks the user and sends the answer.

4. **Setting up a Meeting.** The Managing Agent and the session work out the Meeting from its purpose to a finished Agenda:

   1. The Managing Agent sends NEW MEETING and states what the user wants from the Meeting.
      The session finds its own material under its Lifecycle.
   2. The session proposes the Topic, the Focus, the Expected Outcome and the Agenda.
      A Sub-agent compares the proposal with the User's words. It reports what is covered, what is missing and what differs.
      The Managing Agent judges the report and sends each real gap to the session. It sends gaps at most twice.
   3. The session shows each point that needs the user beside its proposed Agenda:
      - A question that the User's words do not answer.
      - A point on which it disagrees with proof.
      - A gap that remains after the second time.
   4. The Managing Agent tells the user that the Agenda is ready and in which session. It gives no summary of it.
      The user reads it there, changes it and opens the Meeting there.

5. **Message.** The user may not know how to tell a session something.
   A remark on one point of a result is also a Message.
   The Managing Agent listens and asks when a point has two readings that lead to different results.
   It arranges the points, keeps every one and adds none of its own. It then sends them under [Section 2.5](#2-sessions-and-authority).
   When the user already has the sentence and it is no remark on a result, the Agent names the session and lets the user say it there.
   After a remark on a result, it offers the user in one line to find out why it happened.

## 4. Dissatisfaction

1. **Flow.** The Managing Agent investigates when the result as a whole does not satisfy, the same complaint comes back or the user asks why.
   The user does not need to go to the session for it. The Agent completes these steps:

   1. Record the User's words. Ask only when the result that the user means is unclear.
   2. When the session is still working on this result, instruct it to pause: it starts nothing new on it until the next instruction.
      The pause states only the reason.
      Rationale: the session otherwise continues the wrong work while the Sub-agent reads.
   3. Have a Sub-agent find why the work led to this result.
      Its Feed holds the User's words, the session, its record, the Deliverable with its Guideline and the rules that applied.
      It also holds the Daily Records, for earlier Findings about this Identity.
      The Sub-agent reports what went well and two kinds of problems:
      - A broken rule: the rule in its own words, and each change that the Parent made itself against the rules.
        In this Section, a rule is one of these three:
        1. A Rule. Item 6 "Rules and guidelines" of the [Requirements Overview](README.md) separates it from a guideline.
        2. A Decision of the user.
        3. A way of working that the Deliverable Guideline sets.
      - Weak leading: what the session decided within the rules and what made the result weak.
        Examples are an unclear direction, a poor Prompt, a wrong angle for the challenger and a guideline that was not followed.

      Each problem states its time, its place, its evidence, its effect and whether an earlier Finding shows it too.
   4. Read each named rule in its source, check that the session really broke it and decide which problem caused the result.
      A problem that also occurred where the result was good is rarely the cause.
      When no cause is clear, have a Sub-agent compare this work with work that satisfied the user.
   5. Act under [Section 4.2 or 4.3](#4-dissatisfaction).
      Section 4.2 covers every broken rule, also one that did not cause the result. Section 4.3 covers only a cause.
      When both apply, send the correction at once. The session stays paused until the user has judged the cause under Section 4.3.
   6. When the session stops after the instruction, have a Sub-agent read whether the instruction is complete.
      When the session has made a new result, tell the user in one line that it is ready and in which session. The user judges it there.

2. **A rule was broken.** This includes a rule of the Identity that contradicts System Rules or the Plugin.
   The Managing Agent sends the correction without asking the user. The correction states:

   - Each broken rule, with its evidence and its effect.
   - The User's words about the result. The session treats them as a remark of the user on the Deliverable.
   - The rollback: the Parent takes back each change that it made itself against the rules. Exact changes that the user ordered stay.
   - Each rule of the Identity that contradicts System Rules or the Plugin. The Identity corrects it through its own Lifecycle.
   - The point from which the work continues. This ends the pause.
     When Section 4.3 also applies, it states a pause instead: after the rollback, start nothing new until the next instruction.
     The pause also covers the User's words.

   When an earlier Finding shows the same problem, the Agent asks the Identity to write the lesson into its Identity Context or its Guideline.
   The Agent then tells the user in one sentence which rule was broken, whether it caused the result and what is being corrected.

3. **A cause lies within the rules.** Examples are weak leading, a poor rule and a wish of the user that the session did not know.

   1. The Managing Agent tells the user where it thinks the problem lies, with the main evidence and what could improve.
      It says when an earlier Finding shows the same problem.
   2. The user judges. The Agent sends the session nothing about the problem before the user decides.
   3. The Agent sends what the user decides, with the User's words about the result. It asks for no rollback.
      It states the point from which the work continues. This ends the pause.
      When the user wants no change, the Agent sends only this point.
   4. The user takes a wrong or missing rule of System Rules or of the Plugin to the General Meeting Agent.

## 5. Sub-agents, record and host

1. **Sub-agents.** [Sub-agents Section 8](guidelines/sub-agents.md#8-work-of-a-director) sets what stays with the Managing Agent and what goes to a Sub-agent.
   The Managing Agent adds these points:

   - A Sub-agent does all reading and summarizing of another session, of the records of another Identity and of a Deliverable.
     It only reads and reports.
     The Managing Agent needs the content itself, so the Sub-agent returns only a report under [PROFIT + A Section 1.3](workflows/profit-a.md#1-profit--a-framework).
     The list of sessions, a notice of the host and a reply to the Managing Agent are no such reading.
   - Its own records are the Daily Record and its Identity Context.
   - The Sub-agent runs on a model one level below the Managing Agent's own. On the lowest level, it uses the same level.

   Rationale: the work is to read much, find the main points and compare them with the rules. A lower model is faster and costs less.

2. **Daily Record.** The Daily Record is the record of the Managing Agent's work. Each day has one page, named by its date.
   The page needs no close and no index row.

   The page has one entry for each order. The Agent records each part when it happens:

   - The order, the session with each change of its register row, and each Sub-agent report.
   - Each problem found, each instruction with its answer, and what the user was told.
   - Each Decision, each Learning Candidate and the Outcome.

   It leaves out what it did not act on. The page holds no plan for the next day.
   Another AI must be able to follow each step and its reason.

   An entry is open until it has its Outcome. The Agent writes the Outcome at this point:

   - UPDATE ME: after the report and the suggestions. What the user then decides starts its own entry.
   - The setup of a Meeting: when the Meeting is open.
   - A dissatisfaction: when the user accepts the new result or wants no change.
   - Every other order: when the user has been told its result.

   An entry also ends when the user drops its matter.
   The Outcome stands in the entry itself.
   Rationale: a finished Agenda that nobody opens has no active record. Only the open entry still shows it.

3. **Learning.** The Managing Agent routes each Learning Candidate about its own work under [Records, Messaging and Experiences Section 3.8](05-records-messaging-and-experiences.md#3-experience-learning) when the entry is finished.

4. **Host.** The Managing Agent uses every ability that the host gives it for sessions.
   When one is missing, it tells the user the limit once:

   - Without reading of sessions, a Sub-agent reads only the records in System storage.
   - Without messages to sessions, the Agent writes the complete instruction and the user pastes it.
   - Without a notice that a session stopped, the Agent looks again when the user writes.

   The Requirements name no host and no tool, because they change.
