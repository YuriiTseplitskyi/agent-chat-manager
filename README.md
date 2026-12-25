# agent-chat-manager

One chat that runs all the others. You talk to a manager chat; it starts a chat per task with a full brief, follows them,
checks their claims, brings back results and questions, and keeps a task board you can read anywhere.

```
you <-> manager chat <-> task chats
              |
          task board (Notion or any tracker)
```

## What is inside

| Skill | Does |
|---|---|
| [chat-manager](skills/chat-manager/SKILL.md) | briefs, registry, quiet watcher, resuming stopped chats, relaying without loss, when to ask you, closing tasks |
| [absence](skills/absence/SKILL.md) | sick leave or vacation by your company's own steps, which it asks for once; sends nothing without your yes |

Templates: [task brief](skills/chat-manager/templates/brief.md), [project profile](skills/chat-manager/templates/profile.md),
[chat registry](skills/chat-manager/templates/registry.md), [task board](skills/chat-manager/references/task-board.md).

## In Notion

```
Projects
├── Tasks                     every task, idea and bug of every project
├── Knowledge                 facts, decisions and their reasons, links
└── <Project>: Start here     key links, its open tasks, its knowledge
```

The task board is the main part. Each task has an ID, a status, a link to its chat, and its results as comments. A view "Needs me" shows only
what waits for you: ❗ a question to answer, ✅ finished work to close. Only you decide that a task is done, and what you change on the board by
hand counts: [how the board works](skills/chat-manager/references/task-board.md).

After the setup below, the agent builds it in an empty account and adds a project on one sentence ("Add a project: garden planner"):
[setup and daily calls](skills/chat-manager/references/notion.md). Notion is optional; a local file works as the board.

## Connect it

Give your agent the link to this repository and say:

> Set this up for me, for this project only.

It follows [SETUP.md](SETUP.md). Claude Code, Codex, Gemini CLI, Antigravity CLI, Cursor (now Grok Build) and any agent that
reads Markdown files. What works where and what was tested: [docs/agents.md](docs/agents.md).

Your data (profile, registry, absence steps) stays on your computer in `.agent-manager/`, never in this repository.

Scheduled briefs, audits and time tracking are a separate repository, [agent-scheduled-tasks](https://github.com/YuriiTseplitskyi/agent-scheduled-tasks).

## Test

Python 3.10+, no packages to install:

```
python -m unittest discover tests
```

## Licence

[MIT](LICENSE)
