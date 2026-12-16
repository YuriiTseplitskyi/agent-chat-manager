# Setup, for the agent

You were given the link to this repository and asked to set it up.

1. **Get the files.** Clone the repository to a temporary folder outside the project, or download it. "This project" below is the
   folder the user works in, never this repository. If access is refused, ask the user to sign in
   to the Git host; do not ask for a token.
2. **Ask one question:** for this project only, or for all projects? Default: this project.
3. **Copy every folder in `skills/`** into the skills folder of your agent:

   | Agent | This project | All projects |
   |---|---|---|
   | Claude Code | `.claude/skills/` | `~/.claude/skills/` |
   | Codex | `.agents/skills/` | `~/.agents/skills/` |
   | Gemini CLI, Antigravity CLI | `.agents/skills/` | `~/.agents/skills/` |
   | Cursor (Grok Build) | `.agents/skills/` | `~/.agents/skills/` |
   | Any other | your skills folder, or `.agents/skills/` | same |

   A folder with the same name exists: show the difference and ask before replacing it.
   Claude Code asks the user before it writes into `.claude/`. If the write is refused, say which folder to allow and stop.
   No skills support: copy to `.agents/skills/` and add one line per skill to the instruction file your agent reads
   (usually `AGENTS.md`): `When <the skill's description applies>, read .agents/skills/<name>/SKILL.md and follow it.`
4. **Check.** Every copied `SKILL.md` exists, and
   `python <skills folder>/chat-manager/scripts/mailbox.py --dir <temporary folder> list` prints `nothing`
   (Python 3.9 or newer; on some systems the command is `python3`). Without Python, reports are written by hand as files.
5. **Tell the user** what was copied and where, that a new session may be needed to see the skills, and how to start:
   - "Set up a manager for this project": `chat-manager`, part "First use".
   - "Set up my sick leave and vacation steps": `absence`, part "Setup".
   - "Set up my projects in Notion" or "Add a project: <name>": `chat-manager`, file `references/notion.md`.
6. **Connect Notion** only when the user starts the manager and wants the board there: its official MCP server is
   `https://mcp.notion.com/mcp`; the user signs in. Then follow `chat-manager/references/notion.md`: projects page, task board,
   knowledge base, a start page per project.

Limits: change only the skills folder, plus the one instruction line if it is needed. Do not touch global settings, hooks or
permissions. Do not start chats, create databases or send messages during setup; Notion is a separate request that comes after it.

**Undo:** delete the copied folders and the added line.

**Claude Code as a plugin** (updates with one command, works in all projects):

```
/plugin marketplace add <the repository link>
/plugin install agent-chat-manager@agent-chat-manager
```

**Gemini CLI from Git:** `gemini skills install <the repository link> --path skills/chat-manager`, the same for `skills/absence`.
