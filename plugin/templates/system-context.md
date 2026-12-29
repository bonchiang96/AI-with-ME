# System Context

## 1. Operating Guide

1. **Purpose.** System Context is the central authority for Identity registration.
   It holds the current System configuration.
   Routine progress belongs in its owning records or current Identity references.

2. **Names.** It resides in the System Root.
   - Google Drive: the file name is System Context. The System Root is the Google Drive root folder. Its default name is “AI with me”.
   - GitHub: the file name is `System_Context.md`. The System Root is the repository root.

3. **Metadata.** The file needs no metadata beyond its title.
   Version history records changes.

4. **Sections.** The file has these Chapters:

   1. Operating Guide.
   2. Identity Registry.
   3. Knowledge Base Folder.
   4. Governance.

5. **Formatting.**
   - Google Drive: use a Google Docs file. Use a native table for the Identity Registry.
   - GitHub: use Markdown under the Documents rule of System Rules. Use a pipe table for the Identity Registry.

   Each Identity has one Registry row with five fields:

   1. Agent Key: the exact Agent Key.
   2. Role: Meeting Agent, Execution Agent, Service Agent or Managing Agent.
   3. Responsibility and Scope: one line or a few sentences.
   4. Location: the Locator of the identity folder.
   5. Status: Active, Inactive or Archived.

   Keep the directory compact.
   Add a field only when it serves a genuine directory purpose.
   Inactive or archived Identities remain registered but leave normal active choices.
   The Retired Identity folder rule of System Rules sets what happens to the identity folder after a Status change.

   The Responsibility and Scope of a Service Agent begins with the Meeting Identity it serves.
   When a Service Agent becomes Inactive or Archived, its governing Meeting Agent stops or removes its scheduled task.

   At most one Identity has the Role Managing Agent.
   Its registration authorizes it to instruct every other Identity on its way of working.

   Chapter 3 holds the Locators of the Knowledge Base folder and its 00 Operating Guide.
   Chapter 4 names the General Meeting Agent: the Identity that owns System Governance.
   It also holds the Calibrated Plugin version: the Plugin version at System setup or at the last Calibration.
   An example is 1.0.0. The General Meeting Agent writes it at the end of each Calibration.
   Bootstrap fills the Registry, Chapter 3 and Chapter 4.

6. **Local QA criteria.** Check these points after each change:

   1. Each Identity has exactly one registration.
   2. Each registration has every Registry field.
   3. Each Location opens the registered identity folder, or the place that System Rules set for a retired Identity.
   4. The Knowledge Base Folder Chapter opens the folder and its 00 Operating Guide.
   5. Chapter 4 names exactly one registered Identity with Status Active.
   6. Chapter 4 holds the Calibrated Plugin version.
   7. At most one registered Identity has the Role Managing Agent.
   8. The file holds only current truth.

## 2. Identity Registry

| Agent Key | Role | Responsibility and Scope | Location | Status |
| --- | --- | --- | --- | --- |

## 3. Knowledge Base Folder

## 4. Governance

General Meeting Agent: 

Calibrated Plugin version:
