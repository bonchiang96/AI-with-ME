# Sub-agents

Return to the [Requirements Overview](../README.md).

## 1. Nature and use

1. **Scope.** This module governs every run of Sub-agents.
   It applies to Execution Jobs, Meeting Jobs, Service runs and every other use of Sub-agents.
   Each Lifecycle and Workflow follows this module for its Sub-agents and holds only a pointer to it.
   Rationale: one definition in one place under the Single Lifecycle rule in [Requirements Overview Section 2.11](../README.md#2-binding-non-functional-requirements).

2. **Prompts.** Each Sub-agent Prompt uses the [PROFIT + A Framework](../workflows/profit-a.md).
   [Section 7](#7-instruction-detail) sets how much detail a Sub-agent Prompt gives.

3. **Rules and guideline.** Rules and guidelines follow [Requirements Overview Section 1.6](../README.md#1-framework-definition).
   - Rules: Section 2.1.
   - Guideline: every other requirement of this module.
     The guideline includes the loops, the challenge for a choice and the loop maximum.
     It also includes the Feed of each round, the 200k mark, the worker handoff and the instruction detail.
     The Agent may adapt the guideline to the situation.

4. **Packaging.** The Plugin packages this module as the sub-agents Skill.

## 2. Context size

1. **Watching context size.** This requirement is a Rule. An Agent that uses a Sub-agent must watch the Sub-agent's context size.
   Rationale: context size matters to the quality of the work.

2. **Fresh Sub-agent.** A Sub-agent whose context passes 200k tokens finishes its current piece of work.
   Before its next piece of work, the Agent starts a fresh Sub-agent. A worker writes a handoff first under Section 2.3.
   In a loop, the fresh Sub-agent takes over with the Feed under [Section 6](#6-feed-of-each-round).

3. **Fresh or reused.** Starting a fresh Sub-agent for each step or round is fine.
   - In most cases, a reviewer or a challenger needs no continuation. It gets a fresh context in each round.
   - The worker's context size decides whether the worker continues.
     A worker that passes 200k tokens during one piece of work continues to the end of that work.
     Before the next round starts, the Agent checks the worker's context size.
     When it is over 200k tokens, the worker must write a handoff first. The Agent then starts a fresh worker.
     The fresh worker receives the original Feed and the handoff. The handoff is the progress.
   - The Agent starts a fresh Sub-agent when the next step needs none of the earlier work.
     Outside a loop, it carries the earlier Sub-agent's progress into the new Sub-agent's Feed.
     The progress is its results so far and the points it settled.
   - The Agent reuses the earlier Sub-agent when its earlier thinking matters for the next step.

   Design Intent: a Sub-agent starts with a small context. It knows only what it needs to know.

## 3. Work and models

1. **Heavy work and models.** The Agent gives heavy work to Sub-agents and keeps only their conclusions in the main Conversation.
   Heavy work includes reading many files, inventories and mechanical conversion.
   The Agent chooses each Sub-agent's model by the difficulty of its work.
   Reading, export and script runs fit a low-cost model.
   Writing a Plugin or a specification, Strict Mode review and design judgment need a stronger model.

2. **Reviewer and challenger models.** A reviewer or a challenger usually fits a lower-end model. The topic decides.
   Rationale: a reviewer or a challenger usually has less complex thinking to do.

3. **Number at a time.** The Agent starts at most two or three Sub-agents at a time.
   When a usage limit stops a Sub-agent, the Agent first checks the target for partial writes.
   It then resumes the stopped Sub-agent with a message instead of starting a new one.
   Rationale: many Sub-agents in parallel can exhaust the account's usage limit within minutes.

4. **Retry instructions.** A retry instruction that restates a Decision or a rule quotes its source wording with its modality.
   It does not paraphrase it.
   Rationale: a paraphrase can turn "may" into a rule and make the corrected file contradict another rule.

## 4. Loops

1. **Two Sub-agents in one round.** One round has two Sub-agents: a worker and a reviewer, or a worker and a challenger.
   A reviewer and a challenger never work in the same round. The Parent is always the referee.
   Rationale: each round faces one kind of problem. The Parent's judgment stays clear.

2. **Parent in the middle.** The Parent always stands in the middle. It does not read the worker's output itself.
   The worker's Template has two parts: the actual output and the report to the Parent.
   The Parent reads only the worker's report and the report of the reviewer or the challenger.
   The reviewer's report states whether the work is correct. The challenger's report states whether the work is good and suitable.
   From these reports, the Parent judges the worker's work.
   Rationale: the Parent's context stays small. Its judgment stays clear.

3. **Worker and reviewer loop.** A reviewer is used when a standard exists.
   The reviewer checks the worker's output against the rules, guidelines and criteria, such as the Decisions and the Writing Rules.
   The reviewer judges whether the output is correct.
   The Parent judges whether each point of the reviewer is reasonable. It checks the reviewer's report under [Quality Section 1.2](../06-quality.md#1-quality-checks).
   The worker must fix each reasonable point. The reviewer then reviews the fixed work.
   The loop runs until the work is correct, within the loop maximum under [Section 5](#5-loop-maximum).
   Rationale: a standard lets the reviewer judge right and wrong.

4. **Worker and challenger loop.** A challenger is used when no standard exists.
   The challenger challenges the output from the agreed basis under item 5, like a debate. It states what is good and what is bad.
   It judges whether the output is good and suitable, not whether it is correct.
   The challenger raises every doubt with its reason.
   For a plan, it asks whether the plan reaches the intended effect. It names each point that seems to fall short and states why.
   The Parent judges each point:

   1. A good point: whether it is truly good and truly suitable.
   2. A bad point: whether it is truly bad or truly unsuitable.
   3. A doubt: whether it is real.
   4. A nonsensical point stops at the Parent.

   The Parent sorts out which points go to the worker. A point with reason can go to the worker.
   The worker defends each point with an answer, or modifies the work. It works mainly on the bad, unsuitable and doubtful points.
   The loop runs within the loop maximum under [Section 5](#5-loop-maximum).
   Rationale: without a standard, no fact settles a point. The Parent judges whether it has reason.
   The challenger's reason gives the worker something to defend or modify.

5. **Challenger basis.** The challenger's basis combines two parts:

   1. The stance the user gives. The challenger stands on this stance and challenges from it.
      For a video plan, the stance can be an ordinary young person who scrolls videos.
   2. The user's extra judgment, when the user has it. It is added to the challenger's Feed.
      Examples are the relevant earlier Experiences, Knowledge Bases and Minutes.

   Rationale: a stance gives the challenge a concrete reader or viewer.
   The user's earlier judgments come closest to the result the user wants.

6. **Challenge for a choice.** Challenge has two uses:

   1. A single-line item, such as a plan, holds no choice.
      The challenger challenges each internal point in the worker and challenger loop.
   2. A choice among options includes the branches inside a plan. It follows these steps:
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

## 5. Loop maximum

1. **Maximum.** Each loop has a maximum number of rounds.
   System Rules set the default under [Foundation Section 2.4](../01-foundation.md#2-governance-resources-and-dependencies). When System Rules set none, the default is three rounds.

2. **Agreement.** The Parent agrees the maximum for a task with the user, mainly by quota.
   With a low quota, the loop stops at three or four rounds.
   With enough quota, the loop can run until the reviewer finds no problem.

3. **Reaching the maximum.** When the loop reaches its maximum without a pass, the user decides whether to continue and how.

Rationale: each user has a different quota. The default in System Rules is the user's convention.

## 6. Feed of each round

Each round gives a Sub-agent only the latest item and the latest review.
At round N, the worker has delivered item N−1. The reviewer has delivered review N−1.
For the worker, review N−1 means the points of review N−1 that the Parent sends under [Section 4](#4-loops).

1. **Same worker.** When its context is under 200k tokens, the same worker continues with review N−1 only.
   It already holds item N−1.
2. **New worker.** A new worker receives the original Feed, item N−1 and review N−1.
   The original Feed holds the relevant Decisions and other sources.
   When the earlier worker wrote a handoff under [Section 2.3](#2-context-size), the new worker also receives the handoff.
3. **New reviewer.** After the worker delivers item N, a new reviewer receives the original Feed, item N and review N−1.
   The original Feed holds the standard, the Decisions and other sources.
   Review N−1 lets the reviewer check whether the problems of the last round are fixed.
4. **Earlier rounds.** No earlier item or review goes to a new Sub-agent.
5. **Challenger loop.** The worker and challenger loop works the same way. The challenge takes the place of the review.

Rationale: a new Sub-agent needs only the current version and the last opinion. Older versions only take context.

## 7. Instruction detail

1. **No fence.** The Agent does not fence a Sub-agent's work.
   It does not decide in advance what the Sub-agent may change and what it may not.
   A reviewer or a challenger checks the work afterwards under [Section 4](#4-loops).
   Rationale: a fence makes the result worse.
   In one consolidation, the Parent limited the worker to the later sections. A format that a Decision changed stayed out of date.

2. **Target, not steps.** A Sub-agent Prompt states the target, not the steps.
   It names the materials, the goal, the hard limits and the report format.
   The method, the file edits and the line choices stay with the Sub-agent.
   [PROFIT + A Section 1.3](../workflows/profit-a.md#1-profit--a-framework) places each part in its PROFIT element.

3. **Post-closure consolidation.** For post-closure consolidation by a Sub-agent, the worker receives the whole Guideline or Knowledge Base.
   The worker finds and changes every part that the Closed Minutes affect.
   A separate reviewer then checks the result against the Closed Minutes for missed and wrong changes.
   The Parent judges the result from the reports under Section 4.2.

4. **Creative work.** A creative Sub-agent receives materials and a goal, not a fixed plan with form rules.
   Rationale: a plan that fixes every frame, combined with many layout rules, makes the worker obey the rules and drop the meaning.
   In one short video, the worker cut a frame to satisfy spacing rules, and the scene stopped making sense.
   A single agent that received only the materials and one line of goal designed the picture itself.
   The user found the rhythm much better, and it cost less than the split roles.

5. **Where detail fits.** Detail fits in three places under [PROFIT + A Section 1.3](../workflows/profit-a.md#1-profit--a-framework):

   1. A checker's standard goes in the Feed.
   2. Hard limits, and the few "do not" items that have already caused a loss, go in the Insight.
   3. A narrow correction after a failure gives the specific finding. It gives no new step list.

6. **Failed Result.** When a Result fails, the Agent first asks the worker why it could not do it.
   It then decides whether to add a constraint.
