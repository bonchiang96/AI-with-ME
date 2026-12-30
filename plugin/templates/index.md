# 01 Index

## 1. Operating Guide

1. **Purpose.** The index holds the key of each closed record of the Identity and shows where the record is.
   Closed records are closed Meetings and closed Job Records.
   A Meeting Agent index also lists registered Deliverables.
   Rows reference authoritative content and do not duplicate document bodies.

2. **Names.** It resides in the Identity's identity folder.
   - Google Drive: the file name is 01 Index.
   - GitHub: the file name is `01-Index.md`.

3. **Metadata.** The file needs no metadata beyond its title.

4. **Sections.** Chapter order depends on the Role:

   - A Meeting Agent index holds Deliverables first, then Meetings.
   - An Execution Agent index holds Jobs only.
   - A Service Agent index is a run log. It has its own Service Index template in the Plugin.

   Delete the Chapters that the Role does not use.
   Each Identity may amend its columns through Minutes.

5. **Formatting.**
   - Google Drive: use a Google Docs file with native tables.
   - GitHub: use Markdown under the Documents rule of System Rules, with pipe tables.

   Each key uses a letter and a number, such as M-0003:

   - D for Deliverable.
   - M for Meeting.
   - J for Job.

   Keys carry no Identity key.
   Deliverable Condition values are Draft, Stable, Frozen and Archived.

   Each Meeting has one row. The Meeting Record cell and the Minutes cell each link their own page.

   A From cell names the sender Identity and its record key, linked to that record.
   In the Jobs Chapter, the From cell names the sending Meeting the same way.
   The From cell of a Meeting's own Deliverable names this Identity and the M key, linked to the Final Minutes.
   The index lists what exists. Version history shows when a row changed.
   A Deliverable in System storage has the Locator of its container in 05 Deliverables as its Location.

6. **Local QA criteria.** Check these points after each new row:

   1. The key is verified and follows its sequence.
   2. Each record location is an exact, accessible Locator. A Meetings row holds two: the Meeting Record and the Minutes.
   3. Each Deliverable Location identifies its agreed storage place.
   4. A Deliverable row records a package or set, not every file.
   5. A row is added only after its record is in System storage and its Deliverable is in the agreed place.

## 2. Deliverables

| Key | Title | Type | Location | Condition | From |
| --- | --- | --- | --- | --- | --- |

## 3. Meetings

| Key | Date | Topic | Meeting Record | Minutes | Outcome |
| --- | --- | --- | --- | --- | --- |

## 4. Jobs

| Key | Date | Scope | Job Record location | From | Outcome |
| --- | --- | --- | --- | --- | --- |
