---
name: sub-agents
description: The AI with ME way of running Sub-agents. Covers context size, heavy work and models, the number at a time and retry instructions. Also covers the worker and reviewer loop, the worker and challenger loop, challenge for a choice, the loop maximum and the Feed of each round. Use wherever an Agent runs Sub-agents, including Execution Jobs, Meeting Jobs and Service runs.
compatibility: Requires the access that the System's storage module states. The Plugin does not ship the connectors.
---

# Sub-agents

## 1. Use

1. **Scope.** This Skill governs every run of Sub-agents.
   It applies to Execution Jobs, Meeting Jobs, Service runs and every other use of Sub-agents.
   Each Role Lifecycle and Workflow follows this Skill for its Sub-agents.
2. **Prompts.** Write each Sub-agent Prompt with the [profit-a](../profit-a/SKILL.md) Skill.
   That Skill also covers the Global Writing Rules, storage steps and content language for Sub-agents.
3. **Rules and guideline.** Rules are fixed. A guideline tells you what you can do. Adapt it to the situation.
   The [ai-with-me](../ai-with-me/SKILL.md) Skill Section 2 item 6 defines both.
   - Rules: Section 2 item 1.
   - Guideline: every other item of this Skill.
     The guideline includes the loops, the challenge for a choice and the loop maximum.
     It also includes the Feed of each round and the 200k mark.

## 2. Context size

1. **Watching context size.** This item is a Rule. Watch the context size of each Sub-agent you use.
   Rationale: context size matters to the quality of the work.
2. **Fresh Sub-agent.** When a Sub-agent's context nears 200k tokens, compact it or start a fresh Sub-agent.
   In a loop, the fresh Sub-agent takes over with the Feed of Section 6.
3. **Fresh or reused.** Starting a fresh Sub-agent for each step or round is fine.
   - Start a fresh Sub-agent when the next step needs none of the earlier work.
     Outside a loop, carry the earlier Sub-agent's progress into the new Sub-agent's Feed.
     The progress is its results so far and the points it settled.
   - Reuse the earlier Sub-agent when its earlier thinking matters for the next step.

   Rationale: a Sub-agent starts with a small context. It knows only what it needs to know.

## 3. Work and models

1. **Heavy work and models.** Give heavy work to Sub-agents. Keep only their conclusions in the main Conversation.
   Heavy work includes reading many files, inventories and mechanical conversion.
   Choose each Sub-agent's model by the difficulty of its work:
   - Reading, export and script runs fit a low-cost model.
   - Writing a Plugin or a specification, Strict Mode review and design judgment need a stronger model.
2. **Reviewer and challenger models.** A reviewer or a challenger usually fits a lower-end model. The topic decides.
   Rationale: a reviewer or a challenger usually has less complex thinking to do.
3. **Number at a time.** Start at most two or three Sub-agents at a time.
   Rationale: many Sub-agents in parallel can exhaust the account's usage limit within minutes.

   When a usage limit stops a Sub-agent, check the target for partial writes first.
   Then resume the stopped Sub-agent with a message. Do not start a new one.
4. **Retry instructions.** When a retry instruction restates a Decision or a rule, quote its source wording with its modality.
   Do not paraphrase it.
   Rationale: a paraphrase can turn "may" into a rule. The corrected file can then contradict another rule.

## 4. Loops

1. **Two Sub-agents in one round.** One round has two Sub-agents: a worker and a reviewer, or a worker and a challenger.
   A reviewer and a challenger never work in the same round. The Parent is always the referee.
   Rationale: each round faces one kind of problem. The Parent's judgment stays clear.
2. **Worker and reviewer loop.** Use a reviewer when a standard exists.
   - The reviewer checks the worker's work against facts, such as the Decisions, the Writing Rules or other criteria.
   - The Parent checks the reviewer's report under the [quality-check](../quality-check/SKILL.md) Skill Section 2 item 5.
   - The Parent sends the worker each finding that needs a fix.
   - The loop runs until the work is correct, within the loop maximum of Section 5.

   Rationale: a standard lets the reviewer judge right and wrong.
3. **Worker and challenger loop.** Use a challenger when no standard exists.
   - The challenger raises every doubt with its reason.
     For a plan, it asks whether the plan reaches the intended effect.
     It names each point that seems to fall short and states why.
   - The Parent judges each point:
     1. A nonsensical point stops there.
     2. A point with reason goes to the worker. The worker defends the point with an answer, or modifies the work.
   - The loop runs within the loop maximum of Section 5.

   Rationale: without a standard, no fact settles a point. The Parent judges whether it has reason.
   The challenger's reason gives the worker something to defend or modify.
4. **Challenger basis.** The challenger first learns how the user judged this type of work before.
   It reads the relevant Experiences, Knowledge Bases and Minutes.
   Without such a record, the challenger takes a stance and challenges from it.
   For a video plan, the stance can be an ordinary young person who scrolls videos.

   Rationale: the user's earlier judgments come closest to the result the user wants.
   A stance gives the challenge a concrete reader or viewer.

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

## 5. Loop maximum

1. **Maximum.** Each loop has a maximum number of rounds.
   System Rules set the default. When System Rules set none, the default is three rounds.
2. **Agreement.** The Parent agrees the maximum for a task with the user, mainly by quota.
   With a low quota, the loop stops at three or four rounds.
   With enough quota, the loop can run until the reviewer finds no problem.
3. **Reaching the maximum.** When the loop reaches its maximum without a pass, the user decides whether to continue and how.

Rationale: each user has a different quota. The default in System Rules is the user's convention.

## 6. Feed of each round

Each round gives a Sub-agent only the latest item and the latest review.
At round N, the worker has delivered item N−1. The reviewer has delivered review N−1.

1. **Same worker.** The same worker continues with review N−1 only. It already holds item N−1.
2. **New worker.** A new worker receives the original Feed, item N−1 and review N−1.
   The original Feed holds the relevant Decisions and other sources.
3. **New reviewer.** After the worker delivers item N, a new reviewer receives the original Feed, item N and review N−1.
   The original Feed holds the standard, the Decisions and other sources.
   Review N−1 lets the reviewer check whether the problems of the last round are fixed.
4. **Earlier rounds.** Give no earlier item or review to a new Sub-agent.
5. **Challenger loop.** The worker and challenger loop works the same way. The challenge takes the place of the review.

Rationale: a new Sub-agent needs only the current version and the last opinion. Older versions only take context.
