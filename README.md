# AI with ME

[![MIT Licensed](https://img.shields.io/badge/license-MIT-brightgreen.svg?style=flat-square)](LICENSE)
[![Version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fbonchiang96%2FAI-with-ME%2Fmain%2Fplugin%2Fplugin.json&query=%24.version&label=version&color=blue&style=flat-square)](plugin/plugin.json)
![Claude](https://img.shields.io/badge/Claude-plugin-D97757?style=flat-square)
![ChatGPT](https://img.shields.io/badge/ChatGPT-plugin-10A37F?style=flat-square)
![Claude Code](https://img.shields.io/badge/Claude_Code-supported-555555?style=flat-square)
![Codex](https://img.shields.io/badge/Codex-supported-555555?style=flat-square)

> AI with ME is created by Rocher Lee. Official training, consulting and certification are provided only by Soonhe Technology Solution (顺和). See [soonhe.io](https://soonhe.io).

AI with ME is a plugin for Claude and ChatGPT that turns AI Agents into a working team, with every decision and record kept in your own Google Drive or GitHub.

## One person, one System

AI with ME was built by one person for his own work, and he runs all of it in one System:

- his own company: decisions, brand, services and website;
- client projects, with proposals, policies, board resolutions and other business documents;
- a book series, from plan to drafts and revisions;
- a podcast, videos and social content;
- websites and code, built in Claude Code;
- a software product, from planning to database requirements;
- work arrangements for a group of temples.

He decides. AI Agents do the work. Each area has its own **Identity**, an AI Agent with its own records, and a few Execution Agents serve all areas. Everything comes from one set of written records, so:

- a lesson learned on one project is saved once and reused in the next;
- he switches between Claude and ChatGPT without starting over;
- a new conversation picks up from what was already decided.

This is what AI with ME means by a **documentation hub**, operated by a portable AI Operating Framework, with **Knowledge Transfer** as its target: what you know becomes written knowledge that people and AI can read, keep and use.

**What you need:** a Claude or ChatGPT account with plugin support, and Google Drive or a private GitHub repository for your records.

[How it works](#how-it-works) · [Get started](#get-started) · [Get help](#get-help) · [Core ideas](#core-ideas) · [Agent Roles](#the-agent-roles-in-detail) · [What's inside](#whats-inside) · [Books](#books)

## How it works

A piece of work moves through three steps.

1. **Meeting.** You discuss an area of work with a Meeting Agent. Its Final Minutes hold what you said or agreed to, and what was done. From them, it updates the Knowledge Bases and the Deliverable Guideline for the work.
2. **Work Request.** The Meeting Agent hands the agreed work to an Execution Agent, naming the Deliverable Guideline and the latest Final Minutes.
3. **Job.** The Execution Agent plans the Job and waits for your approval. Sub-agents write and review the work. You review the items you chose, and a Completion Notice goes back to the Meeting Agent. What the Job brings up for a Knowledge Base or the Guideline waits for your decision in the next Meeting.

You steer each stage with four words: `NEW MEETING`, `CLOSE MEETING`, `NEW JOB` and `PROCEED EXECUTION`.

## Get started

Setup takes a few clicks. After that, your first conversation sets up the rest with you.

### 1. Add the Plugin

A plugin adds new skills to your AI. In Claude, this repository works as a custom marketplace: a list of plugins that Claude can install from.

**Claude (chat, desktop app or Cowork)**

The pictures show the Claude desktop app. An orange box shows where to click.

1. In the sidebar, open **Plugins**.

   <img src="images/install-1.png" width="260" alt="Step 1: Plugins in the sidebar">

2. Select **Add** → **Add marketplace**.

   <img src="images/install-2.png" width="700" alt="Step 2: the Add menu with Add marketplace">

3. Select **Add from a repository**.

   <img src="images/install-3.png" width="440" alt="Step 3: Add from a repository">

4. Open the URL field and paste `https://github.com/bonchiang96/AI-with-ME`. Then select **Use** at the bottom.

   <img src="images/install-4.png" width="440" alt="Step 4: the address and the Use line">

5. Keep **Sync automatically** on. Select **Sync**.

   <img src="images/install-5.png" width="440" alt="Step 5: the Sync button">

6. Open **AI with ME - Operating Framework** in the list of plugins and select **Add**.

   <img src="images/install-6.png" width="700" alt="Step 6: the Add button on the AI with ME page">

The plugin is ready to use. It also syncs to Claude Code under the same account.

**Update the Plugin in Claude**

1. In the sidebar, open **Plugins**.

   <img src="images/update-1.png" width="260" alt="Step 1: Plugins in the sidebar">

2. Select **Skills** → **AI with ME - Operating Framework**.

   <img src="images/update-2.png" width="700" alt="Step 2: AI with ME under Skills">

3. Select **⋯** → **Check for updates**.

   <img src="images/update-3.png" width="700" alt="Step 3: Check for updates">

4. When Claude shows **Update available**, select **Update**. The page still shows your old version, here v0.42.0.

   <img src="images/update-4.png" width="700" alt="Step 4: the Update button and the old version">

5. Check that **Version** shows the new version, here v1.0.0.

   <img src="images/update-5.png" width="700" alt="Step 5: the new version">

Then start a new conversation. The [change log](CHANGELOG.md) states what is new and whether your System needs a Calibration.

**ChatGPT (chat or work)**

1. Give ChatGPT the repository URL: `https://github.com/bonchiang96/AI-with-ME`.
2. Ask it to create a private plugin with **Plugin Creator** from every file in the `plugin/` folder, keeping the folder structure.
3. Check that the private plugin lists every Skill in the `plugin/` folder.

Do not use the Codex CLI for this. It installs into that environment, not your account.

**Claude Code or Codex (command-line tools for developers)**

Follow [INSTALL.md](INSTALL.md).

Missing Google or GitHub access never blocks installation.

### 2. Start your first conversation

1. Start a conversation with the `ai-with-me` Skill. In Claude, type `/ai-with-me`. In ChatGPT, select the plugin with `@` and ask to enter AI with ME. The Skill finds your System storage through the fast entry, reads System Rules and checks access to your System storage.
2. If the System does not exist, a first Meeting builds the System with you. You choose Google Drive or GitHub as the System storage. It creates System Rules, System Context, a Knowledge Base folder and two starting Identities: `general-meeting` and `general-execution`.
3. Choose an Identity. Say `NEW MEETING` to a Meeting Agent or `NEW JOB` to an Execution Agent.
4. Keep one Identity per conversation. To work as another Identity, start a new conversation.

## Get help

- **Training and consultations:** see the [AI with ME page](https://soonhe.io/building/ai-with-me/) ([中文](https://soonhe.io/zh/building/ai-with-me/)). They are still being prepared and will open there when ready.

---

## Core ideas

- **Documentation hub.** System Context, each Identity's context, the records, the indexes and the inboxes live in your System storage: Google Drive or a private GitHub repository. Their structure is in English. Their content keeps the language you used, and your own words stay untranslated.
- **Knowledge Transfer.** Knowledge Bases hold your written knowledge by subject, for people and AI to read, keep and use. Only what you decide in a Meeting enters them, through its Final Minutes. The Meeting Agents file it themselves.
- **Identity.** Each AI Agent works as an Identity: a named assignment with its own Scope. Identities work side by side and hand work to each other.
- **Experience.** The System learns from your corrections and from what works. Each lesson goes where it helps: one kind of Deliverable, one Identity or every Identity. What an Agent concludes itself stays in its own Identity Context. A lesson reaches every Identity only when you agree in a Meeting. The next similar work starts from it.
- **Writing Rules.** Every Agent writes under shared Global Writing Rules. Final Minutes, Knowledge Bases and text Deliverables are checked against them before they are saved.

## The Agent Roles in detail

Every Identity has a Role. A Meeting Agent helps you think and decide. An Execution Agent produces the work you decided on. The [Requirements](requirements/README.md) define the complete flow, responsibilities and approvals.

**Focus on the Meeting Agent.** It is where your own knowledge enters the System. Execution can only be as good as the records it makes. The time you spend in Meetings makes every later Job better.

### Meeting Agent

A Meeting Agent organises discussion, research, planning and decisions for its Scope. It records what you confirm and what is worth keeping from the Agents, marks which is which, keeps your own words, and hands the agreed work to an Execution Agent. It works like the director of a company: it talks with you, judges and gives instructions, and its Sub-agents do the hands-on work.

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
    D --> E["An author Sub-agent writes from the Deliverable Guideline,<br/>the Knowledge Bases and the latest Final Minutes.<br/>A reviewer Sub-agent checks each draft.<br/>Where no standard settles whether it is good,<br/>a challenger Sub-agent tests it"]
    E --> F{"User Review?"}
    F -->|No| G["Item complete"]
    F -->|Yes| H["You review with the Agent and request changes until you say OK.<br/>Each round is recorded in the Job Record"]
    H --> G
    G --> I["Completion Notice back to the Meeting Agent"]
```

An Execution Agent never changes a Knowledge Base or a Guideline. Its Job Record has a Section called "Decision Changes". It shows which earlier decision you changed, from what to what, and which parts of the work this touched. It also keeps anything new you said that later work should rest on.

The same record also holds in full each lesson that could help every Identity. The Meeting Agent looks into all of this and settles it with you in a Meeting, so the chain runs both ways.

### Managing Agent (optional, for a GitHub System)

When you run several Identities at once, a Managing Agent acts as their managing director. You open the sessions. Then you talk to one Agent for four things, always in the same conversation:

- **See where things are.** Say `UPDATE ME`. You first see how many Meetings are active, which ones, and which Agenda item each has reached. When the records show that work is going wrong, it tells you right after that. It takes a broken rule to that session at once. For everything else, you decide whether it takes the matter up. The important results so far and what is still to do come next, then the active Jobs. Then it suggests what could move and names its own unfinished matters.
- **Set up a Meeting or move work on.** Say which Identity must do what. It finds where that session stopped and reminds you what was done before. For a new Meeting, it works out the Agenda with the session. You then read the Agenda in that session and open the Meeting there.
- **Say what you want.** When you do not know how to tell a session something, tell the Managing Agent. It arranges your points and sends them in your language, with your own words beside them. It also passes on a remark on one point of a result, and offers to find out why it happened.
- **Find out why.** Say what does not satisfy you. It looks for the evidence and tells you what went wrong. It looks at three places, in this order. It goes to the next one only when the one before it is settled:
  - **A rule was broken.** It takes the evidence straight to that session. When the session has already corrected the rule itself, you only hear it in one line. The next two places wait for a result that keeps every rule. When that result satisfies you, the search ends.
  - **A document is not valid.** Every rule was kept, and the result still does not satisfy you. Then the Guideline or a Knowledge Base may hold many decisions that are not yours. This is no fault of the session. The Managing Agent brings you the facts, and you decide whether and how the document is cleaned. The Meeting Agent responsible for it does this.
  - **Your own decisions.** The rules were kept and the documents are valid. The session and the Managing Agent then each look for your decisions that have most to do with the result. You see where the problem started and which decisions contradict each other.
  - **Then it stops.** When none of the three explains the problem, it tells you the facts and what is still open. It does not guess.
  - **Nothing changes before you decide.** The work that the matter concerns stops gracefully, with nothing left half done. After a broken rule, the session looks for the exact point itself. It lists every place with the same fault and says how it would correct it.
  - **The session may debate a broken rule, with evidence.** The Managing Agent can miss something. When the session is right, the Managing Agent goes straight to you and says that it was wrong and what is still unknown. The session learns this with your decision. When the session shows no evidence, the Managing Agent demands once more: the evidence, or else the exact point of the fault and how to correct it. When both have evidence and still disagree, you see both sides. The work waits until you decide.
  - **You decide how the work continues.** The session then gets your decision, a goal from your own words and a deadline. It answers for the result. When you say to wait, everything waits.
  - **The next version.** Before it sends you there, the Managing Agent checks what evidence can show. Examples are whether a broken rule is corrected and whether what you asked for is there. You judge matters of taste and whether the version is good.
  - **The same fault again.** It takes the same fault to a session at most twice. The second time, a broken rule brings a harder demand. For any other fault, you see the evidence of both times. If the fault is there once more, it brings you the evidence and the direction from your own words. You decide how the work continues, and how much is written again.

It leads each session as a managing director leads another director: with evidence, a goal and a deadline. It tells you and the session only what the evidence shows. It judges from the records and the work, not from what a session says about itself. When something has really gone wrong, it tells the session so in strong words, with the evidence.

You go to a session only to read and discuss content. The Managing Agent never changes or adds a rule and never edits an Identity's work. It counts something as agreed only when you say so explicitly. You confirm an Agenda, say `PROCEED EXECUTION` and review results in the session. A Meeting closes only on your order, which you can give to the Managing Agent. A Daily Record keeps what it does, with one page for each day.

It works fully where a session can read and message other sessions, such as in Claude Code. Elsewhere it reads your records and writes the instruction for you to paste. To get one, ask your General Meeting Agent.

## Requirements

| Dependency | Need | Purpose |
| --- | --- | --- |
| Claude or ChatGPT with plugin support | Required | Runs the Plugin and its Skills. |
| Google Drive and Google Docs connectors | Required for a Google Drive System | In a Google Drive System, they hold the System and every record. In a GitHub System, they hold assets, and a Google Doc review copy when you ask for one. The Plugin does not ship them. |
| git and the gh CLI, or a GitHub connector, and a private GitHub repository | Required for a GitHub System | Hold the System and every record as Markdown. Each Identity works in its own clone or through the connector. |
| An Agent workspace | Optional. A GitHub System uses it for the clone. | A writable folder, in the cloud or on your device. It holds working files, and the clone in a GitHub System. |
| GitHub, GitLab or another store | Optional | Holds a Deliverable when Google Drive does not fit it. |

## Configuration

Your settings live in **System Rules**. Every conversation starts with a fast entry. The Agent uses the System storage that your Project instruction names, or asks you: Google or GitHub.

- **GitHub System.** It starts at the repository file `System_Rules.md`, which holds every rule. The default repository is `AI-with-me` in your own GitHub account.
- **Google Drive System.** It starts at the System Rules Doc in its root folder, by default **AI with me**. That Doc holds every rule.

If you do not know the storage, the Agent looks for the folder **AI with me** in Google Drive and reads System Rules there.

The first run creates System Rules with starter rules for storage, documents, page names, the date format, the Sub-agent loop maximum and the folders of retired Identities. Add your own rules there. Every rule in the Plugin is a default, and System Rules take priority over it. To change how the Plugin works, add a rule there. A Plugin update leaves your System Rules unchanged.

## What's inside

| Part | Skills |
| --- | --- |
| Entry | `ai-with-me` |
| Roles | `meeting-agent`, `execution-agent`, `service-agent`, `managing-agent` |
| Records and knowledge | `inbox`, `knowledge-base` |
| Workflows | `workflow-book`, `workflow-business-document`, `workflow-qa`, `profit-a` |
| Sub-agents | `sub-agents` |
| Quality | `quality-check` |
| Rules | `global-writing-rules`, `global-communication-rules` |
| Guidelines | `execution-in-meeting` |
| Storage | `storage-google`, `storage-github` |

The Plugin also ships thirteen templates. Each gives a Google Docs form and a GitHub Markdown form. The Daily Records template has only the GitHub form.

A reminder hook runs after a compaction, on hosts that run Plugin hooks. It tells an AI with ME Agent to load its Skills, your System Context and System Rules, and its Identity Context again. The Agent decides how much of its current record it reads again.

## Books

The AI with ME Books explain the way of working behind this Plugin. Each Book has its own folder with its cover and Chapters. See [books/](books/README.md). Read them online for free: <https://soonhe.io/books/ai-with-me/>

## Resources

| Resource | What you will find |
| --- | --- |
| [plugin/](plugin/) | The installable Plugin: Skills, rules, templates and the reminder hook. |
| [requirements/](requirements/README.md) | The full Framework specification. |
| [INSTALL.md](INSTALL.md) | Installation, dependencies and updates. |

To update, reinstall the Plugin from a chosen commit. Updates never change your records. GitHub commit history records every change.

A version number has three parts, X.Y.Z. When X or Y goes up, the release concerns the guides in your own files. Your Agent tells you, and your General Meeting Agent offers a **Calibration**: it shows you what differs, and updates your guides after you agree. What you added stays. Your System keeps working until then. When only Z goes up, your files need nothing.

## License

The Plugin is released under the [MIT License](LICENSE). The [books](books/README.md) are © 2026 Rocher Lee, all rights reserved: free to read, not to republish. See [books/LICENSE.md](books/LICENSE.md).
