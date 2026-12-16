# Task board

The single source of truth for tasks. The user reads it without asking anyone, also on a phone.

- **Notion** fits well: pages hold the full text, and the board sits next to project start pages and a knowledge base. Create it with
  [notion.md](notion.md).
- Any other tracker with these fields works.
- Without one, use `<data>/board.md`, a table with the same columns, saved as UTF-8.

## Columns

| Column | Type | Who writes | Content |
|---|---|---|---|
| Task | title | manager | short name |
| ID | text | manager | kind + next number: `APP-7` |
| Project | select | manager | the project's name; not needed when the board holds one project |
| Kind | select | manager | the ID prefix: `APP` (project tasks), `IDEA`, `FIX` |
| Status | select | see below | Backlog, In Progress, Blocked, Done, Cancelled |
| Summary | text | manager | one line, at most 160 characters |
| Needs my decision | checkbox | task chat | ticked while the user must act |
| Question for me | text | task chat | the question in one line |
| Blocker | text | task chat | who or what it waits for |
| Chat | text or URL | manager | the chat that does it |
| Depends on | relation | manager | other tasks; Notion shows the reverse as `Blocks` |
| Created, Updated | date | whoever changes the row | |
| Last edited | automatic | Notion | helps to find the user's own edits |
| Knowledge | relation | whoever adds the page | knowledge pages about this task; appears by itself |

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

- **The row comes first.** A task is on the board before a chat starts on it.
- **ID** = kind + the highest number of that kind + 1. Compare as numbers (10 comes after 9) and read the board right before adding. IDs are
  never reused; a task that moves to another kind gets a new ID, and its chat is renamed.
- **One task, one chat, one name:** `<ID> <task title>`, the same for the row, the chat and any page made for the task.
- **Who writes.** A task chat writes only to its own task, plus new `IDEA` and `FIX` rows. Other rows change through the manager.
- **Ideas and bugs are rows too.** Something for later: `IDEA`, in Backlog, not started. Something broken: `FIX`, in Backlog, at once, with what
  happened, where and when, how often, the steps to reproduce it and the effect. `Project` says which project it is about.
- **Closing** needs the user's word. The steps are in [SKILL.md](../SKILL.md), "Closing a task".
- A state found stale is fixed in the same turn.

## The user edits the board too

The board wins over memory. Read the row before acting on it. Keep the last known Status of each ID in `<data>/<prefix>-board.json` and
compare at every full status. A change the manager did not make is the user's:

| The user | The manager |
|---|---|
| moved a task to Done | takes it as their word: runs the closing steps, tells its chat to stop |
| moved it to Cancelled | stops the work, writes one line in the body |
| moved it elsewhere | follows; asks only when a chat is in the middle of it |
| cleared `Needs my decision` | looks for the answer in the comments and the body, passes it on; asks if there is none |
| added a row without an ID | gives it the next ID and fills in the rest |

Report each such change in one line, then save the new state.
