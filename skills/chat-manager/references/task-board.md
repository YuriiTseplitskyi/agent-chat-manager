# Task board

One database per project, the single source of truth. The user reads it without asking anyone, also on a phone.
Notion fits well (an MCP server exists, pages hold the full text); any tracker with these fields works. Without one,
use `<data>/board.md`, a table with the same columns, saved as UTF-8.

## Columns

| Column | Type | Who writes | Content |
|---|---|---|---|
| Task | title | manager | short name |
| ID | text | manager | kind + next number: `APP-7` |
| Kind | select | manager | `APP` (project tasks), `IDEA`, `FIX` |
| Status | select | see below | Backlog, In Progress, Blocked, Done, Cancelled |
| Summary | text | manager | one line, at most 160 characters |
| Needs my decision | checkbox | task chat | ticked while the user must act |
| Question for me | text | task chat | the question in one line |
| Blocker | text | task chat | who or what it waits for |
| Chat | URL or text | manager | the chat that does it |
| Depends on | relation | manager | other tasks |
| Created, Updated | date | whoever changes the row | |

The page body holds the full description, then `Artifacts` (links as soon as they exist), then `Result` at closing.
Progress and results are comments.

## Statuses

| Status | Meaning | Set by |
|---|---|---|
| Backlog | not started | manager |
| In Progress | a chat works on it | task chat or manager |
| Blocked | waits for a person, hardware, another task or an event; `Blocker` says which | task chat or manager |
| Done | the user said it is finished | manager only |
| Cancelled | dropped, with a reason in the body; rows are never deleted | manager only |

`Blocker` has two forms the user can scan for. Both tick `Needs my decision`:

- `❗ <answer needed, at most 8 words>`: a chat waits for the user. Cleared when the chat shows it has the answer, not when
  the answer was sent.
- `✅ Finished: <result>; close?`: the work is complete and only the user's word is missing.

## Rules

- A task chat writes only to its own task. Other rows change through the manager.
- The user edits the board too, and the board wins over memory. Read the row before acting on it. A task the user moved
  to Done is their word that it is finished: run the closing steps.
- A state found stale is fixed in the same turn.

## Create it in Notion

With the Notion MCP server connected, call its create-database tool with this schema (replace `APP`):

```sql
CREATE TABLE (
  "Task" TITLE,
  "ID" RICH_TEXT,
  "Kind" SELECT('APP':blue, 'IDEA':yellow, 'FIX':red),
  "Status" SELECT('Backlog':gray, 'In Progress':blue, 'Blocked':orange, 'Done':green, 'Cancelled':brown),
  "Summary" RICH_TEXT,
  "Needs my decision" CHECKBOX,
  "Question for me" RICH_TEXT,
  "Blocker" RICH_TEXT,
  "Chat" RICH_TEXT,
  "Created" DATE,
  "Updated" DATE
)
```

Then add `Depends on` as a relation of the database to itself, and these views: open tasks grouped by Kind, In Progress,
Needs me (`Needs my decision` ticked), a board by Status, all tasks.

By hand: import [../templates/task-board.csv](../templates/task-board.csv) into Notion and set the column types from the table above.

## Knowledge pages (optional)

A second database for what outlives one task: reference pages, decisions and their reasons, handoffs, links. Columns:
Title, Project, Type, Summary, Status (Current, Stale, Superseded), Last verified, Source. Every chat may add a page or a comment;
only the manager edits existing pages. Rules stay in instruction files and skills, data stays where it is, secrets go nowhere.
