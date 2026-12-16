# The whole setup in Notion

```
Projects (page)                        the front door
├── Tasks (database)                   one board for all projects; columns and rules: task-board.md
├── Knowledge (database)               what outlives a task
├── <Project A>: Start here (page)     key links, open tasks of A, knowledge of A
└── <Project B>: Start here (page)
```

How the parts connect: the `Project` column has the same value in both databases, so each start page shows only its own rows.
The relation `Tasks` in Knowledge appears as `Knowledge` on the task. A task row links its chat. The project's
instruction file links its start page, so every chat finds it.

If other people must see one project's tasks but not the rest, give that project its own board with the same columns and views.

## Set it up from an empty account

Before the first step:

- The Notion MCP server is connected (`https://mcp.notion.com/mcp`, the user signs in). If it cannot be, use "By hand" below.
- The user's request to set it up is the permission for these steps. Know the first project's name and prefix: propose the prefix (see
  "Add a project", step 1), say both in one line and go on unless the user objects.
- Look for a `Projects` page. If it exists, reuse what is there and create only what is missing.
- Read `notion://docs/notion-flavored-markdown-spec` and `notion://docs/view-dsl-spec` with the fetch tool. Tool names may carry a prefix in
  your agent; the tool's own description gives the exact arguments.
- `<tasks>` and `<knowledge>` below are data source ids (`collection://…`). The create call returns them; later, fetch the Projects page or
  read them from the profile.

1. **Projects page.** `notion-create-pages` without a parent, title `Projects`. It is private; the user moves or shares it. Text:
   "One start page per project. Tasks and Knowledge are shared by all projects. Only the manager chat edits existing knowledge pages."
2. **Task board.** `notion-create-database`, title `Tasks`, parent = the Projects page. Put the real project name and prefix
   in place of `Example app` and `APP`:

   ```sql
   CREATE TABLE (
     "Task" TITLE,
     "ID" RICH_TEXT,
     "Project" SELECT('Example app':blue),
     "Kind" SELECT('APP':blue, 'IDEA':yellow, 'FIX':red),
     "Status" SELECT('Backlog':gray, 'In Progress':blue, 'Blocked':orange, 'Done':green, 'Cancelled':brown),
     "Summary" RICH_TEXT,
     "Needs my decision" CHECKBOX,
     "Question for me" RICH_TEXT,
     "Blocker" RICH_TEXT,
     "Chat" RICH_TEXT,
     "Created" DATE,
     "Updated" DATE,
     "Last edited" LAST_EDITED_TIME
   )
   ```

   Then `notion-update-data-source` on `<tasks>`:
   `ADD COLUMN "Depends on" RELATION('<tasks>', DUAL 'Blocks' 'blocks')`
3. **Board views.** `notion-create-view` with `database_id` = the board, `data_source_id` = `<tasks>`:

   | Name | Type | Configure |
   |---|---|---|
   | Needs me | table | `FILTER "Needs my decision" = TRUE; SORT BY "Updated" DESC` |
   | In progress | table | `FILTER "Status" = "In Progress"; SORT BY "Updated" DESC` |
   | Open by project | table | `FILTER "Status" IN ("Backlog", "In Progress", "Blocked"); GROUP BY "Project"` |
   | Board | board | `GROUP BY "Status"` |

   The view Notion made with the database stays as the list of all tasks.
4. **Knowledge.** `notion-create-database`, title `Knowledge`, parent = the Projects page:

   ```sql
   CREATE TABLE (
     "Title" TITLE,
     "Project" SELECT('Example app':blue),
     "Type" SELECT('Reference':blue, 'Decision':purple, 'Handoff':orange, 'Links':green, 'Meeting':yellow, 'Experiment':pink),
     "Summary" RICH_TEXT,
     "Status" SELECT('Current':green, 'Stale':orange, 'Superseded':brown, 'Archived':gray),
     "Last verified" DATE,
     "Source" RICH_TEXT,
     "Tasks" RELATION('<tasks>', DUAL 'Knowledge'),
     "Created" CREATED_TIME,
     "Last edited" LAST_EDITED_TIME
   )
   ```
5. **First project.** Do "Add a project" from its step 3 (Start page) to its end. Its steps 1 and 2 are already done.

**By hand**, about the same result:

1. Make a page `Projects`. Import [../templates/task-board.csv](../templates/task-board.csv) into it as `Tasks`, delete the example row,
   set the column types from [task-board.md](task-board.md), add the columns the file does not have (`Depends on`,
   `Last edited`) and the views above with Notion's filter and group menus.
2. Add a database `Knowledge` with the columns and options above; `Tasks` is a two-way relation to the board.
3. For each project add a page `<Project>: Start here` with the text from "Add a project"; type `/linked` to place each filtered view.

## Daily work with tasks

The rules are in [task-board.md](task-board.md); these are the calls.

| Need | Call |
|---|---|
| What waits for the user, what is open | `notion-query-data-sources`, mode `view`, the view's link |
| Next ID | the same tool, mode `rows`, filter `Kind` = the prefix, only the ID column, all pages of the answer; take the highest number |
| Add a task | `notion-create-pages` with the data source `<tasks>` as parent: columns as properties, the description as content |
| Change fields | `notion-update-page`, command `update_properties` |
| Add an artifact link or the `Result` | `notion-update-page`, command `insert_content`; never `replace_content` |
| Post progress or a result | `notion-create-comment` on the task page |
| Read answers of the user | `notion-fetch` of the task page and `notion-get-comments` |
| Find the user's edits | mode `rows`, filter `Last edited` on or after the day of the last check; compare Status with the saved one |

Fetch the data source once per session for the exact column names. `ID` is written as `userDefined:ID`, a date as `date:Updated:start`, a checkbox as
`__YES__` or `__NO__`, a relation as a list of page links. Mode `sql` may be limited by the Notion plan; `rows` and `view` are enough.

## Add a project

The user says one sentence, such as "Add a project: garden planner". Say the name and the proposed prefix in one line and go on unless
the user objects; ask only for what you cannot propose. Keep the user's spelling of the name everywhere.

1. **Prefix.** 2-5 letters from the name that no `Kind` uses yet, such as `GP`. A project with separate areas of work may have one per area.
2. **Values.** `notion-update-data-source`: add the name to `Project` on both databases and the prefix to `Kind` on the board.
   `ALTER COLUMN "Project" SET SELECT(…)` removes every option it does not list, and the same for `Kind`: fetch the current options and list
   them all plus the new one.
3. **Start page.** `notion-create-pages` under the Projects page, title `<Project>: Start here`. Leave out what is not known yet
   instead of inventing it:

   ```markdown
   <What the project is, in one or two sentences.> Task prefixes: <APP>.

   ## Key links

   | Name | What it is | Added |
   | --- | --- | --- |
   | [<name>](<link>) | <code, documents, data, dashboard> | <date> |

   ## Open tasks
   ```

   Then `notion-create-view` with `parent_page_id` = this page. A view lands at the end of the page, so keep this order:
   - on `<tasks>`, table "Open tasks": `FILTER "Project" = "<Project>"; FILTER "Status" IN ("Backlog", "In Progress", "Blocked"); GROUP BY "Status"`
   - add the heading `## Knowledge` with `notion-update-page`, command `insert_content`
   - on `<knowledge>`, table "Knowledge": `FILTER "Project" = "<Project>"; FILTER "Status" != "Archived"; GROUP BY "Type"`
4. **On this computer.** Profile and registry in the project's `<data>` folder (SKILL.md, "First use"). Fill in the links, the data source ids, the
   `Project` value and the prefixes; ask for the project folder if it is not clear, leave the other fields for the manager's first use. Add one
   line to the instruction file the agent reads there (`AGENTS.md`, `CLAUDE.md`; create `AGENTS.md` if there is none):
   `Project start page: <link>. Project value in Tasks and Knowledge: <Project>. How we use them: the chat-manager skill.`
5. **Sidebar.** If the agent's app has chat groups, make one with the project's name; the manager chat (`<APP> Manager`) and every task
   chat go there. Without groups the registry is the list.
6. **Links and files** the user gives, now or later, go into Key links. Files stay where they are; Notion holds the link.
7. **Check.** Fetch the Projects page and the start page: the start page is listed under Projects, has two views, and each view filters by this
   project. The options that were there before are still in both databases. Tell the user what was created, with links, and what was skipped.

## Knowledge pages

What belongs here and what belongs elsewhere: the table "Where things are written" in [SKILL.md](../SKILL.md).

Title is `<Project>: <topic>`. Summary is one line: which question the page answers. Last verified is the day someone checked it
against the real thing. Source says where the fact comes from.

**Read.** Filter by Project, choose by Title and Summary, open the page. A page marked Stale, or last verified over 60 days ago, is checked against the
real thing before anyone relies on it.

**Write.**

- Every chat may add. Look for an existing page first. There is one: add a comment with the new fact and its source. There is none:
  create a page with every column filled, on one topic.
- Only the manager edits existing knowledge pages and start pages, with small edits, never by replacing the whole page.
- When a task closes, the manager moves its lasting facts and the comments into the pages, sets `Last verified` and resolves the comments.
- The manager keeps `Status` true; other chats say it in a comment. A fact found wrong and not yet fixed: `Stale`. A page replaced by a newer
  one: `Superseded`, with a link to the new page in its first line. No longer needed: `Archived`. Nothing is deleted.

**Decisions.** One page per decision that steers later work: what was decided, when, the options, the reasons with numbers, what would change
it. The rule itself goes into the instruction file or skill. A reversed decision is Superseded by the new one.
