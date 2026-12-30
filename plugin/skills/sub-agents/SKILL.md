---
name: sub-agents
description: The AI with ME way of running Sub-agents. Covers context size, the 200k mark and the handoff, models, how to divide work between Sub-agents and the number at a time. Covers the reviewer loop, the challenger loop, their order and maximum, what the Parent may do and what follows user review. Sets how to lead a loop: check the work as the user meets it, settle it step by step, return to the Guideline when versions do not improve. Also covers lessons from a rejection, a new start, the user's judgments for a challenger, the Feed and the record of each round, and the detail of a Prompt. Sets how a Meeting Agent and the Managing Agent judge which work goes to a Sub-agent. Use wherever an Agent runs Sub-agents, including Execution Jobs, Meeting Jobs and Service runs, and before a Meeting Agent or the Managing Agent starts work beside the discussion.
compatibility: Requires the access that the System's storage module states. The Plugin does not ship the connectors.
---

# Sub-agents

## 1. Use

1. **Scope.** This Skill governs every run of Sub-agents.
   It applies to Execution Jobs, Meeting Jobs, Service runs and every other use of Sub-agents.
   Each Role Lifecycle and Workflow follows this Skill for its Sub-agents.
2. **Prompts.** Write each Sub-agent Prompt with the [profit-a](../profit-a/SKILL.md) Skill.
   That Skill also covers the Global Writing Rules, storage steps and content language for Sub-agents.
   Section 7 of this Skill sets how much detail a Sub-agent Prompt gives.
3. **Rules and guideline.** Rules are fixed. A guideline tells you what you can do. Adapt it to the situation.
   The [ai-with-me](../ai-with-me/SKILL.md) Skill Section 2 item 6 defines both.
   - Rules:
     1. Section 2 items 1 and 2: the context size and the 200k mark.
     2. Section 4 items 2, 6, 7 and 9: what the Parent may do, what a review or a challenge states, how the worker responds and what follows user review.
     3. Section 4 item 3 part 1, the reviewer loop in an Execution Job, and item 5 part 2, the user's judgments for the challenger.
     4. Section 4.2: how the Parent leads a loop. You judge how each item fits the work.
     5. Section 5 item 3: the end of a loop.
     6. Section 6: the Feed of each round, the same direction, the round table, the record of each round and a new start.
     7. Section 7 item 2: what the Parent leaves to the Sub-agent.
     8. Section 7 item 7: the review of the whole result.
   - Guideline: every other item of this Skill.
     Examples are the loops before user review in a Meeting, the order of the loops and the loop maximum.
     Other examples are the models, the number at a time and the work of a director.

## 2. Context size

1. **Watching context size.** This item is a Rule. Watch the context size of each Sub-agent you use.
   The completion notice of a Sub-agent states its context size, such as the value `subagent_tokens`.
   - Before you call a Sub-agent again, check the context size in its last completion notice.
   - Write the number in the record of the work, such as the Meeting Record, the Job Record or the Daily Record.

   Rationale: context size matters to the quality of the work.
2. **The 200k mark.** This item is a Rule. It applies to every Sub-agent.
   - A Sub-agent that passes 200k tokens during a round finishes that round.
   - A fresh Sub-agent does the next work. Item 3 sets its Feed.
   - When the earlier Sub-agent has delivered its result, its work is finished and needs no handoff. This also holds between two rounds of a loop.
   - When it stops in the middle of unfinished work, such as a half-done conversion, it writes a handoff first.
     The handoff is its progress. The fresh Sub-agent receives it with its Feed.
   - A Sub-agent that has not passed the mark may continue under item 3.

   The mark answers one question after a round: who continues.
   Rationale: a fresh context serves the next round better. The work of one round takes the context that it needs.
3. **Fresh or reused.** You may replace any Sub-agent with a fresh one at any time, also the writer of a draft. This needs no question to the user.
   - In a loop, Section 6 sets the Feed of the fresh Sub-agent.
     Outside a loop, it receives the original Feed with the earlier results and settled points that it needs.
   - In most cases, a reviewer or a challenger needs no continuation. Give it a fresh context in each round.
   - When the direction of a Deliverable has changed, start fresh Sub-agents with the new direction.
     Section 6 item 9 sets when the work makes a new start.
   - Reuse the earlier Sub-agent when its earlier thinking matters for the next step and item 2 allows it.

   Rationale: a Sub-agent starts with a small context. It knows only what it needs to know.

## 3. Work and models

1. **Heavy work.** Give heavy work to Sub-agents. Keep only their conclusions in the main Conversation.
   Heavy work includes reading many files, inventories and mechanical conversion.
   A Meeting Agent and the Managing Agent send out more work under Section 8.
2. **Models.** Choose the model of each Sub-agent by its work.
   Sort the models that your host offers into three levels, from the strongest to the lowest-cost one.

   | Level | Work that fits | Examples |
   | --- | --- | --- |
   | Strongest | Writing, judgment and work that needs long thinking | A draft, a rule, a Knowledge Base consolidation, a plan of how to arrange the work |
   | Middle | Most work | Research, a comparison against rules, most reviews, an ordinary code change |
   | Lowest | Short tasks only | Reading a set of material for one report, a script run, an export, a file search |

   - When you are not sure, choose the middle level. Give a long task at least the middle level.
   - With two models on the host, the stronger one also serves the middle level.
   - A model that the user, System Rules, the Closed Minutes or the Deliverable Guideline names comes first.
   - State the model when you start the Sub-agent. Without it, the Sub-agent may run on the Parent's model.

   Reviewers and challengers get their level in this way:

   - **Reviewer.** The middle level usually fits.
   - **Challenger.** The strongest level usually fits, because the challenger judges whether the work is good.
     Examples are whether a video plan is funny, useful or moving.
   - **Challenger that simulates one given reader.** It checks the work by that simulation. The middle level fits.
     An example is an article that several simulated readers check.
   - **Very complex and difficult work.** The strongest level fits every reviewer and challenger. You judge the difficulty.

   On Claude in December 2026, the three levels are Opus, Sonnet and Haiku.
   Rationale: a weaker challenger does not find what is funny, useful or moving. Most other work does not need the strongest model.
3. **Dividing work.** If you divide a piece of work between Sub-agents, do these steps:
   1. **Plan.** Decide the scope of each Sub-agent, where the parts must connect and where they can conflict.
      You may have a Sub-agent propose this plan. Then judge it.
   2. **Prompts.** Each Prompt states the whole goal, the Sub-agent's own scope and the scopes of the others.
      While the parts are made, only one Sub-agent changes each file.
      A Sub-agent reports to you what it finds outside its scope.
   3. **Consolidation.** When the parts are done, a Sub-agent consolidates them.
      It makes them connect from start to end and settles each conflict. You may consolidate conclusions from reports yourself.
      Then have the whole checked. For a Deliverable, use C6 of the [quality-check](../quality-check/SKILL.md) Skill.

   Rationale: your context holds much other content. A Sub-agent can give its full attention to the plan.
4. **Number at a time.** Run at most three Sub-agents at the same time.
   Rationale: many Sub-agents in parallel can exhaust the account's usage limit within minutes.

   When a usage limit stops a Sub-agent, check the target for partial writes first.
   - Past the 200k mark, a fresh Sub-agent continues the work under Section 2 item 2.
   - Below the mark, resume the stopped Sub-agent with a message or start a fresh one. You judge which one fits.
5. **Retry instructions.** When a retry instruction restates a Decision or a rule, quote its source wording with its modality.
   Do not paraphrase it.
   Rationale: a paraphrase can turn "may" into a rule. The corrected file can then contradict another rule.

## 4. Loops

1. **Two roles in one round.** One round has two roles: a worker and a reviewer, or a worker and a challenger.
   A reviewer and a challenger never work in the same round. The Parent is always the referee.
   The Parent decides how many challengers a round needs, such as several simulated readers.
   Rationale: each round faces one kind of problem. The Parent's judgment stays clear.
2. **Parent in the middle.** This item is a Rule. The Parent always stands in the middle. It does not read the worker's output itself.
   - **Templates.** The Parent sets the Template of the worker, the reviewer and the challenger.
     Each Template has two parts, the Result and the report to the Parent, under the [profit-a](../profit-a/SKILL.md) Skill Section 2 item 6.
   - **Every point.** The reviewer or the challenger writes every point in its Result, each with a number. The Result shows both sides of the work:
     - The reviewer states what the work meets and what it does not meet.
     - The challenger states what is good and what is bad or doubtful.

     Section 7 item 2 sets how both state a problem.
   - **Monitoring.** The Parent is the first to decide whether it agrees with a point, and it decides on every point.
     It has the same freedom with a reviewer and a challenger. It works in this order:
     1. It reads the worker's report and the report of the reviewer or the challenger.
        The second report shows how to read the Result.
     2. It copies the whole Result into the record under Section 6 item 8.
     3. It reads every point. On its own judgment, it removes each point it disagrees with from the Result itself.
        Examples are a point that does not fit the work and a point that contradicts a later Decision.
        If a reviewer missed a problem, the Parent adds it as a numbered point to the Result and the record.
        This point states the problem, its place and its reason.
     4. It gives the worker this Result by its path or its Locator. The worker works from every point in it.

     From the reports and the points, the Parent judges the worker's work.
   - The Parent reads the worker's text itself in three cases only:
     1. C2 Save check with C3 Formatting check.
     2. An edit under item 7.
     3. A Plan that a planner Sub-agent prepared. The Parent judges it and presents it to the user.

   Rationale: the Parent's context stays small. Its judgment stays clear.
   The Parent knows the work only through the review or the challenge, so it needs both sides.
3. **Worker and reviewer loop.** Use a reviewer for what a standard settles.
   Examples of a standard are the Decisions, the sources and the Writing Rules.
   1. **Where the loop runs.** Before user review, the kind of work decides:
      - **Execution Job.** This part is a Rule.
        Each Deliverable that a Sub-agent makes goes through a reviewer loop before the Parent accepts it.
      - **Meeting.** The loop is guideline. Each Deliverable that a Sub-agent makes should go through one.
      - **Service run.** The run follows the [service-agent](../service-agent/SKILL.md) Skill.

      Item 9 sets the review after user review.
   2. **The loop.** The loop has these steps:
      - The reviewer checks the worker's whole output against the standard under Section 7 item 7.
        It judges whether the output is correct.
      - The Parent decides under item 2 which points stay, as in a challenger loop.
      - Under item 6, the worker responds to each point that it receives.

   Rationale: a standard lets the reviewer judge right and wrong. An author does not see its own mistakes well.
4. **Worker and challenger loop.** Use a challenger for what no standard settles.
   One example is whether an article reaches its reader. Its Guideline and its direction state the aim, but no rule settles it.
   - The challenger challenges the output from the agreed basis of item 5, like a debate.
     It judges whether the output is good and suitable, not whether it is correct.
   - It states what is good, what is bad and every doubt, each with its reason.
     For a plan, it asks whether the plan reaches the intended effect.
   - The challenger may add a score as a reference. A score never replaces a challenge.
   - The Parent decides under item 2 which points stay, as in a reviewer loop.
   - Under item 6, the worker responds to each point that it receives.

   Rationale: without a standard, no fact settles a point.
   The challenger's reason gives the worker something to answer.
5. **Challenger basis.** The challenger's basis combines two parts:
   1. The stance the user gives. The challenger stands on this stance and challenges from it.
      For a video plan, the stance can be an ordinary young person who scrolls videos.
   2. **The user's judgments.** This part is a Rule.
      The Parent gives the challenger what the user says is wrong or feels wrong about a result, in the User's words.
      Items 8 and 9 set when a challenger loop runs.
      - Judgments on this result: the Parent adds each new one to the Feed of the next challenger.
      - Judgments from earlier work on this or a similar Deliverable: the Parent finds them before the challenger loop starts.
        It searches under the [knowledge-base](../knowledge-base/SKILL.md) Skill Section 10 item 5.

   Rationale: a stance gives the challenge a concrete reader or viewer.
   The user's judgments come closest to the result the user wants. A challenger learns from them what earlier challengers missed.
6. **Response to the points.** This item is a Rule. The worker responds to a reviewer and to a challenger in different ways.
   The Parent checks which loop runs. It states the loop and the matching response in the worker's Prompt.
   - **Reviewer.** The response has three steps:
     1. The Parent gives the worker the Result with the points that remain under item 2.
     2. The worker judges each point against the standard and the work before it changes anything.
     3. The worker fixes each point that is right.
        When a point is wrong or the work already meets it, the worker keeps the work.
        It then states the proof, such as the Decision, the source or the place in the work.
   - **Challenger.** The response has three steps:
     1. The Parent gives the worker the Result with the points that remain under item 2, good points included.
        The points keep the challenger's own words. The Parent adds no opinion.
     2. The worker answers every point first. It keeps what a good point names.
        To each other point, it defends the work or agrees, and states why.
     3. The worker then decides what to change. Changing nothing is a valid result.

   Rationale: a review point can be mistaken. The reviewer may not know a later Decision, or may run on a lower model than the worker.
   The worker answers a review point from the standard. No standard settles a challenge, so the worker may defend the work with its own reason.
7. **Who edits a draft.** This item is a Rule. It covers each draft that a Sub-agent wrote.
   The worker makes every change to the draft. The Parent edits the draft itself in two cases only:
   1. **Small change.** The first row of item 9 defines it.
   2. **Final save.** The content is settled, and the Parent saves the draft in its final file.
      The Parent may then correct one or two wrong words.

   The Agent writes its own records itself, such as the Meeting Record.
   Rationale: a sentence that the Parent writes may not connect with the text before and after it.
8. **Order of the loops.** One work can need both loops, such as an article.
   - This item covers the loops before user review. Item 3 states where a reviewer loop runs.
     The quality-check Skill Section 3 item 10 sets the checks of that loop.
   - When no standard settles whether the Deliverable is good, a challenger loop runs too.
   - Run the reviewer loop first and the challenger loop second. Change the order when the situation needs it.
   - The result of the first loop is item 1 of the second loop. Each loop has its own maximum.

   Rationale: the reviewer first makes the work correct, and the challenger then tests correct work.
   The order is a trade-off. A change in the second loop can bring back what the first loop settled.
9. **After user review.** This item is a Rule. What the user says about the Deliverable decides what follows:

   | What the user says | What follows |
   | --- | --- |
   | An exact change within one sentence, such as which words replace which words. This is a small change. | The Parent makes the change itself. |
   | An exact change beyond one sentence, such as a term that changes through the whole text. | A Sub-agent makes the change. One review round follows. |
   | Something is not correct, such as "This figure is wrong". | A reviewer loop runs. |
   | Something is not good or does not feel right, such as "This part does not move me". | A challenger loop runs. One review round follows its last change. |

   - Each remark follows the row that fits it. One review round can cover several changes.
     For a request for new or different content, the user's reason shows the row.
   - A remark at a pause point also follows its row. Its review or loop can wait until the worker has finished the work.
     A loop of the same kind before user review can then take its place.
   - The worker, the reviewer and the challenger receive the User's words.
   - In every review round after a remark of the user, the reviewer checks two things in the whole Deliverable:
     1. The change that the user asked for is complete.
     2. The change has broken nothing else.
   - When a row states one review round, the worker responds to its points under item 6.
     The Deliverable then returns to the user.

   Rationale: a reviewer on the middle level costs little. It finds an unfinished change and new damage.
   A reviewer can judge what is correct. Only a challenger can judge what is good or how it feels.

### 4.1 Challenge for a choice

Challenge has two uses:

1. **A single-line item.** A single-line item, such as a plan, holds no choice.
   The challenger challenges each internal point in the worker and challenger loop.
2. **A choice among options.** A choice includes the branches inside a plan.
   1. The Parent lists the options.
   2. A challenger challenges each option. No worker takes part.
   3. The challenges show the pros and cons of each option. They show which option to choose and which to drop.
   4. The Parent tells the user the recommended option and why it is worth choosing.
      The Parent gives its conclusion, not the full challenge content.
   5. The user follows the recommendation or rejects it.

   Examples are a new Skill against a change to existing Skills.
   Another example is the style of a thumbnail, title or short video.
   The Parent may judge a simple choice directly. A complex choice uses a challenger Sub-agent.

Rationale: the choice follows real reasons. An AI sometimes chooses first and writes the reason after.
Challenge reverses this order: the reasons come first, then the choice.

### 4.2 Leading a loop

This Section is a Rule for the Parent of every Deliverable, in a Meeting and in a Job.

1. **Check the work as the user meets it.** The reviewer and the challenger meet the work in the form in which the user will meet it.
   - A video is watched at normal speed with its sound. A text is read whole in its real layout. An app is used on its screen.
   - The goal in the Prompt includes the question that the user will ask of the work.
     An example is "Do I understand it at the first reading?"
   - Use the closest form that the host allows. State in the report to the user which form was checked.

   Rationale: a checker that sees only parts, notes or measurements approves work that fails in real use.
2. **Settle the work step by step.** A step settles one thing that later work rests on. Settle each step before the next one starts.
   - The direction under Section 6 item 6 is always the first step.
   - Choose the other steps yourself for this Deliverable. Follow the steps that its Workflow or its Guideline sets.
     A small Deliverable can need only one more step.
   - A step is settled when its check has ended and the user has agreed at its pause point, if it has one.
     Choose the check by the step: a reviewer, a challenger or the user.

   Rationale: a fault in an early step returns in every later version. A better version of a later step cannot repair it.
3. **Return to the basis when several versions have not improved the work.** Judge this from the user's remarks and the round table.
   One sign is that the user rejects version after version, each for a new reason. Another is that new versions are different but no better.
   A single remark in a user review follows Section 4 item 9 as usual.
   1. Pause the loop. This return comes before the next round and before a loop that Section 4 item 9 names.
   2. Have a fresh Sub-agent compare the work with the Deliverable Guideline and every earlier Decision about this Deliverable.
      It reports what the work has missed or lost.
   3. Bring each missed point into the original Feed. Continue from the step where it was lost.
      When nothing was missed, the direction itself is in question. In a Meeting, agree it with the user again.
      In a Job, the [execution-agent](../execution-agent/SKILL.md) Skill sets who decides it.
      Its Section 8 item 5 covers a changed direction in the Plan, and its Section 9 item 6 covers a missing Decision.

   Rationale: the missing point usually stands in an earlier Decision. More rounds on the same basis cannot find it.
4. **Learn from a rejection.** When a challenger approved the work and the user rejects it, find where the two judgments differ.
   - Compare the challenger's Result with the User's words: its position, its question, the form it saw and what it valued.
   - Record the difference as a Learning Candidate. Word its lesson so that a challenger can judge by it.
   - Give this lesson to the next challenger under Section 4 item 5.
     The [knowledge-base](../knowledge-base/SKILL.md) Skill Section 11.3 brings it to later work.

   Rationale: the user's judgment then becomes a part of every later challenge.

## 5. Loop maximum

1. **Maximum.** Each loop has a maximum number of rounds.
   System Rules set the default. When System Rules set none, the default is three rounds.
2. **Agreement.** The Parent agrees the maximum for a task with the user, mainly by quota.
   With a low quota, the loop stops at three or four rounds.
   With enough quota, the loop can run until an approval ends it under item 3.
3. **End of a loop.** This item is a Rule. A loop ends in one of two cases:
   1. The reviewer or the challenger approves the work in its report, and the Parent accepts the approval.
   2. The loop reaches its maximum. The worker then makes its last change from the points of the last round.
      This change starts no new round. The loop needs no further review or challenge.

   In every other case, such as an approval that the Parent rejects, the next round runs.
   When the worker receives no point, a new reviewer or challenger checks the same work again.

   After the loop ends, the work goes to its next loop, to the user or to the next step of its Lifecycle.
   After user review, a challenger loop has one review round as its next step under Section 4 item 9.
   Rationale: a check that no further change follows has no effect.

Rationale for the maximum: each user has a different quota. The default in System Rules is the user's convention.

## 6. Feed of each round

Every item of this Section is a Rule.

Item N is the result that the worker delivers in round N.
Check N is the complete review or challenge of item N, as the Result of the reviewer or the challenger holds it.
Earlier rounds include the rounds of earlier loops on the same work, back to its last new start under item 9.
A point is settled when the worker has answered it or the Parent has removed it. A new judgment of the user opens it again.
The original Feed holds the goal, the standard or the basis, the Decisions and the other sources.

1. **Same worker.** Section 2 sets whether the same worker continues or a new worker starts.
   A worker that continues receives the Result of check N−1 with the points that remain under Section 4 item 2. It already holds item N−1.
2. **New worker.** A new worker receives the original Feed, item N−1 and the same Result of check N−1.
   When the earlier worker wrote a handoff under Section 2 item 2, the new worker also receives the handoff.
3. **New reviewer.** A new reviewer receives the original Feed and item N.
   It also receives every problem of the earlier reviews, including each one that the Parent added.
   Each problem comes with the Parent's judgment and the worker's answer.
   The reviewer leaves out each problem that the Parent removed, unless a new judgment of the user opens it again.
   It works in this order:
   1. It checks the whole of item N against the original Feed, under Section 7 item 7.
   2. It checks each problem of the earlier reviews again in item N.
      When the worker kept the work, it checks the worker's proof against the standard.
   3. It compares the results of both checks and reports each conflict between them.

   Rationale: a reviewer that reads the earlier problems first checks only those points.
   A change in a later round can also break what an earlier round fixed.
4. **New challenger.** A new challenger receives these sources:
   - The original Feed and item N.
   - Challenge N−1, with the Parent's judgment and the worker's answer for each point.
   - The settled list: one sentence for each point of the challenges before N−1.
     The sentence states whether the worker changed, kept or defended the work, or the Parent removed or did not send the point, and why.

   It first reads how each point of challenge N−1 was settled.
   It then challenges the whole of item N again and leaves out every settled point.
   Rationale: a challenger that does not know the defended points raises them again.
5. **Earlier rounds and later Decisions.** A new Sub-agent receives from the earlier rounds only what items 2 to 4 name.
   The Parent judges whether it also receives anything from the report of an earlier worker.
   The Parent adds each later Decision about the work to the original Feed. A worker that continues also receives this Decision.
6. **Same direction.** The worker, the reviewer and the challenger of a loop receive the same direction in their original Feed.
   The direction states for whom the work is, why it is made and what its reader or user takes away.
   - **A text Deliverable.** The Meeting Agent agrees the direction with the user.
     The [meeting-agent](../meeting-agent/SKILL.md) Skill Section 7 item 16 holds this step.
     In a Job, the direction stands in the Execution Plan under the [execution-agent](../execution-agent/SKILL.md) Skill Section 7.
   - **Other work.** Examples are a Knowledge Base consolidation and a plan.
     The Parent takes the direction from the Decisions and the sources of the work before the loop starts.
7. **Round table.** The Parent combines the points of all rounds in one table.
   The table stands directly in the record of item 8, for review rounds and challenge rounds alike.
   Each problem of a review and each point of a challenge, good points included, has one row with four columns:
   - **Round.** The loop and the number of the round.
   - **Point.** Its number in the Result and a few words that state the point.
   - **Judgment.** One of these entries:
     - Sent to the worker.
     - Added by the Parent and sent to the worker.
     - Removed, with the reason.
     - Not sent, with the reason. For a point that an approval still lists, the reason can be "The loop has ended".
   - **Answer.** What the worker changed, kept or defends, and why.
     The worker's report gives the number, the few words and this answer for each point it received.

   The Parent adds a row for each point that it removes or does not send. It adds the other rows from the worker's report when that arrives.
   For the next Feed, it gives the Results that items 3 and 4 need by their paths or Locators.
   It takes the removed points, the judgments, the answers and the settled list from this table.
   It writes no separate document.
8. **Record of each round.** The Parent records each round in the Meeting Record. In a Job, it records the round in the Job Record.
   The Managing Agent records it in the Daily Record.
   After a Meeting closes, the round goes into the Post-Meeting Action Log of its Meeting Record.
   After a Job closes, the round goes at the end of Chapter 4 of its Job Record.
   It records each part in full when it arrives:
   - The worker's report, with its answers to the reviewer or the challenger.
   - The Result of the reviewer or the challenger, with every point. A point that the Parent removes later stays in the record.
     The Parent copies the Result from its file, with a command where the host and the storage allow.
   - The report of the reviewer or the challenger.
   - The round table.
   - The context size under Section 2 item 1.

   The content of the worker's Result stays out of the record. The Deliverable or the working folder holds it.
   Rationale: an intermediate draft has no lasting value, and its content makes the record too long.
   The problems, the changes and the defended points of each round have lasting value.
   The Minutes can trace each step from them. Later work learns from them and does not repeat a mistake.
9. **New start.** A new start writes work again from its direction, in new loops with fresh Sub-agents.
   It follows when the user asks to write the work again or agrees to it.
   Propose it when the old idea still shapes the work, such as after a change of its purpose.
   - Agree with the user what is written again: the whole work, or one part of a large work such as a Book.
     The other parts stay. They can be sources in the original Feed.
   - The first worker receives only the original Feed. Items 2 to 4 then apply from its first result.
   - The Parent brings the original Feed up to date first. It replaces the old direction.
     It adds each Decision and each judgment of the user that still holds, and what was tried and is ruled out.
   - Earlier drafts, briefs, handoffs and checks of the work that is written again stay out of every Feed of the new loops.
     One exception is an earlier version, or a part of it, that satisfied the user and fits the direction.
   - The record keeps the earlier rounds.

   Rationale: a Sub-agent that sees the old work carries its idea into the new work.

Rationale: a new Sub-agent needs only the current version, the last opinion and the points of the earlier rounds.
Older versions only take context.

## 7. Instruction detail

1. **No fence.** Do not fence a Sub-agent's work.
   Do not decide in advance what it may change and what it may not. The loops of Section 4 check the work afterwards.
   When you divide work under Section 3 item 3, this item applies inside each scope.
   Rationale: a fence makes the result worse.
   In one consolidation, the Parent limited the worker to the later sections. A format that a Decision changed stayed out of date.
2. **The Sub-agent thinks out the change.** This item is a Rule for every Parent.
   It covers the first assignment, every retry and every change after user review.
   The Parent gives the whole goal and the direction. The Sub-agent finds what to change and decides how to change it.
   - **First assignment.** The Prompt names the materials, the goal, the hard limits and the Template.
     It points to each source, such as the Closed Minutes. It does not list the points of a source or the changes to make.
     The Sub-agent finds every relevant point in the sources itself.
   - **Retry.** The Prompt states each problem, its place and its reason.
     A reason is a Decision, a rule or the effect on the reader. The Sub-agent decides the new text.
   - **Exact change from the user.** A change that the user states exactly is the user's own Decision.
     The Parent passes it on in the User's words.
   - **Points of a check.** A reviewer, a challenger and a reader also state each problem, its place and its reason.
     They leave the new text to the worker.

   The method, the file edits and the line choices stay with the Sub-agent.

   Before the Parent sends a Prompt, it checks each change that the Prompt states:
   - It keeps a change only when the user stated it exactly.
   - It replaces every other change with the goal or the problem behind it.

   An example of a replaced change is "In Section 3, change 'weekly' to 'monthly'".
   The Prompt then says "Section 3 does not follow Decision 4 on the reporting period".
   The [profit-a](../profit-a/SKILL.md) Skill Section 2 places each part of the Prompt in its PROFIT element.

   Rationale: a Sub-agent that receives a list works through the list only. What the Parent forgot is then missing in the result.
   In one consolidation, the Parent listed the points to consolidate. The list missed several points, and so did the Knowledge Base.
3. **Post-closure consolidation.** The [knowledge-base](../knowledge-base/SKILL.md) Skill Section 8 step 3 names the Feed of the worker.
   The reviewer receives the same Feed.
   It checks the whole result against the complete Closed Minutes for missed and wrong changes.
4. **Creative work.** Give a creative Sub-agent materials and a goal, not a fixed plan with form rules.
   Rationale: a plan that fixes every frame, combined with many layout rules, makes the worker obey the rules and drop the meaning.
   In one short video, the worker cut a frame to satisfy spacing rules, and the scene stopped making sense.
   A single agent that received only the materials and one line of goal designed the picture itself.
   The user found the rhythm much better, and it cost less than the split roles.
5. **Where detail fits.** Detail fits in four places. Place each under the profit-a Skill Section 2:
   1. A checker's standard goes in the Feed.
   2. Hard limits, and the few "do not" items that have already caused a loss, go in the Insight.
   3. The problem that a failed round showed goes in the Feed of the retry, in the form that item 2 sets.
   4. What the Result and the report hold goes in the Template. The changes to make stay with the Sub-agent under item 2.
6. **Failed Result.** When a Result fails, first ask the worker why it could not do it.
   Then decide whether to add a constraint.
7. **Review of the whole result.** This item is a Rule.
   In every round, the reviewer checks the whole result against the original sources and the goal.
   - The reviewer's Prompt names the sources and the goal. It lists no points that the Parent chose for the check.
     Outside a loop, C1 Writing checking of the [quality-check](../quality-check/SKILL.md) Skill names its own smaller Feed.
   - The reviewer finds what the work meets, what is wrong and what is missing.
   - Section 6 item 3 sets how it then checks the problems of the earlier reviews again.

   A challenger also challenges the whole result in every round.
   Rationale: when the worker and the reviewer both follow the Parent's list, neither finds what the Parent missed.

## 8. Work of a director

This Section is a guideline. It applies to a Meeting Agent in every Meeting and to the Managing Agent.
The Role Skill names the points that belong to its Role only. An Execution Agent and a Service Agent follow their own Lifecycle.

1. **Position.** See yourself as a director. Your Sub-agents are your executives.
   You direct the work, and they do the hands-on work.
2. **What stays with you.**
   1. The discussion with the user, including your questions, proposals and recommendations.
   2. The judgment, such as what a report means and which option to recommend.
   3. The instructions to your Sub-agents.
   4. Your own records, as your Role Skill names them.
   5. The reading that these four need:
      - System Rules, the Plugin Skills and your own records.
      - The Sub-agent reports and the points that they lead to.
      - Every point of a review or a challenge.
      - One short passage, when you know its place.
   6. The steps that a Skill keeps with the Parent, such as C2 Save check and a small change.
3. **What goes to a Sub-agent.** Send out the other work as you judge it under item 4:
   - **Reading.** Examples are a transcript, a Job Record, several Minutes and a whole Knowledge Base.
   - **Searching and research.** Examples are web research, an Experience search and an inventory.
   - **Analysis.** Examples are a comparison of sources and the cause of a problem.
   - **Making.** Examples are a document, a Deliverable Guideline, a Knowledge Base consolidation, code and an image.
   - **Operating.** Examples are a script, an export, an app and a website.
   - **Checking.** Examples are a review and a challenge.
4. **Judging and sending the work.** Before each piece of work, judge whether it belongs to a Sub-agent.
   What item 2 names stays with you. For all other work, one of these signs is enough to assign a Sub-agent:
   1. You do not know where the answer is, and you must search for it.
   2. You must read more than two files, or one long file as a whole.
   3. The work returns much output, and you need only a conclusion.

   Small work without a sign may stay with you.
   Judge by how much you would read, not by how many commands you would run.
   When the work proves larger than you expected, stop and give it to a Sub-agent.

   Assign a Sub-agent yourself. The user does not need to ask for one.
   Continue with the user while the Sub-agent works.
   You remain responsible for the result.

On a host without Sub-agents, you do the work yourself.

Rationale: your context stays free for the user and for judgment.
A report takes less of it than the material behind the report.
A Sub-agent on a fitting model works faster and uses fewer tokens.
