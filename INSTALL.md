# Install AI with ME

This guide explains how to install the AI with ME Plugin as a Private Plugin from this Repository.
The [README](README.md) explains the Framework.

## 1. Plugin package

The Plugin root is the [plugin](plugin/) folder, not the Repository root.
The whole plugin folder installs together. Keep it intact, including the hidden `.claude-plugin` folder.
The folder contains:

1. [plugin.json](plugin/plugin.json): the Agent Plugins manifest.
2. [.claude-plugin/plugin.json](plugin/.claude-plugin/plugin.json): the Claude plugin manifest.
3. [skills](plugin/skills/): the eighteen Agent Skills, including the Global Writing Rules and Global Communication Rules Skills.
4. [templates](plugin/templates/): the standard file templates with their Operating Guides.
5. [hooks/hooks.json](plugin/hooks/hooks.json): a hook that reminds the Agent to load its Skills, System Context, System Rules and Identity Context again after a compaction.
   The hook prints one text and changes nothing. The Agent decides how much of its current record it reads again.
6. [LICENSE](plugin/LICENSE): the MIT License.

Both manifests describe the same Skills. The Skills share the templates folder.

The Repository root also holds two marketplace files:

1. [.claude-plugin/marketplace.json](.claude-plugin/marketplace.json): the Claude marketplace.
2. [.agents/plugins/marketplace.json](.agents/plugins/marketplace.json): the Codex marketplace.

Both marketplace files point to the plugin folder.

## 2. Install with an AI

Give your AI the Repository URL and the commit you choose. The AI completes these steps:

1. Read the README.
2. Locate the plugin folder and this guide.
3. Assess dependencies in its actual environment.
4. Install the whole plugin folder through the host's own Private Plugin mechanism, within granted permissions.
5. Verify that the host lists all eighteen Skills.

When the AI cannot install the Plugin itself, it explains the limitation and guides the permitted next step.

The eighteen Skills are:

1. ai-with-me, the System entry.
2. meeting-agent.
3. execution-agent.
4. service-agent.
5. inbox.
6. knowledge-base.
7. workflow-book.
8. workflow-business-document.
9. workflow-qa.
10. profit-a.
11. global-writing-rules.
12. global-communication-rules.
13. execution-in-meeting, the Execution in Meeting guideline.
14. storage-google, the storage module for a Google Drive System.
15. storage-github, the storage module for a GitHub System.
16. quality-check, the quality checks C1 to C6.
17. sub-agents, the way of running Sub-agents.
18. managing-agent.

## 3. Install on each host

This guide covers the command-line hosts.
For Claude chat, the Claude desktop app, Cowork and ChatGPT, follow the [README](README.md#1-add-the-plugin).

Claude Code CLI uses the root `.claude-plugin/marketplace.json`:

1. Run `/plugin marketplace add bonchiang96/AI-with-ME`.
2. Run `/plugin install ai-with-me@ai-with-me`.

Codex CLI uses the root `.agents/plugins/marketplace.json`:

1. Run `codex plugin marketplace add bonchiang96/AI-with-ME`.
2. Install the ai-with-me plugin from the added marketplace.

The Codex CLI installs the Plugin in that environment, not in a ChatGPT account.

## 4. Dependencies

The System storage is Google Drive or GitHub, as System Rules name it.

- A Google Drive System needs Google Drive and Google Docs access.
- A GitHub System needs git and the gh CLI, or a GitHub connector, and push access to the System repository.
  It needs Google Drive and Google Docs access for assets, and for a Google Doc review copy when you ask for one.

The Plugin does not ship these connectors. Your host's integrations select the connector.
Each Skill declares its need in its compatibility line.

Missing Google or GitHub access never blocks installation.
At each Conversation start, the ai-with-me Skill checks actual access.
It explains any missing connector, capability or permission and discusses the next authorized step.

## 5. After installation

Start a Conversation and enter the System through the ai-with-me Skill. In Claude, type `/ai-with-me`.
It uses the System storage that your Project instruction names, or asks you: Google or GitHub.
For GitHub, it loads the GitHub storage module and reads System Rules from the repository.
For Google, it reads System Rules in the root folder and loads the storage module that System Rules name.
If you do not know the storage, it locates the Google Drive folder named “AI with me” and reads System Rules there.
When the System is confirmed absent, it starts Bootstrap.

## 6. Updates

An update reinstalls the whole plugin folder from a chosen commit of this Repository.
For the Claude desktop app, follow the steps with pictures in the [README](README.md#1-add-the-plugin).
Verify again that the host lists all eighteen Skills.
Installation and updates never change your records or governance resources.
A version number has the form X.Y.Z. After a release that raises X or Y, the General Meeting Agent proposes a Calibration.
It brings the Operating Guides in your System up to the new version, after you approve the changes.
A release that raises only Z needs no Calibration.
The installed Plugin runs normal work without routine GitHub reads.
