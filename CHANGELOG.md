# Change log

To update, reinstall the whole plugin folder from a chosen commit ([INSTALL.md](INSTALL.md), Section 6). Updating itself changes none of your records. Since 0.35.0, your Agent may rename some older pages when it next uses them, and tells you (see 0.35.0).

Some version numbers were never used, such as 0.40.0.

## 1.2.0 (2027-01-01)

**After you update:** your System keeps working and your files stay as they are. Open a Meeting with your General Meeting Agent for a **Calibration**. It is a small one.

### Changed

- **Your Managing Agent leads as a managing director.** It shows a session the evidence. It says what went wrong and sets a goal and a deadline. The session finds what to solve and how, and answers for the result.
- **One question decides whom it goes to first:** did the session break a rule, with no evidence that you wanted it this way? If yes, it takes the evidence straight to the session and tells you. If no, it shows you the evidence and discusses it with you first. When you say to wait, everything waits, a broken rule too.
- **The work that a finding concerns pauses, with or without a broken rule.** The session stops gracefully, with nothing left half done, and changes nothing in it yet. It finds out what must be solved and how, and reports this with its reasoning and evidence. You then decide how the work continues. When the session has already corrected a broken rule itself, that rule needs no pause, and you hear it in one line.
- **You hear what two independent views show.** When no rule was broken, the Managing Agent compares the session's report with its own investigation. It tells you what matters for your problem: what both found alike and where they differ.
- **The rules have four layers:** the Deliverable Guideline, the Knowledge Bases, System Rules and the Plugin. A Decision of yours can count too, also when it stands only in a Meeting Record or in Minutes. The Knowledge Bases are new here.
- **A session may debate a broken rule, with evidence.** The Managing Agent can miss something. When the session is right, the Managing Agent goes straight to you and says that it was wrong. The session learns this with your decision. When the session shows no evidence, the Managing Agent demands once more: the evidence, or else the exact point of the fault and how to correct it. When both have evidence and still disagree, you see both sides. You hear how each debate ended, and the work waits until you decide.
- **It no longer suggests a method,** to you or to the session. With you, it discusses the evidence and the result that you want. A way of working that you set still goes to the session.
- **It tells you and the session only what the evidence shows.** It says what is still unknown and makes no guess. What the session reads in the Daily Record follows the same rule.
- **It takes the same fault to a session at most twice.** The second time, it shows the session the evidence of both times and demands more. When no rule was broken, it still asks you first. If the fault is there once more, it brings you the evidence, and you decide how the work continues.
- **It no longer judges whether a new version is better.** It checks what evidence can show. Examples are whether a broken rule is corrected and whether what you asked for is there. You judge matters of taste and whether the version is good.
- Its examples of signs are now only a reference for its own judgment.

### Your files this version concerns

| Your file | What differs |
| --- | --- |
| Daily Record guide | A Finding holds its complete evidence, so the session can read it alone. It names a cause only with proof, or states that the cause is open. It states whether it goes straight to the session or to you first, or that the session has already corrected it. A checked result states what the evidence shows, and you judge whether it is good. After a debate, the Answer states whether the finding stands, has fallen or is left to you, and why. An Answer on any other finding states what matters from the investigation and the session's report. After each report of a session on a finding, you decide how the work continues, also after a debate. An instruction leaves out your words only at the start of a pause or when you have said nothing on the matter. Each demand on a session has the check of its result, or its finding has fallen. |

## 1.1.1 (2026-12-30)

**After you update:** your System keeps working and your files stay as they are. After 1.1.0, this version needs no Calibration. From an earlier version, follow the note of 1.1.0.

### Changed

- **When a usage limit stops a Sub-agent,** your Agent judges whether to resume it or to start a fresh one. Past the 200k mark, a fresh one always continues the work.

## 1.1.0 (2026-12-30)

**After you update:** your System keeps working and your files stay as they are. Open a Meeting with your General Meeting Agent for a **Calibration**. It is a small one.

### Added

**Your Managing Agent now manages, not only passes messages on.**

- It judges from your records, the work and your own words. A session that says "done" or "it cannot be done" must show it.
- At `UPDATE ME`, it tells you near the top when the records show that work is going wrong, with the likely cause. The rest of the report is short. It has a broken rule corrected right away. For everything else, it suggests a method and waits for your answer.
- It knows the methods of the Plugin and checks whether a session used its reviewers and challengers well. When work is stuck, it suggests what to try and asks you first.
- After each correction and each method you agreed to, it has the next version checked before it sends you there, in the form in which you will see it. The direction must be right, the problem solved and the whole better than before.
- When the same fault returns after a correction, it rebuilds the direction from your own words. You confirm it, and how much of the work is written again. The session records the direction, so that it lasts after a compaction, and a fresh writer works from it.
- It can use strong words when something has really gone wrong. Each one comes with evidence and concerns the work.
- It asks you before a new method. You decide on the content in the session itself.

### Changed

- **Checks see the work as you will.** A reviewer or a challenger watches the video, reads the whole text or uses the app.
- **Work is settled step by step,** starting with who it is for and why. The next step starts when the one before it is settled.
- **When several versions do not get better,** your Agent stops. It goes back to the Guideline and your earlier decisions to find what was missed.
- **When the old idea still shapes the work, your Agent proposes a new start.** You decide how much is written again. A fresh writer then works from the direction and does not see its old drafts.
- **A fresh Sub-agent can take over at any time,** also as the writer, without a question to you. After the 200k mark, the earlier one writes a handoff only when it stops in the middle of unfinished work. Its report can tell your Agent what matters in the work and why, and your Agent decides what to pass on.
- **When a challenger approves and you do not,** your Agent finds the difference and saves it as a lesson for the next challenger.
- Your Meeting and Execution Agents accept an instruction of the Managing Agent, once they have checked where it comes from. They still take from you what only you can give, such as confirming an Agenda or saying OK.
- The index links the Meeting Record and the Minutes of each Meeting, in two columns of one table.

### Your files this version concerns

| Your file | What differs |
| --- | --- |
| `01-Index.md` of each Meeting Agent | The Meetings table has a column for the Meeting Record and one for the Minutes. The Calibration adds the missing links to your existing rows. |
| `01-Index.md` of each Execution Agent | Small guide fixes. |
| Daily Record guide | Clearer page name. A new result after a correction or an agreed method has its check in the entry. Each instruction on a sign that `UPDATE ME` showed has its own entry. |

## 1.0.2 (2026-12-30)

**After you update:** your System keeps working and your files stay as they are. This version needs no Calibration.

### Changed

- You keep one conversation with your Managing Agent. It no longer asks you to start a new one each day.
- The Managing Agent starts a new page in its Daily Record on each new date, by your local time. It can read the pages of earlier days at any time.

## 1.0.1 (2026-12-29)

**After you update:** your System keeps working and your files stay as they are. This version needs no Calibration.

### Changed

- Your Agent is the first to decide on every point of a reviewer or a challenger, also in a writing check of a Sub-agent's draft. It may disagree with either on its own judgment. The worker then receives the points that remain.
- A later reviewer leaves out the problems that your Agent removed, unless you raise them again. Each later decision of yours about the work reaches the worker and the next reviewer or challenger.
- Your Agent can add a problem that a reviewer missed. It can also reject the approval of a reviewer or a challenger. The loop then runs another round, up to its maximum.
- After a long conversation is compacted, your Agent always reads its Skills, System Context, System Rules and its Identity Context again. It decides itself whether to read its current record again, and how much of it.

## 1.0.0 (2026-12-29)

**After you update:** your System keeps working and your files stay as they are. Open a Meeting with your General Meeting Agent for a **Calibration**. It is a small one.

### Added

**The Managing Agent, an optional new Role for a GitHub System.** It acts as the managing director of your Identities.

- Say `UPDATE ME` to see at once how many Meetings are active, which ones, and which Agenda item each has reached. The important results so far and what is still to do come next, then the active Jobs. It then suggests what could move and names its own unfinished matters.
- Tell it which Identity must do what. It finds where that session stopped, reminds you what was done before and gives the next step.
- For a new Meeting, it works out the Agenda with the session. You read the Agenda in that session and open the Meeting there.
- Tell it what you do not know how to say to a session. It arranges your points and sends them in your language, with your own words beside them. It also passes on a remark on one point of a result, and offers to find out why it happened.
- Tell it what does not satisfy you. It looks for the cause and tells you. When the session broke a rule, it has that corrected at once and tells you in one sentence. When a cause lies elsewhere, it tells you where it thinks the problem lies, and you decide.
- It never changes a rule and never edits an Identity's work.
- You still confirm an Agenda, say `PROCEED EXECUTION` and review results in the session. A Meeting closes only on your order, which you can give to the Managing Agent.
- It keeps one Daily Record for each day it acts.
- It works fully where a session can read and message other sessions. Elsewhere it writes the instruction for you to paste.

To get one, ask your General Meeting Agent in a Meeting.

### Changed

- Your other Agents follow the Managing Agent on their way of working, once they have checked where each message comes from.
- Each Meeting Record shows one progress line below each started Agenda item, so you and your Agents see quickly where a Meeting stands.
- When you close a Meeting and drop everything unfinished in general words, your Agent first lists what would be lost and asks once.
- If your Agent divides a piece of work between Sub-agents, it plans the parts and how they come together. The parts are then consolidated, so that they connect and do not conflict.
- The 200k mark only decides, after a round, whether the same Sub-agent may continue or a fresh one takes over. One piece of work may use more.
- For each Sub-agent, your Agent now sets what the result holds, where it goes and its format, and what the report back must say. When it needs the content itself, such as from reading records, everything comes back in the report.
- A reviewer or a challenger writes every point in its result, and your record keeps that result in full. Its report shows your Agent which points to read. Your Agent removes the unreasonable ones, and the writer receives the rest.

### Your files this version concerns

| Your file | What differs |
| --- | --- |
| `System_Context.md` | The guide names the new Role and what its registration allows. |
| Meeting Record guide | Each started Agenda item has one progress line. Each review or challenge round keeps the full result of the reviewer or the challenger. |
| Job Record guide | Each review or challenge round keeps the full result of the reviewer or the challenger. |

## 0.42.0 (2026-12-28)

**After you update:** your System keeps working and your files stay as they are. To bring them up to date, open a Meeting with your General Meeting Agent for a **Calibration**.

### Calibration

- Until then, other Meeting and Execution Agents mention it in one line and carry on.
- It covers every Identity whose folder still exists. You see what differs and decide. What you added stays; rules of your own that you keep are also written into System Rules.
- In version X.Y.Z, a higher X (very big change) or Y (changes to guides in your files) calls for a Calibration. Z alone (behaviour, wording, fixes) does not.

### Your files this version concerns

The names are those of a GitHub System. In Google Drive, look for the matching Doc.

| Your file | What differs |
| --- | --- |
| `System_Rules.md` | New rule for retired Identity folders (kept by default). Notes on overriding the Plugin. |
| `System_Context.md` | New line for your calibrated version. Retired folders now follow System Rules. |
| Every `00-Identity_Context.md` | New meaning for Important Learning. Meeting and Execution Agents also get Chapter 7, Operating References, for the references kept in Chapter 1. |
| `01-Index.md` | Small guide fixes. |
| Meeting Record guide | Findings are recorded at once, review rounds are saved, and work after closing is logged. |
| Job Record guide | Review rounds are saved, and a closed record takes new entries at the end. |
| Minutes guide | Where check results go, and what to say about each review loop. |

### Changed

**Every rule in the Plugin is now a default.** To change one, add your own rule to System Rules. It wins, and updates leave it alone.

**Your Meeting Agent**

- Works like a director: it talks with you and judges, and sends hands-on work to Sub-agents without being asked.
- Records each finding and decision as it arises, Sub-agents' findings included.

**Reviews and challenges**

- Before a text is written, you agree who it is for, why, and what the reader takes away.
- In a Job, each Deliverable a Sub-agent makes must go through a reviewer loop. In a Meeting, it should.
- Where no standard settles whether work is good, a challenger tests it too, knowing what you found wrong before.
- The writer may show why a reviewer is wrong, or defend its work against a challenger.
- A loop ends on approval or at the round limit, where the last changes get no further check.

**Your change requests**

- The main Agent edits a draft itself when you give the exact change within one sentence, or to fix a word or two at the final save.
- Other changes go to a Sub-agent, followed by a review or a challenge.

**Sub-agents**

- They get the goal and the problem, and work out the changes themselves.
- Your Agent picks each model itself. As a guide, at most three run at once.
- One that passes 200k tokens finishes its round, then hands over to a fresh one.

**Learning and records**

- After a long conversation is compacted, your Agent reloads its rules and current record. On hosts that run Plugin hooks, a reminder prompts it.
- A lesson goes to one kind of Deliverable, one Identity or every Identity. Tool errors are no longer lessons.

### Removed

- Rules that only the Plugin's author needs.

## 0.41.0 (2026-12-05)

### Changed

- Sub-agents get clearer briefs with more room to think: what to produce, why, and all the material. Step-by-step detail is kept for a few cases, such as limits that must not be broken or a specific mistake to fix.
- Your main Agent no longer reads a Sub-agent's work itself. It judges the work only through the Sub-agents' reports.
- A reviewer checks whether the work is correct. Every reasonable problem it finds must be fixed.
- A challenger checks whether the work is good and suits you.
- Usually each round gets a fresh reviewer or challenger. A Sub-agent that does the work and grows very long writes notes for a fresh one to carry on.
- When a Sub-agent updates a Knowledge Base or Guideline after a Meeting, it gets the whole page, and a separate reviewer checks the result.

## 0.39.0 (2026-12-01)

### Added

- A `sub-agents` Skill that brings the rules for running Sub-agents together.
- Work with a standard to meet goes back and forth between a worker and a reviewer. Work without one gets a challenger.
- A challenge step when there is a choice between options or plans.
- A limit on the rounds, three by default. Your Agent can agree another limit with you, mainly based on your quota.

## 0.38.0 (2026-11-30)

### Changed

- A conversation starts by finding where your System is stored: from your Project instruction, or by asking you to choose Google Drive or GitHub.
- On GitHub, you review drafts through a link to the saved version. A Google Doc review copy is made only when you ask.
- On GitHub, Google access is checked only when you need assets or a review copy.

## 0.37.0 (2026-11-30)

### Added

- A `quality-check` Skill with six named checks. Your Agent runs the ones a step requires and proposes others for you to confirm.
- Check results are saved in the Meeting Record or Job Record.
- Your Agent checks which Plugin version it is running, without asking you.

### Changed

- A question or a narrow answer from you no longer counts as approval.
- Several proposals are listed first, one line each, so you can decide quickly.
- For design work, you first choose from a few simple options. Then you see the images.
- `workflow-qa` now covers only independent QA.

## 0.36.0 (2026-11-30)

### Changed

- On GitHub, review copies and assets such as images and subtitles live in your Agent's own folder in Google Drive. Your records link to the assets.
- A review copy goes to the trash once the agreed changes are saved to GitHub.

## 0.35.0 (2026-11-29)

### Added

- GitHub as a second home for your System, beside Google Drive. You choose one for the whole System.

### Changed

- In an existing Knowledge Base folder, your Agent renames the `00 Index` page to `00 Operating Guide`, and its `Knowledge Bases` chapter to `Index`. It tells you in one line.
- In an existing Google Drive System, a `Google System Rules` Doc is renamed to `System Rules` in the same way.

## 0.34.0 (2026-11-26)

### Changed

- A Meeting can make a Deliverable as soon as its Deliverable Guideline exists. Without one, you first discuss what the Guideline should say, and a later Meeting makes the Deliverable.
- A new Identity gets a short, simple Scope. The details come from its own Meetings.
- When an Identity knows nothing about its Scope yet, your Agent can start by collecting information with you.

## 0.33.0 (2026-11-24)

### Added

- An `execution-in-meeting` guideline: a suggested way to make a Deliverable in a Meeting. Your Deliverable Guideline comes first.

### Changed

- Making a Deliverable is now an ordinary Agenda item. When you confirm the Agenda, the work starts.
- A reviewer Sub-agent in a Meeting is now recommended instead of required.

### Removed

- The separate execution Meeting and its MJ numbers. Every Meeting is numbered the same way.

## 0.32.0 (2026-11-23)

### Added

- Meeting Jobs: a Meeting Agent can produce a Deliverable with its own Sub-agents, in a separate execution Meeting with MJ numbers. Their reports are kept in the Meeting Record.

### Changed

- A Meeting Agent keeps an inbox message until its matter is on the Agenda or in Future Topics, or you say it is not needed.

## 0.31.0 (2026-11-18)

This release was first numbered 0.30.0.

### Added

- Job Records keep what matters: Sub-agent reports, research and useful points from your discussion.
- Temporary working files are cleaned up after the work is safely saved. You are asked which shown candidates to keep before they are deleted.

## 0.29.0 (2026-11-17)

### Added

- The Service Agent, which runs scheduled or event-triggered work without you.

Earlier versions are not listed.
