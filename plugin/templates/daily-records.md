# 01 Daily Records

## Operating Guide

1. **Purpose.** Each Daily Record holds what the Managing Agent did on one day.
   It shows what moved, what went wrong, what was demanded and with what outcome.
   Another AI can follow each step from it.
   A session also checks an instruction of the Managing Agent against it.

2. **Names.** It resides in the Managing Agent's identity folder. Each day has one page, named by its date in the user's local time.
   The folder is `01-Daily_Records/`. This Operating Guide is `00-Operating_Guide.md`. Each page is one file.
   An example page name is `2026-12-29.md`. The date is the key of the page.

3. **Metadata.** Each Daily Record identifies:

   - Date.
   - Identity.
   - Role.
   - Opening Time.

4. **Sections.** Each new page starts with these two Chapter headings:

   1. Day Information.
   2. Work Log.

5. **Formatting.**
   Use Markdown under the Documents rule of System Rules. Each new day is a new file.

   Chapter 1 holds the Metadata items.
   Chapter 2 is chronological. It has one entry for each order of the user and one for each Improvement.
   Each entry is one numbered Section. Its heading names the Identity and the matter.
   An example is "2.1 book-meeting: set up the Meeting on Chapter 3".
   An UPDATE ME concerns every Identity. Its heading is "UPDATE ME".
   An entry holds these parts, each with its time. Leave out a part that did not occur.
   User's words are the complete text of the user on the matter, exactly as given.

   1. **Order.** Update, Push, Message, Dissatisfaction or Improvement, with the User's words.
      An Improvement follows a sign that an UPDATE ME showed.
      Examples are a broken rule, a sign that the user wants taken up and a question about progress.
      It links the entry of that UPDATE ME.
   2. **Session.** The session and its Meeting Record or Job Record, linked by Locator.
      It also names each change of the session's row in the session register.
   3. **Sub-agent work.** Each run with its assignment, model, context size and report.
   4. **Finding.** Each problem with its complete evidence and its effect, and which session answers for it.
      The session reads this item without the Sub-agent report.
      It states where the problem lies: a broken rule, a document that is not valid or the user's decisions.
      While a broken rule stands, any other problem has only its facts here.
      When none of them explains the problem, it states what was looked at and what is still open.
      It names a cause only with the evidence that proves it. Otherwise it states that the cause is open.
      For a broken rule, it states whether it goes to the session or that the session has already corrected it.

      For each new result that the Managing Agent has checked, it states what the evidence shows.
      This covers whether the fault is gone and whether what the user asked for is there, as far as evidence can show it.
      The user judges the rest, also whether the result is good.
   5. **Instruction.** The full text of each instruction, the session that received it and its answer.
   6. **Answer.** What the user was told, such as a suggestion or the reason for a result.
      After a session has reported on a finding, it states what came out. Part 7 then holds what the user decided to do next.
      After a debate, it states whether the finding stands, has fallen or is left to the user, and why.
      For the user's decisions, it states which ones have most to do with the result, where the problem started and which contradict each other.
      This covers what the investigation and the session's report found alike and where they differ. A reason of the session is marked as its own.
   7. **Decision.** Each Decision of the user on this matter, with its User's words and Rationale.
   8. **Learning Candidate.** What happened, the User's words and the lesson.
   9. **Outcome.** What moved, changed or was reported, with the Locator of the result. It is written last and ends the entry.
      An entry without an Outcome is open. Its Outcome can come on a later day.

   The setup of a Meeting repeats parts 3 and 5 until its Agenda is ready.
   Write each Finding, each Decision and each Learning Candidate as one numbered item.
   Mark each Finding and each Decision "User agreed" or "Agent's own", as the first bullet below it.
   Mark the lesson of each Learning Candidate in its own bullet.
   Do the same for each part of a Decision that the user has not agreed to.
   Global Communication Rules Section 2 item 10 defines the marks.
   Write its details, User's words and Rationale below it as indented bullets.
   Align each bullet with the start of the item text.

   Write structure in English. Keep content in the content language that Global Communication Rules Section 2 sets.
   Write each time in the System Rules date and time format.

6. **Local QA criteria.** Check these points when an entry ends:

   1. The entry starts from an order of the user or a sign that an UPDATE ME showed. It has its Outcome.
   2. Each instruction was recorded before it was sent. It uses the user's language.
      It holds the User's words. They are left out only at the start of a pause or when the user has said nothing on the matter.
   3. Each Finding, each Decision and each lesson has its mark. So has each part of a Decision that the user has not agreed to.
      Each Finding has its evidence and its effect. It has a proven cause, or states that the cause is open.
   4. Each Sub-agent run has its report as content.
   5. Each dissatisfaction has its answer to the user.
      When a finding paused work, the user decided how this work continues or dropped the matter.
      Each Decision of the user has an explicit approval or the user's own statement.
      Each demand on a session has the check of its result, or its finding has fallen.
   6. The entry holds only what the Managing Agent acted on.

   Daily Records need no Global Writing Rules document QA and no Quality Checklist.
