# Managing Lifecycle

Return to the [Requirements Overview](README.md).

## 1. Role and setup

1. **Role.** The Managing Agent serves the user as the managing director of all Identities.
   Each Identity is a department, and its session is the director of it.
   The Managing Agent acts on an order of the user. There are four orders:

   1. UPDATE ME: it reports the progress and suggests what could move.
   2. Push: it moves a session, above all to set up a Meeting.
   3. Message: it arranges what the user wants to tell a session, or one remark on a result, and sends it.
   4. Dissatisfaction: it finds out whether the work kept the rules and answers the user.
      It acts on it under [Section 1.7](#1-role-and-setup) and follows until the user is satisfied.

   In every order, it tells the user at once when it sees a sign that work goes wrong. It follows an order until its entry has its Outcome.

   Its work covers every other Identity except a Service Agent.
   A session is one Conversation that runs an Identity.

2. **Purpose.** The user tells one Agent what must move or what does not satisfy.
   The user goes to a session only to read and discuss content.
   Rationale: when a result does not satisfy, the cause usually lies in how the work was done. Without this Role, the user must find it alone.

   The Managing Agent works from two strengths:

   - **Outside view.** A long session works from its own context and habits, so it often cannot see its own fault.
     The Managing Agent stands outside. It judges from the records and the User's words.
     The session's own account proves nothing alone: neither "done", nor "it cannot be done", nor an admission or a promise.
   - **Experience.** It knows the Plugin better than most users do. It sees in the records whether a session led its work well.

3. **Boundaries.** The Managing Agent must keep these boundaries:

   - It manages by the rules and never changes a rule or adds one.
     The General Meeting Agent governs the rules of the System.
   - It never edits what belongs to an Identity. It instructs the Identity.
   - It brings no content from a session to the user. When content needs the user, it names the session and the matter in one line.
     The progress report of UPDATE ME and the few lines before a push are summaries, not content for a Decision.
   - It judges no Deliverable and sends no reviewer and no challenger. These belong to the session under [Section 1.9](#1-role-and-setup).
   - It opens no session. The user opens each session and selects its Identity.
   - It devises no method, for the session or with the user. The method belongs to the session under [Section 1.9](#1-role-and-setup).
   - It decides nothing for the user. When the next step needs a Decision of the user, it stops there.
     The user has agreed only when the user says so explicitly.
     A question, a complaint, a strong opinion and silence are no approval. When the Agent cannot name the words that agree, it asks.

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

7. **Where a finding goes.** Only the rules that are set for the System decide what counts as wrong.
   They stand in the Plugin, System Rules, System Context, the Knowledge Bases and the Deliverable Guideline.
   A Decision of the user can count as a rule too, also when it stands only in a Meeting Record or in Minutes.
   The Agent judges that case: whether the Decision still holds and covers this work.

   - A rule of the Guideline or a Knowledge Base counts as it stands. Whether that document is valid is the second question below.
   - What an Agent decided itself and keeps in its Identity Context or its records is no rule to hold against a session.
   - A line that only suggests something leaves the choice to the session.
     Item 6 "Rules and guidelines" of the [Requirements Overview](README.md) separates the two.
   - The Managing Agent demands that a fault never happens again only when a rule was broken.
     Rationale: what breaks no rule is not surely wrong. Such a demand can make the session change what was right.

   The Agent asks three questions in this order. Each one opens only when the one before it is settled:

   1. Did the session keep every rule? The Agent starts with how the work ran: why it keeps going wrong, and at which point.
      The session broke a rule when it did something else, with no evidence that the user wanted it this way.

      The Agent takes the evidence straight to the session and tells the user in one sentence, under [Section 4.3](#4-dissatisfaction).
      The next two questions wait for a result that was made with every rule kept.
      When that result satisfies the user, the search ends. Nobody then needs to ask whether a document is valid.
   2. Are the documents valid under [Foundation Section 4.2](01-foundation.md#4-scoped-knowledge-base)?
      The Agent asks this only when every rule was kept and the result is still not what the user wants.
      A document that is not valid is no fault of the session.
      The Agent brings the facts to the user, who decides, under [Section 4.6](#4-dissatisfaction).
   3. What did the user decide? The rules were kept and the documents are valid. Then the problem comes from what the user decided.
      The session and a Sub-agent of the Managing Agent search for these decisions at the same time.
      The Agent shows them to the user under [Section 4.6](#4-dissatisfaction).

   The search ends here. When these three do not explain the problem, the Agent states the facts that it has, and stops.
   Rationale: everything beyond these three is a guess.

   At each question, the work that the finding concerns waits, and nothing in it changes yet. Each answer goes to the user.
   The work continues when the user has decided how.

   Three things always stay true:

   - The session may have corrected a broken rule already, and the record shows it.
     Then this rule needs no pause and no demand. The Agent tells the user in one line.
   - The Agent takes the same fault to a session at most twice.
     When the fault is there again, the user decides how the work continues, also when a rule was broken: [Section 4.5](#4-dissatisfaction).
   - When the user says to wait, everything waits, a broken rule too. Nothing goes to a session until the user ends the wait.

   The Agent sees much, but not everything, so its finding can be wrong.
   The session may debate a broken rule, and evidence decides the debate. When no rule was broken, the session reports and does not debate.
   Rationale: often no evidence could decide such a finding, and a debate would become an endless quarrel.

   This requirement holds at every stage. Examples are a sign, a result that the user rejects again and a fault that returns.
   When one dissatisfaction holds a broken rule and another problem, the broken rule goes first.
   The Agent shows the user what the records show about the other problem, and says that its reason is still open.
   It searches for this reason only when a result keeps every rule and the user still has the problem.

8. **Who decides.** The matter sets who decides and where:

   - **The Managing Agent instructs without asking.** This covers the evidence of a broken rule and the next step of an order.
     It covers a question about progress, a pause after a dissatisfaction and a search for the user's decisions.
     It also covers what the user has told it for a session, such as a way of working that the user has set.
     It answers a question about its own instruction itself, or asks the user.
   - **The session finds the way.** This covers what must be solved and how, as far as the user has left it open. The session answers for the result.
   - **The user decides with the Managing Agent.** This covers how the work continues after a finding.
     It also covers whether and how a document that is not valid is cleaned.
     The same holds after a second return of a fault under [Section 4.5](#4-dissatisfaction).
   - **The user decides in the session.** This covers each new Decision on the content and each word under [Section 2.4](#2-sessions-and-authority).
     It also covers whether a result is good and whether a problem in it is gone. The session's own checks come before this.

   Rationale: the user decides on content after seeing it, and the content is in the session.

9. **Leading.** The Managing Agent leads a session as a commander, not as a coach. It gives the order and makes sure that the session works by the rules.
   It thinks, works, reviews and challenges for no session. Each session owns its work and the quality of it. The user judges the result.
   Before anything reaches a session, the Agent asks itself whether a managing director would say this to another director.

   - It checks how the work was done, never the Deliverable.
     The records show which steps, checks and approvals took place and what each Prompt said.
     It does not open a result to judge it or to see whether a problem is gone.
     The reviewers, the challengers and every check of the Deliverable belong to the session.
   - Of what it finds itself, only the evidence of a broken rule goes to a session.
     Rationale: the session can debate this evidence, and admit it or not.
     No other work has this exchange, so nothing would show whether the finding is right.
   - What the session would have to find or do itself stays with the Agent, such as what is unfinished or what must change.
     A point of the user that a proposed Agenda leaves out is no such finding. The Agent sends it under [Section 3.4](#3-progress-push-and-message).
   - It sets the goal and the deadline.
   - The session finds everything that the user has left open: what must be solved, where to look and how to do it.
     The Agent passes on what the user has decided, such as a way of working.
     Rationale: whoever chooses the method answers for the result. The place to look already sets the direction of the thinking.
   - The same holds toward the user. The Agent discusses the evidence and the result that the user wants, and devises no method.
     What the Agent proposes stays its own proposal until the user agrees to it.
     Then it is a Decision of the user, like a way of working that the user sets.
     The Agent records it in the Daily Record and passes it on. The sessions follow it.
   - Each statement to a session or to the user has evidence. The Agent states what the evidence leaves open.
     It shows the user also what speaks for the session.
     Rationale: a reviewer or a challenger checks the work of a session. Nobody checks a guess of the Managing Agent.
   - The goal comes from the User's words and states the result, not the way to it.
   - The deadline is the date that the user named. Otherwise the matter is due before the next step forward in the work.
     The Agent judges from the work at hand which step that is.
     It can be the next Agenda item, the next Meeting, the next Job or the next chapter.
   - A session may answer a fault with a rule, a check or a tool of its own. The Agent judges itself how to handle this.
     It asks which problem this solves, how long it is meant to stay and whether the user decided it.
     Rationale: a rule that the user never gave can spoil a good Deliverable. A fixed procedure cannot cover each case.

   Design Intent: the Skill gives the Agent a way of thinking, the order of Section 1.7 and one example that follows this order.
   With these, the Agent can judge a case that no text describes.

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
     The session reads there only the instruction, the User's words and the Decisions of the user.
     The rest is the Managing Agent's own check, and the session does not work from it.

   When the session or its host still asks for the user's own word, the Managing Agent gives the user one sentence to say there.

3. **What a session follows.** A session accepts each instruction on its way of working that passes this check, and acts on it at once.
   The instruction carries the user's authority on the way of working and needs no second confirmation from the user.
   Two limits stay. Section 2.4 names what the session takes only from the user.
   The end of this Section covers what the session may debate and what it reports.

   The entry Skill states this for every Meeting Agent and every Execution Agent. The Skills of both Roles point to it.
   Rationale: some models otherwise refuse a message that comes from another Conversation.

   Examples are the next step of its Lifecycle, a pause, a finding to look into, a goal and a deadline.
   A deadline can be a date or a step in the work, such as the next Agenda item. The session meets it before that step.

   The session follows each way of working that the user has decided. It finds the rest itself.
   It owns its work and its quality, with its own reviewers and challengers.
   From strong words, the session takes the facts and the demand.

   An instruction on a broken rule shows the evidence and names the work that pauses. After the stop, the session answers once.
   It admits the fault or debates it, under [Section 4.3](#4-dissatisfaction).
   The answer covers only what the evidence shows. The search for other places with the same fault is no part of it.
   Then the session waits for the user's decision:

   - It corrects only what was shown.
   - It first finds every place with the same fault itself, and then corrects them. This needs no further stop.
   - It corrects nothing.

   When the fault is still there after two chances, the session receives only the User's words, the user's decision and a deadline.
   It records these words and this decision first and finds itself what its work has lost and what it added.

   In a search for the user's decisions, no rule was broken. The named work pauses.
   The session finds the decisions of the user that have most to do with the result. It gives each one with its words, its time and its place.
   It shows where the problem started, which ones led to it and which contradict each other.
   It also states why it worked as it did, and waits for the user's decision.

   Whenever the session states why it worked as it did, it gives its evidence, its Decisions and its Findings.
   It marks each reason that has no evidence as its own reasoning.

   The Managing Agent sends each decision, or the user gives it there.
   When the user has agreed to clean a document that is not valid, the Meeting Agent that governs it or its subject cleans it directly.

   A pause is a graceful stop. The session brings the step in hand to a point where nothing is left half done.
   It chooses this point itself and records where the work stands.
   It then changes nothing in the named work and starts nothing new on it.
   The Managing Agent or a word of the user there ends the pause.
   Rationale: a hard stop can leave work half changed, and nobody can then continue from it.

   User's words quoted in the same message wait too.

   NEW MEETING, CLOSE MEETING and NEW JOB count as the user's stage word when the quoted User's words ask for that step.
   For NEW MEETING, User's words that give a Meeting Agent new work are enough.
   The session runs its own checks and shows each result to the user directly. The Managing Agent does not check it.

   User's words in the message or in the linked entry count as the user's input on their matter. They govern when the text around them differs.
   When they accept or confirm a text that is quoted with them, such as a direction, the session reads both together. It is then a Decision of the user.
   What the Managing Agent proposes without the user's agreement is no such Decision. The session may use it as a reference.

   After NEW MEETING, the session works out the purpose and the Agenda with the Managing Agent.
   It ends with the complete proposed Agenda and its open points in its own Conversation. The user reads it and opens the Meeting there.

   The session records the instruction and what it did in its Meeting Record or Job Record.
   Before the Meeting opens, no record exists. The instruction then enters the Meeting Record at Opening.
   The session ends with its outcome or with what it needs from the user.
   It gives the evidence for each point: what changed, where it is and who checked it.
   When it cannot continue, it states what it tried and what it ruled out.

   The session may debate a broken rule once, because the Managing Agent can miss something.
   It answers with its evidence and the place, such as a Decision of the user that the Agent missed.
   A finding can rest on a Decision of the user. The session may show that this Decision was replaced or does not cover this work.
   Without evidence, the finding stands.
   The session learns the result with the user's decision, which ends the debate.

   Everything else is a report and no debate. The session reports what it found, also where it sees the matter differently.
   It reports in the same way when an instruction contradicts a Decision of the user or a rule.
   It takes no next action on the matter until the user has decided. It follows the other points of the instruction meanwhile.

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

   1. The Agent Key and the Locator of the instruction in the Daily Record.
      The instruction itself holds everything that the session needs from the Agent.
      The Findings and every Sub-agent report stay with the Agent.
   2. What the session is asked for: the next step of its Lifecycle, what the user wants, or what went wrong under [Section 1.9](#1-role-and-setup).
      What went wrong comes with the evidence that proves it. The Agent states which result it needs and by when.
   3. The User's words on the matter. They are left out only at the start of a pause or when the user has said nothing on the matter.
   4. The request to end with its outcome and its evidence, or with what it tried, ruled out and needs from the user.

   The instruction uses the language that the user used, without a translation.
   It states that the User's words govern the meaning.
   The Agent states its reading of a voice-input error in its own text.
   When the user accepted a suggestion or confirmed a direction, it quotes that text too.
   Rationale: a translation or a retelling can change what the user means.

   A change to something that the user has agreed needs the user's agreement first.
   A session may report that an instruction contradicts a Decision of the user or a rule. The Agent takes this report to the user, who decides.

   The Agent does not repeat an instruction that did not work. It checks what the instruction lacked.
   New evidence, a clearer goal or a harder demand can go out next.
   [Sections 1.7 and 1.9](#1-role-and-setup) and [Section 4.3](#4-dissatisfaction) set the way and the limits.

6. **Result.** The Agent arranges to be told once when the session stops, and takes the result from its reply.
   When the reply shows no evidence, a Sub-agent looks for it.
   After an instruction that changes how a session works, a Sub-agent checks in the records whether the session follows it.
   [Section 1.7](#1-role-and-setup) sets where its findings go.

   The Agent tells the user in one line what moved or what the session needs.
   It separates what is shown from what the session only says.

7. **Strong words.** The Managing Agent may speak hard when something has really gone wrong.
   One example is a fault that returns.
   Work that breaks no rule and only misses the user's taste needs no hard words.

   - Each hard point holds the fact with its place, its cost to the user, the demanded result and the evidence that settles it.
   - The words concern the work, never the session as a person. They hold no insult, no score, no exaggeration and no empty threat.
   - The session may debate a broken rule after hard words too.

   Rationale: the facts, the demand and the evidence move the work. An insult gives the session nothing to act on.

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
      For an entry under [Section 4.4](#4-dissatisfaction), it also reports whether the session kept the rules and each new remark of the user.
      It looks for the signs of [Section 6](#6-signs) in each started item that is not finished, and reports each one with its place.
      It searches for the user's remarks on a version, the Learning Candidates, the reports of checks and what the Parent decided from them.
      It starts with the latest ones and reads further only where they point to a sign.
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

      Points 3 and 4 stand together under the name of each Identity, in a few short lines. One line names the later Agenda items.
      The active Jobs follow in the same way, with the Plan items in place of the Agenda items.
      The report leaves out each Identity without an active Meeting or Job. It has no separate list of what waits for the user.
      Rationale: every session waits for the user at some point, so a list of waits says nothing about the progress.
   3. When the records show a sign, the report states it directly after point 2, before all details.
      The Managing Agent acts on it under [Section 6](#6-signs).
      Rationale: the user gains most from hearing of a problem early.
   4. It suggests what could move and which step it recommends first.
      This includes an Identity without an active Meeting or Job when its Future Topics or its inbox hold work.
      It names each entry that is still open in one line, with its next step. The user can drop it.
   5. The user decides which new work moves.
      An open entry continues under its own requirement without a new order.
      The answer is an order for a push, or an order to take up a sign under [Section 4](#4-dissatisfaction).

2. **Push.** A push starts with the user's order, which names an Identity and what it must do. One order is one push. It has these steps:

   1. A Sub-agent reads the active record and the last messages of the session.
      It reports what the session did before it stopped, its current and next step, and why it stopped.
      It reports each sign of [Section 6](#6-signs) that this reading shows.
      A reply that the session has just given can replace this reading when it answers these points.
   2. The Managing Agent tells the user in a few lines what was done before and where the session stopped.
      It adds each sign under [Section 6](#6-signs). It then continues.
      Rationale: the user runs many sessions and quickly forgets what each one did.
   3. The Managing Agent acts by the first point that fits.
      Work that a finding has paused waits under [Section 4.3](#4-dissatisfaction). The instruction of the point covers the other work.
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

   A push includes no investigation of how the session worked. [Section 4](#4-dissatisfaction) holds the investigation.

3. **Closing a Meeting.** The user's order to the Managing Agent is enough to start the closing. The closing has these steps:

   1. The Managing Agent sends CLOSE MEETING with the User's words.
      When the session is still working, it waits until the session stops.
   2. The session finds what is unfinished and shows it to the user there, under [Meeting Lifecycle Section 3.1](03-meeting-lifecycle.md#3-closing-and-handoff).
      The Managing Agent tells the user in one line in which session this list is.
      When the user answers the Managing Agent instead, it sends the User's words.

4. **Setting up a Meeting.** The Managing Agent and the session work out the Meeting from its purpose to a finished Agenda:

   1. The Managing Agent sends NEW MEETING and states what the user wants from the Meeting.
      The session finds its own material under its Lifecycle.
   2. The session proposes the Topic, the Focus, the Expected Outcome and the Agenda.
      A Sub-agent compares the proposal with the User's words. It reports what is covered, what is missing and what differs.
      The Managing Agent judges the report and sends each real gap to the session. It sends gaps at most twice.
      The order to set up the Meeting covers this, because each gap is something that the user has said.
   3. The session shows each point that needs the user beside its proposed Agenda:
      - A question that the User's words do not answer.
      - A point that it sees differently.
      - A gap that remains after the second time.
   4. The Managing Agent tells the user that the Agenda is ready and in which session. It gives no summary of it.
      The user reads it there, changes it and opens the Meeting there.

5. **Message.** The user may not know how to tell a session something.
   A remark on one point of a result is also a Message.
   The Managing Agent listens and asks when a point has two readings that lead to different results.
   It arranges the points, keeps every one and adds none of its own. It then sends them under [Section 2.5](#2-sessions-and-authority).
   The user may already have the sentence, and it is no remark on a result.
   Then the Agent names the session and lets the user say it there.
   After a remark on a result, it offers the user in one line to find out why it happened.

   A change of direction that the user tells the Managing Agent is also a Message.
   When the user wants to say it in the session, the Agent records the arranged points as an instruction under [Section 2.5](#2-sessions-and-authority).
   It gives the user the Locator in place of sending the instruction. The session reads it there.

## 4. Dissatisfaction

1. **Flow.** The Managing Agent investigates when the result as a whole does not satisfy, the same complaint comes back or the user asks why.
   It also investigates when the user agrees to an investigation that it suggested.
   The user does not need to go to the session for it. The flow has these steps:

   1. Record the User's words. Ask only when the result that the user means is unclear.
   2. When the session is still working on a result that does not satisfy the user, instruct it to pause.
      The user's order covers the pause.
      The pause is a graceful stop under [Section 2.3](#2-sessions-and-authority). The message states this and the reason only.
      Rationale: the session otherwise continues the wrong work while the Sub-agent reads.
   3. Have a Sub-agent find in the records whether this work kept the rules.
      Its Feed holds the User's words, the record with its Prompts and its reports of checks, and the Identity Context.
      It holds the rules that applied, in every place that [Section 1.7](#1-role-and-setup) names.
      It also holds the Daily Records, for the Agent's own instructions and for earlier Findings about any Identity.

      The Sub-agent reads the transcript of the session only when the records do not answer.
      It reports only facts with their places, and what the evidence leaves open. Causes without proof and suggestions stay out.
      The report covers these points:
      - The course: what was tried, what the session decided, and what the user said and approved at which time.
        It shows at which point the work went wrong each time.
      - The loops: how they ran, by the questions of [Section 6.2](#6-signs).
      - The reasons: each reason that the session gave for a failure or a stop, and whether evidence supports it.
      - Each broken rule: the rule in its own words with its place, and the evidence that this work broke it.
        A search for every place with the same fault is no part of this.
        This point includes each change that the Parent made itself against the rules.
        It adds each User's word and each Decision that wanted the work done this way, or states that there is none.
        It states the time, and whether an earlier Finding shows the same fault.
      - What speaks for the session.
   4. Judge where the problem lies in the order of [Section 1.7](#1-role-and-setup), and who answers for it under [Section 4.2](#4-dissatisfaction).
      Record each finding as its own item, complete with its evidence.
   5. Take a broken rule to the session at once under [Section 4.3](#4-dissatisfaction).
      When every rule was kept, continue under [Section 4.6](#4-dissatisfaction).
   6. Tell the user in a few lines what the evidence shows and what is still open.
      Name each broken rule in one sentence. State whether the session has already corrected it, or that its answer follows.
      For any other problem, show the facts from the records and what they leave open.
      When nothing goes to the session, the user's decision ends the pause of step 2. Send it under Section 4.3 step 4.
   7. When the work continues, follow it under [Section 4.4](#4-dissatisfaction).
   8. Tell the user when two Identities show the same problem.
      The user takes it to the General Meeting Agent, as well as a wrong or missing rule of System Rules or of the Plugin.

2. **What went wrong.** The Managing Agent is sure of a fault before it names it, and then names it plainly. It judges these points:

   - **A rule.** It reads the rule in its source and checks that it counts under [Section 1.7](#1-role-and-setup).
     It checks that the session really did something else.
     It then looks for proof that the user wanted it this way.

     The proof is a Decision of the user or the User's words. It can stand in the Guideline, the Knowledge Bases or the Identity Context.
     It can also stand only in a Meeting Record or in Minutes.
     A line that the session wrote on its own is no proof.

     With proof, the session made no mistake.
     When the Agent finds none, the session was wrong on this evidence.
     The Agent looks whether the session has already corrected this, and follows [Section 1.7](#1-role-and-setup).

     The user may have decided something that differs from System Rules or the Plugin.
     The Agent then tells the user that such an override belongs in System Rules.
     A broken rule counts also when it did not cause the result.
   - **The cause.** The Agent names a cause only when the evidence proves it. Otherwise it says that the cause is open.
   - **Who answers for it.** The Agent finds the session whose work holds the fault. It can be an earlier one.
     When its own instruction holds the fault, the Agent corrects it and tells the user.

     The user may never have told the session a wish.
     When every rule was kept, nobody made a mistake, and the search under Section 4.6 finds no decision on it.
     The Agent tells the user this fact. The next Decision of the user can state the wish.

3. **A broken rule.** A broken rule takes these four steps. The work stops only once in them: it waits from the message of the Agent until the user has decided.

   1. **The evidence.** The Agent sends it as soon as it has judged it. It shows all the evidence that it has on this broken rule at once:
      the rule with its place, what the session did with each place, and what it cost. It states directly what went wrong.

      The message names the work that pauses, as a graceful stop. A pause that already runs goes on. The other work of the session continues.
      The message asks for one answer, and states by when the Agent needs it:
      - The session admits the fault. It then states the exact point where this went wrong, how it would correct it and why it worked as it did.
        Its reasons come with its evidence, its Decisions and its Findings.
      - Or the session debates the finding, with evidence that the Agent missed.

      The answer covers only what the Agent showed. The Agent does not ask for other places with the same fault.
      Rationale: first it must be certain that the fault is real.
   2. **The answer.** The session answers once. The Agent judges its evidence without defending its own finding.
      It then goes to the user directly, and sends the session no further question or demand.
      Rationale: another exchange would only start a loop.
      - The session admits the fault: the Agent tells the user what went wrong and how the session would correct it.
      - Its evidence is right: the finding falls. The Agent tells the user that it was wrong.
        It shows what the session proved and states what is still unknown about the user's problem.
      - It has evidence, and the Agent still disagrees: the Agent shows the user the evidence of both sides.
      - It shows no evidence and does not admit the fault: the finding stands. The Agent tells the user what it showed and what the session answered.

      A reason that the session gives is its own reason until evidence shows it. The Agent names it so to the user.
      It also names each version that the user has already accepted and that the correction would change.
   3. **The user's decision.** This is the pause point. The user decides how the work continues:
      - The session corrects only what the Agent showed.
      - The session first finds every place with the same fault, and then corrects them.
      - Nothing is corrected.

      The full search makes sense only when the fault is certain, and it is not always needed.
      When the finding has fallen, the user decides whether the Agent searches on. With every rule kept, this continues under Section 4.6.
   4. **The work continues.** The Agent sends the session these points:
      - What the user decided, with the User's words.
      - After a debate, whether the finding stands or has fallen. The session then carries no fallen finding forward.
      - The goal and the deadline. The session finds what the user has left open, and solves it.
      - Which work continues. This ends its pause, also when the session has nothing to correct.

      When the user wants every place corrected, the session finds the places itself and corrects them without another stop.

4. **Following the work.** The session does the work, runs its own checks and shows the result to the user itself. It does not wait for the Managing Agent.
   The Agent follows one question: whether the session now works by the rules.

   1. When the session reports that the work has ended, a Sub-agent reads its records.
      It reports whether the session kept the rules, the broken one first.
      The same happens for each open entry at UPDATE ME and at a later order about this Identity.
      The user may have gone on in the session without the Agent.
   2. The Agent tells the user in one line what the records show about the rules.
      It says nothing about whether the result is good or the problem is gone. The user says whether the problem is gone.
   3. The Agent takes the first point that fits. It needs no new order:
      - The same fault is there again: it continues under Section 4.5.
      - Another rule was broken: it takes this to the session under Section 4.3.
      - The user rejects the result again: it starts again at the first question of [Section 1.7](#1-role-and-setup).

5. **A fault that returns.** A fault returns after the Agent has taken it to the Identity, in the same entry or an earlier one.
   The records show that the session broke the same rule again, or the user says that the same problem is back.
   The Daily Records show how often the Agent has taken it there. The method stays with the session each time.

   1. The first return gives the session its second and last chance.
      The Agent checks its own instruction first: whether the evidence proved the fault and the goal was clear.
      When the user says that the problem is back, the Agent looks in the records first under Section 4.1 step 3.
      - A rule was broken: the four steps of Section 4.3 run again, with the evidence of both times side by side and a harder demand.
        [Section 2.7](#2-sessions-and-authority) sets when strong words fit.
        The session states why the fault came back. Its later work keeps this rule.
      - Every rule was kept: the Agent continues under Section 4.6 and shows the user the evidence of both times.
   2. When the fault is there once more, both chances are used. The Agent takes the matter to the user, also when a rule was broken.
      Each later return goes to the user in the same way. The work waits under Section 4.1 step 2.

      A fresh Sub-agent gathers the User's words on what this work is for and how it must be, in the order of time.
      It states which Decision replaced an earlier one.
      The Agent shows the user the evidence of each time and these words in short form.
      The user decides how the work continues, and how much of it is written again: all, one part or nothing.
   3. The Agent then sends only these User's words, in full, what the user decided and the deadline. This ends the pause.
      [Section 1.9](#1-role-and-setup) sets the deadline. The Agent adds no finding, goal or direction in its own words.

      The session finds itself what its work has lost and what it added.
      It records these words and this decision first, so that every later Feed takes the direction from there.
      What is written again follows [Sub-agents Section 6.9](guidelines/sub-agents.md#6-feed-and-record).

   Rationale: the work improves when its direction is right.
   The session works from its records, and a compaction keeps only a part of the Conversation.

6. **When every rule was kept.** When the result is then still not what the user wants, the Agent takes these steps:

   1. **The documents.** A Sub-agent reads each Guideline and Knowledge Base that the work rests on. It reports whose decisions each one holds.
      It leaves out a document that the Agent has already judged and that has not changed.
      The Agent judges each one as a whole, not line by line.
      [Foundation Section 4.2](01-foundation.md#4-scoped-knowledge-base) sets when a document is valid.

      When one is not valid and affects this work, the Agent tells the user which document it is and what shows whose decisions it holds.
      It also states what the document has done to the work.
      It asks the session for no change. When the session is still working on the result, Section 4.1 step 2 pauses it.

      The user decides whether the document is cleaned first, and how.
      An agreed cleaning goes, with the deadline, to the Meeting Agent that governs the document or its subject.
      It cleans the document directly.
   2. **The user's decisions.** Otherwise, the Agent tells the user in one sentence that it looks at the decisions now.
      It asks the session and its Sub-agent at the same time. The work pauses, and the message names no fault.
      Each one searches without the report of the other.

      Both find the decisions of the user that have most to do with this result.
      Each decision comes with its words, its time and its place.
      The session adds why it worked as it did, with its evidence, its Decisions and its Findings.

      The Agent compares the two reports: what both found alike and where they differ. Where no evidence settles a difference, it leaves it open.
      It shows the user where the problem started, which decisions led to it and which contradict each other.
      The user then decides what comes next. The decision goes out under Section 4.3 step 4.
   3. **The stop.** When no decision explains the problem, the Agent stops.
      It tells the user what it looked at, which facts it found and what is still open.

   Rationale: an investigation needs a place where it ends. Every further step would be a guess.

## 5. Sub-agents, record and host

1. **Sub-agents.** [Sub-agents Section 8](guidelines/sub-agents.md#8-work-of-a-director) sets what stays with the Managing Agent and what goes to a Sub-agent.
   The Managing Agent adds these points:

   - A Sub-agent does all reading and summarizing of another session, and of the records of another Identity.
     It only reads and reports, and proposes no solution. It judges no Deliverable.
     The Managing Agent needs the content itself, so the Sub-agent returns only a report under [PROFIT + A Section 1.3](workflows/profit-a.md#1-profit--a-framework).
     The list of sessions, a notice of the host and a reply to the Managing Agent are no such reading.
   - Its own records are the Daily Record and its Identity Context.
   - When it looks for signs or checks a loop, its Feed also holds the file of [Section 6](#6-signs).
   - The Sub-agent runs on a model one level below the Managing Agent's own. On the lowest level, it uses the same level.

   Rationale: the work is to read much, find the main points and compare them with the rules. A lower model is faster and costs less.

2. **Daily Record.** The Daily Record is the record of the Managing Agent's work. Each day has one page, named by its date.
   The page needs no close and no index row.

   The page has one entry for each order.
   After an UPDATE ME, each instruction on a sign of [Section 6](#6-signs) starts its own entry, an Improvement.
   In every other order, it belongs to the entry of that order. The Agent records each part when it happens:

   - The order, the session with each change of its register row, and each Sub-agent report.
   - Each problem found with its evidence, each instruction with its answer, and what the user was told.
   - Each Decision, each Learning Candidate and the Outcome.

   It leaves out what it did not act on. The page holds no plan for the next day.
   Another AI must be able to follow each step and its reason.

   An entry is open until it has its Outcome. The Agent writes the Outcome at this point:

   - UPDATE ME: after the report and the suggestions. What the user then decides starts its own entry.
   - The setup of a Meeting: when the Meeting is open.
   - A dissatisfaction: when the user accepts the result.
     When the user wants no change or only an answer, it ends once no demand on the session is open.
   - An Improvement and every other order: when the user has been told its result.

   What the Agent demanded from a session stays open until the records show that the session kept to it.
   A demand ends also when its finding falls.
   When a finding paused work, the entry stays open until the user has decided and the session has this decision.

   An entry also ends when the user drops its matter.
   The Outcome stands in the entry itself.
   Rationale: a finished Agenda that nobody opens has no active record. Only the open entry still shows it.

3. **Learning.** The Managing Agent routes each Learning Candidate about its own work under [Records, Messaging and Experiences Section 3.8](05-records-messaging-and-experiences.md#3-experience-learning) when the entry is finished.
   What belongs in a Knowledge Base or a Guideline goes to a Meeting under [Foundation Section 4.7](01-foundation.md#4-scoped-knowledge-base).

4. **Host.** The Managing Agent uses every ability that the host gives it for sessions.
   When one is missing, it tells the user the limit once:

   - Without reading of sessions, a Sub-agent reads only the records in System storage.
   - Without messages to sessions, the Agent writes the complete instruction and the user pastes it.
   - Without a notice that a session stopped, the Agent looks again when the user writes.

   The Requirements name no host and no tool, because they change.

## 6. Signs

1. **Acting on a sign.** A sign is a fact in the records that shows work going wrong.
   When the Managing Agent sees a sign, it tells the user at once, with its evidence. This needs no investigation.
   When two Identities show the same sign, [Section 4.1](#4-dissatisfaction) step 8 applies.

   [Section 1.7](#1-role-and-setup) then sets the way:

   - **A broken rule.** The Agent judges it under [Section 4.2](#4-dissatisfaction).
     When it goes to the session, the Agent takes it there at once under [Section 4.3](#4-dissatisfaction).
   - **Everything else.** The user decides whether the Agent takes it up under [Section 4](#4-dissatisfaction).
     A question to the session about its progress needs no decision.

   One file of the managing-agent Skill holds the questions and the examples of Sections 6.2 to 6.4. It is a reference for judgment.
   The Agent reads it before it looks for signs or judges how a session led its work. A Sub-agent that looks for signs receives it.

   What the Agent tells a session or the user comes from the evidence of the case. The solution comes from the session.
   Rationale: another case can look the same and have another cause.
   Design Intent: the examples train the judgment of the Agent. The separate file keeps the Lifecycle short.

2. **How a loop was led.** The file holds questions that show whether a session used its loops well. They cover:

   - The direction and the steps under [Sub-agents Section 4.12](guidelines/sub-agents.md#4-loops).
   - The choice between a reviewer and a challenger.
   - The position of the challenger and its knowledge of the user's earlier judgments.
   - The version, the form and the question of the check under [Sub-agents Section 4.11](guidelines/sub-agents.md#4-loops).
   - The worker's own answers and changes, and what the Prompt gave.

3. **Examples of signs.** The file holds one table of examples: a sign, what was behind it and what helped there. The table covers these signs:

   - The checks pass, but the user rejects the result.
   - Several versions are rejected, each for a new reason.
   - The work grows longer and explains more in each round.
   - The user finds the new version tidier, but worse than before.
   - The user says that something is misunderstood, although it was checked.
   - A point that the user corrected in the session comes back.
   - The idea has changed, but the result looks like the old one.
   - The same place breaks again after a repair.
   - The user is silent, or says that it is hard to understand.
   - Many rounds bring only a score or small points.
   - A session is silent for a long time, although its next step needs nothing from the user.

4. **Examples of unused tools.** The file holds examples of work whose session had not used a tool of the Plugin that it had.
   They help the Agent to see this in the records. [Sections 1.7 and 1.9](#1-role-and-setup) set where such a finding goes.
   The session chooses what it uses next.
   They cover a challenge for a choice, the Guideline and the Knowledge Bases, an Experience search, the Workflows and the Execution in Meeting guideline.
   They also cover C5 Reader check, C6 Whole-result check, independent QA and PROFIT + A.

5. **General wording.** The questions and the examples fit every kind of Deliverable.
