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
├── Tasks          one board: status, what waits for you, which chat does it
├── Knowledge      facts, decisions and their reasons, handoffs, links
└── <Project>: Start here     key links, its open tasks, its knowledge
```

After the setup below, the agent builds it in an empty account and adds a project on one sentence ("Add a project: garden planner"):
[how it is set up and used](skills/chat-manager/references/notion.md). Notion is optional; a local file works as the board.

## Connect it

Give your agent the link to this repository and say:

> Set this up for me, for this project only.

It follows [SETUP.md](SETUP.md). Claude Code, Codex, Gemini CLI, Antigravity CLI, Cursor (now Grok Build) and any agent that
reads Markdown files. What works where and what was tested: [docs/agents.md](docs/agents.md).

Your data (profile, registry, absence steps) stays on your computer in `.agent-manager/`, never in this repository.

Scheduled briefs, audits and time tracking are a separate repository, [agent-scheduled-tasks](https://github.com/YuriiTseplitskyi/agent-scheduled-tasks).

## Licence

[MIT](LICENSE)
