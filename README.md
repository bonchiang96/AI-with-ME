# AI with ME

[![MIT Licensed](https://img.shields.io/badge/license-MIT-brightgreen.svg?style=flat-square)](LICENSE)

AI with ME is a documentation hub, operated by a portable AI Operating Framework, with knowledge transfer as its target. It lets you work with a team of AI Agents the way you work with a team of people. You organise AI Agents into Identities, each responsible for one area, like the departments of a company. You discuss and decide in Meetings. Execution Agents turn those decisions into finished work, such as a book, a business document, a website or a plan. Every decision and record stays in your own System storage, Google Drive or a private GitHub repository, so the work continues across conversations and AI platforms.

## Core ideas

- **Identity.** Each AI Agent works as an Identity: a named assignment with its own Scope. Identities work side by side and hand work to each other.
- **Meetings and Jobs.** Meeting Agents explore ideas with you and record confirmed decisions in Final Minutes, Knowledge Bases and Deliverable Guidelines. Execution Agents produce the agreed work from them, with quality checks.
- **Records you own.** System Context, each Identity's context, the records, the indexes and the inboxes live in your System storage: Google Drive or a private GitHub repository. Their structure is in English. Their content keeps the language you used, and your own words stay untranslated.
- **Knowledge Transfer.** What you know becomes clear written knowledge that people and AI can read, keep and use. Knowledge Bases hold it by subject.
- **Experience.** The System learns from your corrections and from what works. Every Identity can use those lessons.
- **Writing Rules.** Every Agent writes under shared Global Writing Rules. Final Minutes, Knowledge Bases and text Deliverables are checked against them before they are saved.

## How it works

```mermaid
flowchart TD
    A["Open the System and choose an Identity"] --> B["Meeting: discuss and confirm your knowledge"]
    B --> C["Job: approve a plan and create the work"]
    C --> D["Review the result"]
    D -->|"Refine or begin the next task"| B
```

You start and steer each stage with four words: `NEW MEETING`, `CLOSE MEETING`, `NEW JOB` and `PROCEED EXECUTION`. The [Requirements](requirements/README.md) define the complete flow, responsibilities and approvals.

## Working with the Agent Roles

Every Identity has one of three Roles. A Meeting Agent helps you think and decide. An Execution Agent produces the work you decided on. A Service Agent runs scheduled work for a Meeting Agent without you.

**Focus on the Meeting Agent.** It is where your own knowledge enters the System. You talk freely, and the Meeting Agent turns what you know, want and decide into clear written records. Execution can only be as good as those records. The time you spend in Meetings is the time that makes every later Job better.

### Meeting Agent

A Meeting Agent organises discussion, research, planning and decisions for its Scope. It records only what you confirm, keeps your own words, and hands the agreed work to an Execution Agent.

```mermaid
flowchart TD
    A["NEW MEETING"] --> B["The Agent reads its inbox, Future Topics and Knowledge Bases"]
    B --> C["You agree on the Agenda"]
    C --> D["Discussion: you share what you know.<br/>The Agent restates it, often as a flow, and you confirm or correct it"]
    D --> E["CLOSE MEETING"]
    E --> F["Final Minutes: every confirmed Decision, with your own words"]
    F --> G["Knowledge Bases and Deliverable Guidelines are updated"]
    G --> H["Work Request to an Execution Agent,<br/>naming the Deliverable Guideline and the latest Final Minutes"]
```

### Execution Agent

An Execution Agent produces finished Deliverables. Its sources are the Deliverable Guideline, which holds the complete current guidance for the Deliverable, the relevant Knowledge Bases and the latest Final Minutes. It plans the whole Job, waits for your approval, and uses Sub-agents to write and review the work.

```mermaid
flowchart TD
    A["NEW JOB"] --> B["The Agent reads its inbox and you confirm the Job Scope"]
    B --> C["Execution Plan: each item names the Deliverable, where it is stored,<br/>the expected outcome, the sources, the model and User Review Yes or No"]
    C --> D["PROCEED EXECUTION"]
    D --> E["An author Sub-agent writes from the Deliverable Guideline,<br/>the Knowledge Bases and the latest Final Minutes.<br/>A reviewer Sub-agent checks against the Workflow"]
    E --> F{"User Review?"}
    F -->|No| G["Item complete"]
    F -->|Yes| H["You review with the Agent and request changes until you say OK.<br/>Each round is recorded in the Job Record"]
    H --> G
    G --> I["Completion Notice back to the Meeting Agent"]
```

When your review changes something that a Meeting decided, the Job Record marks it. The Meeting Agent reads the Job Record and asks you where the change belongs, so the chain runs both ways.

### Service Agent

A Service Agent runs work that starts from a schedule or an event, such as incoming customer messages. No person approves each run. A Meeting Agent sets it up for its own Scope and writes every rule into the Service Guideline: how to read the data, what to check, which plan fits which item and what to do when nothing fits.

```mermaid
flowchart TD
    A["A schedule triggers the run"] --> B["The Agent reads its Service Guideline and retrieves the data"]
    B --> C{"Intake"}
    C -->|"idle: nothing to process"| D["One row in the run log"]
    C -->|"blocked: a requirement is not met"| D
    C -->|"executed"| E["Execution Plan for each item, saved in the Job Record"]
    E --> F["Sub-agents do the work. No person approves the Plan"]
    F --> G{"Problem, or no plan fits?"}
    G -->|Yes| H["Fallback: hand back to the Meeting Agent"]
    G -->|No| I["Complete Job Record, each item with its own status"]
    H --> I
```

A Service Agent sends no notice for a normal run. When you ask, its Meeting Agent reads the run log and the Job Records and tells you what happened.

## Requirements

| Dependency | Need | Purpose |
| --- | --- | --- |
| Claude or ChatGPT with plugin support | Required | Runs the Plugin and its seventeen Skills. |
| Google Drive and Google Docs connectors | Required for a Google Drive System | In a Google Drive System, they hold the System and every record. In a GitHub System, they hold assets, and a Google Doc review copy when you ask for one. The Plugin does not ship them. |
| git and the gh CLI, or a GitHub connector, and a private GitHub repository | Required for a GitHub System | Hold the System and every record as Markdown. Each Identity works in its own clone or through the connector. |
| An Agent workspace | Optional. A GitHub System uses it for the clone. | A writable folder, in the cloud or on your device. It holds working files, and the clone in a GitHub System. |
| GitHub, GitLab or another store | Optional | Holds a Deliverable when Google Drive does not fit it. |

## Installation

The steps differ between Claude and ChatGPT.

### Claude (chat, desktop app or Cowork)

1. Open **Customize** → **Plugins**.
2. Select **Add** → **Add custom marketplace**.
3. Enter the GitHub URL: `https://github.com/bonchiang96/AI-with-ME`.
4. Claude shows the available plugin. Select **ai-with-me** to add it.

The plugin is ready to use. It also syncs to Claude Code under the same account.

### ChatGPT (chat or work)

1. Give ChatGPT the repository URL: `https://github.com/bonchiang96/AI-with-ME`.
2. Ask it to create a private plugin with **Plugin Creator** from every file in the `plugin/` folder, keeping the folder structure.
3. Check that the private plugin lists all seventeen Skills.

Do not use the Codex CLI for this. It installs into that environment, not your account.

### Claude Code or Codex

Follow [INSTALL.md](INSTALL.md).

Missing Google or GitHub access never blocks installation.

## Configuration

Your settings live in **System Rules**. Every conversation starts with a fast entry. The Agent uses the System storage that your Project instruction names, or asks you: Google or GitHub. A GitHub System starts at the repository file `System_Rules.md`, which holds every rule. The default repository is `AI-with-me` in your own GitHub account. A Google Drive System starts at the System Rules Doc in its root folder, by default **AI with me**. That Doc holds every rule. If you do not know the storage, the Agent looks for the folder **AI with me** in Google Drive and reads System Rules there.

The first run creates System Rules with starter rules for storage, documents, page names, the date format and the Sub-agent loop maximum. Add your own rules there. They take priority over the Plugin.

## Quick start

1. Start a conversation with the `ai-with-me` Skill. In Claude, type `/ai-with-me`. In ChatGPT, select the plugin with `@` and ask to enter AI with ME. The Skill finds your System storage through the fast entry, reads System Rules and checks access to your System storage.
2. If the System does not exist, a first Meeting builds the System with you. You choose Google Drive or GitHub as the System storage. It creates System Rules, System Context, a Knowledge Base folder and two starting Identities: `general-meeting` and `general-execution`.
3. Choose an Identity. Say `NEW MEETING` to a Meeting Agent or `NEW JOB` to an Execution Agent.
4. Keep one Identity per conversation. To work as another Identity, start a new conversation.

## What's inside

| Part | Skills |
| --- | --- |
| Entry | `ai-with-me` |
| Roles | `meeting-agent`, `execution-agent` |
| Records and knowledge | `inbox`, `knowledge-base` |
| Workflows | `workflow-book`, `workflow-business-document`, `workflow-qa`, `profit-a` |
| Sub-agents | `sub-agents` |
| Quality | `quality-check` |
| Rules | `global-writing-rules`, `global-communication-rules` |
| Guidelines | `execution-in-meeting` |
| Storage | `storage-google`, `storage-github` |

The Plugin also ships twelve templates. Each gives a Google Docs form and a GitHub Markdown form.

## Resources

| Resource | What you will find |
| --- | --- |
| [plugin/](plugin/) | The installable Plugin: Skills, rules and templates. |
| [requirements/](requirements/README.md) | The full Framework specification. |
| [INSTALL.md](INSTALL.md) | Installation, dependencies and updates. |

To update, reinstall the Plugin from a chosen commit. Updates never change your records. GitHub commit history records every change.

## License

Released under the [MIT License](LICENSE).
