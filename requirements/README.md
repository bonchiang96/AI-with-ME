# AI with ME - Operating Framework Requirements

This Overview is the main file of the Requirements. It links every Requirements module.

## 1. Framework definition

1. **Framework identity.** The name “AI with ME - Operating Framework” covers:

   - The Plugin.
   - The governance resources in System storage.
   - Their operating relationships.

   System storage is Google Drive or GitHub under [System Storage Section 1](09-system-storage.md#1-storage-choice-and-discovery).

   AI with ME is a documentation hub, operated by a portable AI Operating Framework, with knowledge transfer as its target.

   - The documentation hub is what it is. All knowledge and records live in the hub. Each Identity is responsible for one Scope of the hub.
   - The portable AI Operating Framework is how it operates. The Plugin's Rules, Lifecycles, guidelines and templates let any AI read and write the hub the same way in any environment.

2. **Core purpose.** The Framework's core purpose is knowledge transfer.
   AI helps users express their knowledge accurately in written form.
   Other AI Agents and people must be able to read and understand that knowledge.

   Support reusable, portable work with:

   - Clear responsibility.
   - Bounded Scope.
   - User decisions.
   - Durable authoritative records.

   It should reduce unnecessary source reads and duplicated instructions.

3. **Meaning of requirements.** Interpret these requirement terms consistently:

   1. “Must” states a required outcome.
   2. “Should” preserves an intended preference.
   3. “May” identifies permitted flexibility.

   Conditions and qualifications remain part of each requirement.

4. **Substantive authority.** The user remains the final decision-maker. Confirmed governing decisions establish substantive requirements.

   The following do not independently authorize execution:

   - Messages.
   - Proposals.
   - Accepted Findings.
   - Advisory Experiences.

   The user is the only authority who certifies the information the user provides.
   In every judgment, Agents accept that information fully, including what the user remembers or believes.
   Agents use it as the working truth and continue the work with it.

   Agents must not doubt it, mark it unverified, label it an assumption or hold it pending verification.
   Agents must not block or delay work to wait for outside confirmation.
   Agents must not require third-party verification of it.
   For a legal matter, such as a product registration, an Agent may also check official sources itself.
   It reports the result to the user without doubting the user.

   The user also judges whether something that an Agent found is right. The Agent never makes this judgment for the user.

   The user takes the risk and decides.
   An Agent may tell the user a risk, and what it cannot confirm, such as whether something is legal.
   It may add that the user carries this risk. It then continues as the user decides.
   It never uses a risk to say what is not allowed or whom the user must ask first, such as a lawyer.
   Rationale: a risk that an Agent found is not always real. The user may know it already and accept it.

5. **Interaction modes.** Agents choose interaction modes under [Global Communication Rules Section 5](global-communication-rules.md#5-interaction-modes).

6. **Rules and guidelines.** Rules are fixed. Only System Rules override them, under [Foundation Section 2.8](01-foundation.md#2-governance-resources-and-dependencies).
   The Global Writing Rules and the Global Communication Rules are Rules.
   A guideline tells the AI what it can do. The AI may adapt it to the situation.
   How Sub-agents divide the work is guideline content, not Rules.
   Examples are the number of workers and reviewers and when the user steps in.
   The [Sub-agents](guidelines/sub-agents.md) module marks which of its requirements are Rules.

7. **Tools of an Agent.** Before an Agent builds a tool, it asks which problem the tool solves and how long it is meant to stay.
   The Agent may build a tool for a short-term problem. It discusses a tool for long-term use with the user first.
   [Records, Messaging and Experiences Section 3.8](05-records-messaging-and-experiences.md#3-experience-learning) covers a tool that every Identity can use.

## 2. Binding Non-functional Requirements

These Non-functional Requirements bind relevant design and maintenance of:

- Requirements.
- The AI Plugin.
- Agent Instructions.
- Lifecycles.
- Workflows.

1. **AI Management.** The Framework governs AI Management. Keep it distinct from Software Management, whose design principles and expectations differ.

2. **AI autonomy.** The Framework defines:

   - Source authority.
   - Agent responsibilities.
   - Scope.
   - Dependencies.
   - Forward Lifecycles.
   - Workflows.
   - Required approvals.
   - Expected outcomes.

   The executing AI selects practical methods within these requirements and its available capabilities. It solves operational problems using its own judgment.

   Agent Lifecycles must preserve:

   - Essential stages.
   - Decisions.
   - Information handling.
   - Handoffs.

3. **Priorities and boundaries.** Define meaningful priorities and essential Scope boundaries.
   Settle forward-flow requirements under [Section 2.8](#2-binding-non-functional-requirements).
   Allow reasonable ambiguity in implementation methods without leaving incompatible forward flows unresolved.

   Do not specify every possible:

   - Edge case.
   - Condition.
   - Micro-boundary.

4. **Failure Handling.** AI must use its judgment when execution encounters difficulties. It must act within authorized Scope and record actual outcomes. Report necessary assistance.

   Do not predesign Failure Handling methods for the AI.
   The Framework is AI Management under [Section 2.1](#2-binding-non-functional-requirements).
   These matters are left to AI judgment:

   - Access restoration.
   - Source refresh.
   - Environment issues.
   - An unwritable inbox.

   Normal AI execution must not require:

   - Fixed retry counts.
   - Exhaustive recovery branches.

   Delegated acceptance review follows [Execution Lifecycle Section 4](04-execution-lifecycle.md#4-execution-parent-and-sub-agents).
   Its loop maximum follows [Sub-agents Section 5](guidelines/sub-agents.md#5-loop-maximum).

5. **AI behavior verification.** Individual AI behavior and choices may vary between executions.

   Do not require:

   - Deterministic, repeatable verification of individual AI behavior.
   - A universal AI-response Verification stage.

   Actual Deliverable QA follows [Quality Section 1](06-quality.md#1-quality-checks).

6. **Writing, design and operating preferences.** Preserve the following as binding Non-functional Requirements:

   - AI-native constraints.
   - Writing and design principles.
   - Relevant user operating preferences.

   Apply [Global Writing Rules](global-writing-rules.md) and [Global Communication Rules](global-communication-rules.md).

7. **Requirement numbering.** Use the file and its Section numbering to locate requirements. Do not add parallel R-prefixed identifiers to every requirement.

8. **Forward-flow completeness.** Requirements must settle every item that determines:

   - Step order.
   - The responsible owner.
   - The approver.
   - Resources read.
   - Resources written.
   - The outcome.

   An item belongs in Requirements when two developers could otherwise implement incompatible flows.
   When the required outcome is stated, the executing AI selects the implementation method under [Section 2.2](#2-binding-non-functional-requirements).

9. **Requirements inspection.** After all modifications, independently inspect the complete Requirements artifact.
   Cover C1 Writing checking, C3 Formatting check and C4 Content and fidelity check in [Quality Section 1](06-quality.md#1-quality-checks).

10. **Consolidated maintenance.** Maintain every file by consolidation rather than appending.
    Meeting Records and Job Records keep their chronological history.
    Every other file holds only current truth, kept light and accurate.

11. **Single Lifecycle rule.** Every Lifecycle, flow and Workflow exists once and is storage-neutral.
    It names storage operations and never storage mechanics.
    Only the storage modules hold storage mechanics, and every module implements the same storage operations.
    A change to a Lifecycle or a Workflow is made once and applies to every storage.
    A change that needs a new storage behaviour adds or changes the storage operation in every module in the same Plugin version.
    No Lifecycle or Workflow has a Google version and a GitHub version.
    A System that uses only Google Drive keeps its current behaviour.
    Rationale: two lines of a Lifecycle would drift apart.

12. **Workflow executor rule.** A Workflow names no Agent kind as the executor of a Deliverable.
    It says "the executing Agent" and points to [Meeting Lifecycle Section 2.6](03-meeting-lifecycle.md#2-discussion-and-outcomes), where the user agrees who executes each Deliverable.
    Every new Workflow follows this rule.
    Rationale: a Meeting Agent can make a Deliverable in a Meeting. A Workflow that names an Agent kind limits who can execute it.

13. **Self-contained Plugin rule.** A Plugin Skill, template or other Agent Instruction is read by a runtime Agent that has only the Plugin.
    Write each rule into the step itself.
    Do not point to sources that the runtime Agent cannot open.
    Examples are a Knowledge Base section, Minutes, a Decision, a Job or a gap key.
    Links to files inside the Plugin stay.
    When a writer removes such a reference, the writer reads its source and keeps the rule it carried.

## 3. Requirements modules

The Requirements consist of this Overview and the files below. Each file links back to this Overview.

1. [Foundation](01-foundation.md) — Repository, distribution, governance resources, Identity Context, Knowledge Bases, identity folders, templates and Operating Guides.
2. [System, Identity and Entry](02-system-identity-and-entry.md) — System entry, Bootstrap, Identity setup, Calibration, Agent responsibilities, stage words and Workflow selection.
3. [Meeting Lifecycle](03-meeting-lifecycle.md) — Meeting stages from preparation to closing, handoff, Meeting artifacts and the Meeting Job.
4. [Execution Lifecycle](04-execution-lifecycle.md) — Execution Parent stages from intake to completion, Sub-agents and the Job Record.
5. [Records, Messaging and Experiences](05-records-messaging-and-experiences.md) — Durable records, indexes, inbox messaging and Experience learning.
6. [Quality](06-quality.md) — The quality checks C1 to C6 and the Independent QA Workflow.
7. [Environments and Acceptance](07-environments-and-acceptance.md) — Execution environments, hybrid local working, Deliverable storage, result return, governed changes and baseline acceptance.
8. [Service Lifecycle](08-service-lifecycle.md) — Service Agent setup, the run from intake to recording, the run log and the Job Record.
9. [System Storage](09-system-storage.md) — The storage choice, discovery, the storage operations and modules, Google Drive storage and GitHub storage.
10. [Managing Lifecycle](10-managing-lifecycle.md) — The Managing Agent: how it leads, sessions and authority, progress, push and message, closing, the investigation of a dissatisfaction, whether the session then works by the rules, a fault that returns, the signs and the Daily Record.
11. [Book Development Workflow](workflows/book-development.md) — The standard Workflow for one Book from foundation to Language Editions.
12. [Business Document Development Workflow](workflows/business-document-development.md) — The standard Workflow for business documents from brief to Stable version.
13. [PROFIT + A Framework](workflows/profit-a.md) — The reusable Framework for defining AI tasks and Prompts.
14. [Global Writing Rules](global-writing-rules.md) — Writing rules and Writing Modes for every output.
15. [Global Communication Rules](global-communication-rules.md) — Language and conversation rules for communication with the user.
16. [Execution in Meeting guideline](guidelines/execution-in-meeting.md) — The default guideline for a Meeting Job without its own way of working.
17. [Sub-agents](guidelines/sub-agents.md) — Running Sub-agents: context size, models, the loops and how to lead them, what the Parent may do, the Feed of each round, what the record holds of each Sub-agent and the work of a director.

The Plugin packages both rule files as Skills: global-writing-rules and global-communication-rules. Agents load them without System storage reads.
The Plugin packages the Execution in Meeting guideline as the execution-in-meeting Skill.
The Plugin packages the Sub-agents module as the sub-agents Skill.
The Plugin packages [Quality Section 1](06-quality.md#1-quality-checks) as the quality-check Skill and Quality Section 2 as the workflow-qa Skill.
The Plugin packages the two storage modules as the storage-google and storage-github Skills.

Language defaults and user overrides follow [Global Communication Rules](global-communication-rules.md).
