# System Rules

## 1. Operating Guide

1. **Purpose.** System Rules express the user's shared operating conventions for the System.
   They govern document creation, locations and storage structure, and resource maintenance.
   Chapter 4 holds the Local System Rules for local working.
   Every rule in the Plugin is a default. System Rules take priority over it and are the one place for an override.
   A user who is not the Plugin's author changes the behaviour of the Plugin through a rule here.

   The Doc “System Rules” in the Google Drive root folder is the entry point of a Conversation that starts in Google Drive.
   The default name of the root folder is “AI with me”.
   Its Storage Rules name the System storage.
   - Google Drive System: this Doc holds every active rule.
   - GitHub System: this Doc holds only Chapter 1 and Storage Rules rules 1 and 2. The repository file `System_Rules.md` holds every active rule.

   In a GitHub System, the folder “AI with me” holds only this Doc and one folder per Agent Key. The Agent Key folder holds assets, and a Google Doc review copy when the user asks for one. The Agent trashes a review copy after the agreed changes are committed. An asset stays in Google Drive.

2. **Names.**
   - Google Drive: the file name is System Rules. It resides in the System Root. The default name of the System Root is “AI with me”.
   - GitHub: the Doc System Rules in “AI with me”, and the file `System_Rules.md` in the repository root.

3. **Metadata.** The file needs no metadata beyond its title.

4. **Sections.** The file has these Chapters:

   1. Operating Guide.
   2. Storage Rules.
   3. User Communication Overrides.
   4. Local System Rules.

   Chapter 2 starts with the starter rules for the System storage, numbered in sequence.
   - Google Drive System: System storage, Documents, Page names, Date and time, Sub-agent loop maximum, and Retired Identity folder.
   - GitHub System: System storage, Repository, Branch, Documents, Page names, Date and time, Sub-agent loop maximum, and Retired Identity folder.

   The user may add rules, such as a further inbox Type or a rule that overrides the Plugin.
   Chapter 3 holds user overrides of the Global Communication Rules. Agents read them once at Conversation start and again after a compaction.
   Chapter 4 starts with the decided local rules.
   Local Bootstrap adds the local root path and other local rules to Chapter 4, following Section 8.5 of the ai-with-me Skill.

5. **Formatting.**
   - Google Drive: use a Google Docs file.
   - GitHub: use Markdown under the Documents rule in Chapter 2.

   Use numbered rules.
   Keep one rule per point.

6. **Local QA criteria.** Check these points after each change:

   1. Each rule is a user-defined convention.
   2. Each rule belongs to the Chapter that owns its meaning.
   3. The file holds only current truth.
   4. In a GitHub System, the Doc and `System_Rules.md` name the same storage and repository.

## 2. Storage Rules

1. **System storage:** 
2. **Repository (GitHub only):** 
3. **Branch (GitHub only).** Every Agent commits straight to `main`.
4. **Documents.**
   - Google Drive: create documents as Google Docs. Use heading styles for headings and native tables for tables.
   - GitHub: create documents as Markdown files. Each file starts with one `#` title.
     Numbered Chapters are `##` headings and Sections are `###` headings. Use pipe tables for tables.
     Write metadata as `Name: value`.
5. **Page names.**
   - Google Drive: name each Tab with the pattern date — Topic — key. An example is 2026-10-27 — Plugin Build — J-0256.
   - GitHub: a number prefix ends with a dash, such as `00-` and `01-`. Words inside one part are joined with an underscore.
     The parts of a page name are separated by a dash: date, time, Topic and key.
     An example is `2026-10-27-Plugin_Build-J-0256.md`. An Agent Key keeps its registered form, such as `general-meeting`.
6. **Date and time.** Write each date and time as YYYY-MM-DD HH:MM in 24-hour time.
   Add the time-zone abbreviation. An example is 2026-10-27 19:45 MYT.
7. **Sub-agent loop maximum.** The default is three rounds.
   The Parent agrees the maximum for a task with the user, mainly by quota.
8. **Retired Identity folder.** When an Identity becomes Inactive or Archived, keep its identity folder and records unchanged.
   A Calibration still updates the folder.
   This is the default. The user may set another arrangement.

## 3. User Communication Overrides

## 4. Local System Rules

1. **Local folder arrangement.** The local root holds one folder per Identity, named by its Agent Key.
   Each Identity folder holds one folder per Meeting or Job.
   Name each Meeting or Job folder like its record page.
   In a GitHub System, each Identity folder also holds the clone `_hub/`.
2. **System storage resources.** Keep System Context, Identity Context, the index and the inbox in System storage.
3. **Record return.** Return the Meeting Record and Final Minutes to System storage at Meeting close.
   Return the Job Record to System storage at Job completion.
4. **Indexing and announcement.** Index or announce work only after its record is in System storage.
   Its Deliverable must also be in the agreed storage place.
