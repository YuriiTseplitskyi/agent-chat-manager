# Task board

The single source of truth for tasks. The user reads it without asking anyone, also on a phone, and sees at once what waits for them.
The manager owns its upkeep: the board changes in the same turn as the thing it describes.

- **Notion** fits well: create the board and the pages around it with [notion.md](notion.md).
- Any other tracker with these fields works.
- Without one, use `<data>/board.md`, a table with the same columns, saved as UTF-8. Descriptions and results go into
  `<data>/tasks/<ID>.md`, comments at the end of that file.

## Columns

| Column | Type | Who writes | Content |
|---|---|---|---|
| Task | title | manager | short name |
| ID | text | manager | kind + number: `APP-7` |
| Project | select | manager | the project's name; not needed when the board holds one project |
| Kind | select | manager | the ID prefix: an area of work of a project (`APP`), or `IDEA`, `FIX` |
| Status | select | see "Statuses" | Backlog, In Progress, Blocked, Done, Cancelled |
| Summary | text | manager; the task chat for its own task | one line, at most 160 characters: what it gives, or where it stands |
| Needs my decision | checkbox | task chat | ticked while the user must act |
| Question for me | text | task chat | the question in one line |
| Blocker | text | task chat | what the task waits for, in the forms below |
| Chat | text or URL | manager | the chat that does it |
| Depends on | relation | manager | tasks that must finish first; Notion shows the reverse as `Blocks` |
| Created, Updated | date | whoever adds or changes the row | `Updated` moves with every change |
| Last edited | automatic | Notion | finds the user's own edits |
| Knowledge | relation | automatic | knowledge pages about this task |

## The task page

```
<Description: what to do and why, in the user's words; what "done" means>

## Artifacts
- <link>: <what it is>          added as soon as it exists, not at the end

## Result                       added at closing
```

Progress and results are comments: what was done with numbers, what was not done or not verified, links. The description is never rewritten;
a changed scope is a dated line under it.

## Creating a task

1. The user names a task, even in passing or "not now": the manager adds the row in the same turn. It never assumes that the user did.
2. Look for a duplicate. There is one: merge into it and say so.
3. **ID** = kind + the highest number of that kind + 1. Compare as numbers (10 comes after 9) and read the board right before adding. IDs are never
   reused.
4. Fill Task, ID, Project, Kind, Status `Backlog` (`In Progress` when work starts now), Summary, Created, Updated. The description goes into the page,
   with "Done when" numbered `D1`, `D2`, …: one checkable statement each.
5. Ask what only the user can give before the work can run: an access, a token or secret, a person or hardware, a go. Write each under
   `Needs from the user` in the page, one line: what and where, never a secret value. While one is open, the task is Blocked with it in
   Blocker, and no chat starts the part that needs it. When the user says it is done, clear the line and move the task on. Choices the
   manager or the chat can make are not prerequisites.
6. Tell the user the ID.

| The user says or a chat finds | Row |
|---|---|
| work to do | kind of its area |
| "an idea", "for later", "just write it down" | `IDEA`, Backlog, not started |
| something broken | `FIX`, Backlog, at once and not fixed on the way: what happened, where and when, how often, steps or data to reproduce, the effect, a likely fix |

`Project` says which project an idea or a bug belongs to. A task that moves to another kind gets a new ID, the old one stays in its text, and its chat is renamed.

## Task and chat

- The row exists before a chat starts on the task.
- **One task, one chat, one name:** `<ID> <task title>`, the same on the board, in the chat title and on any page made for the task, with no other
  prefix. A renamed task renames its chat; a chat that takes over another task gets that task's name.
- `Chat` links the chat as soon as it starts. Notion opens only web links: for a chat in a desktop app, write its id as text, or link a small
  web page that redirects to the app.
- The brief carries the link to the task. A chat that runs several tasks gets one link per task and keeps each of them current.
- A task chat writes only to its own task: comments, Artifacts, Summary, Updated, Status (In Progress or Blocked), Blocker and the two decision
  fields. It never replaces the whole text of the page. It may add `IDEA` and `FIX` rows. Everything else goes to the manager as a request, and such a
  request is not the user's word.

## Statuses

| Status | Meaning | Set by |
|---|---|---|
| Backlog | not started | manager |
| In Progress | a chat works on it, or the work is finished and waits for the user's word | task chat or manager |
| Blocked | waits for a person, hardware, another task or an event | task chat or manager |
| Done | the user said it is finished | manager only |
| Cancelled | dropped, with the reason in the page; rows are never deleted | manager only |

## When a task waits

| It waits for | Blocker | Needs my decision | Question for me | Status |
|---|---|---|---|---|
| the user's answer, choice, review or yes | `❗ <what is needed, at most 8 words>` | ticked | the question in one line | In Progress |
| the user's word to close it | `✅ Finished: <result, at most 8 words>; close?` | ticked | `Close <ID>?` and what is not verified | In Progress |
| someone or something else | one plain line: who or what | not ticked | empty | Blocked |
| nothing: the user put it off | `Parked by the user: <why>`, such as `Parked by the user: after the trip` | not ticked | empty | Backlog, or Blocked if work had started |

- The task chat sets these itself and reports to the manager at once. The manager checks: whenever it hears from a chat or reads one, it
  compares the chat's last message with the row and fixes what the chat missed, in the same turn.
- **✅ needs evidence.** Set it only when the result has one line per Done-when item: `D1: pass | fail | not-verified - <evidence>`, where
  evidence is a command and its outcome, a number, a link or a file, never "ok". A `fail` keeps the work going; `not-verified` items go into
  Question for me. A missing line goes back to the chat before the ✅.
- **❗ before ✅.** A finished task with an open question shows ❗ until it is answered.
- **Clearing ❗.** Clear all three fields when the chat shows that it has the answer: its reply, its report or its next step. Sending the answer is
  not proof.
- **An open question dialog** in a chat is a ❗ too. Such a chat sends no report, and messages to it wait until the user answers in its
  window: tell the user so.
- **Clearing ✅.** The user asks for more or a check fails: remove it, the work goes on.
- **Parked:** no chat resumes it, also after a restart or a usage limit, until the user says so. Then clear the line.
- **Unblocked:** clear the line; back to In Progress, or to Backlog if work never started.

## Closing

Only on the user's word. The steps are in [SKILL.md](../SKILL.md), "Closing a task".

## The user edits the board too

The board wins over memory. Read the row before acting on it. Keep the last known Status of each ID and the time of the check in
`<data>/<prefix>-board.json`; compare at every full status and when the user comes back after a while. A change that no chat made is the user's:

| The user | The manager |
|---|---|
| moved a task to Done | takes it as their word: runs the closing steps, tells its chat to stop |
| moved it to Cancelled | stops the work, moves the chat to Inactive, writes one line in the page |
| moved it to another status | follows; asks only when a chat is in the middle of it and the move is unclear |
| cleared `Needs my decision` | looks for the answer in the comments and the page, passes it to the chat; asks if there is none. Does not tick it again for the same question |
| edited the text or another field | works from the new text, tells the chat |
| added a row without an ID or a status | gives it the next ID, Backlog, and fills in the rest |

Report each change in one line ("APP-7: you moved it to Done; closed"), then save the new state. The manager's own changes update the file too.
