---
name: workflow-qa
description: The AI with ME Independent QA Workflow. Defines how the executing Agent runs an independent, complete and objective QA Job with PASS, FAIL or Unable to Verify results. Uses the quality-check Skill for fidelity inspection and reporting. Use when the user requests a QA Job.
compatibility: Requires the access that the System's storage module states. The Plugin does not ship the connectors.
---

# Independent QA Workflow

## 1. Independent QA Workflow

Flow, part 1: user requests a QA Job → the executing Agent confirms the QA Scope.
Flow, part 2: inspection, usually by a Sub-agent → QA report → Completion Notice.

1. The user requests a QA Job through a Meeting or directly.
2. The executing Agent runs it as a Job Scope under its Role Lifecycle, usually through a Sub-agent.
   The [meeting-agent](../meeting-agent/SKILL.md) Skill Section 7 item 13 decides who executes.
   The [sub-agents](../sub-agents/SKILL.md) Skill governs the Sub-agent.
3. A QA Job may be review-only. It may run periodically.
4. Assessments and reports must be independent, complete and objective.
5. Inspect every approved item at the authorized depth.
6. Inspect other working Scopes only within specifically approved Job Scope.
7. C1 Writing checking of the [quality-check](../quality-check/SKILL.md) Skill is compulsory for each inspected or authored document that C1 applies to.
8. Inspect fidelity under C4 Content and fidelity check of the quality-check Skill.
9. Report each inspected item under the quality-check Skill Section 3 items 4 and 5.

Possible dimensions include structure, Operating Guide compliance, requirement fidelity, Decision-to-Deliverable Fidelity and Context authority.

## 2. Limits

1. Complete every approved audit item without cached PASS reuse or automatic skipping.
2. A review-only QA Job does not edit inspected resources.
3. QA reports identify deficiencies but do not authorize correction.
4. A completed audit may contain failed or unverifiable findings.
