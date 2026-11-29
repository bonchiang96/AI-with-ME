# 02 Inbox

## 1. Operating Guide

1. **Purpose.** The inbox receives Work Requests, Completion Notices and Information for this Identity.
   Other Identities write rows here. This Identity reads and processes them.
   One message is one row.

2. **Names.** It resides in the Identity's identity folder.
   - Google Drive: the file name is 02 Inbox.
   - GitHub: the file name is `02-Inbox.md`.

3. **Metadata.** The file needs no metadata beyond its title.

4. **Sections.** The file has these Chapters:

   1. Operating Guide.
   2. Messages.

5. **Formatting.**
   - Google Drive: use a Google Docs file with one native table.
   - GitHub: use Markdown under the Documents rule of System Rules, with one pipe table.

   Each row has five columns:

   1. Sent: the send date and time in the System Rules format.
   2. From: the sender Identity's exact Agent Key.
   3. Type: Work Request, Completion Notice or Information. A further Type is added through System Rules.
   4. Ref: the key of the closed record in the sender's index. Information may leave it empty.
   5. Message: the message text.

   Write messages in Strict Mode under the Global Writing Rules.
   A message references its record. It never copies a document body.

6. **Local QA criteria.** Check these points:

   1. The sender verifies its saved row.
   2. The receiver deletes each row after its matter has its place.

## 2. Messages

| Sent | From | Type | Ref | Message |
| --- | --- | --- | --- | --- |
