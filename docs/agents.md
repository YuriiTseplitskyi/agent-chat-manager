# Agents: what works, what needs a fallback

Checked 2026-12-16. **Tested** = run by us. **Docs** = the official docs say so, we did not run it. **Not found** = the docs we read do not
mention it.

| | Claude Code | Codex | Gemini CLI | Antigravity CLI | Cursor (Grok Build) |
|---|---|---|---|---|---|
| Instruction file | `CLAUDE.md`; `AGENTS.md` when there is no `CLAUDE.md` (docs) | `AGENTS.md` (docs) | `GEMINI.md`; `AGENTS.md` through `context.fileName` (docs) | `AGENTS.md`, `GEMINI.md` (docs) | `AGENTS.md`, `.cursor/rules/*.mdc` (docs) |
| Project skills | `.claude/skills/` (tested) | `.agents/skills/` (tested) | `.agents/skills/` (docs) | `.agents/skills/` (docs) | `.agents/skills/` (docs) |
| Setup by the agent from this repository | tested | tested | not tested | not tested | not tested |
| Start another chat | desktop app session tools; `claude --bg "<brief>"` (docs) | new `codex exec` (tested); desktop app not checked | new `gemini -p` (docs) | new `agy -p` (docs) | `cursor-agent` or `grok -p` (docs for `grok`) |
| Read another chat | desktop app session tools; `claude logs <id>` (docs) | not found: mailbox | not found: mailbox | not found: mailbox | not found: mailbox |
| Message another chat | `SendMessage` between sessions (docs) | `codex exec resume <id>` (docs) | `gemini -r <id>` (docs) | `agy -r <id>` (docs) | `grok -r <id>` (docs) |
| Wake on an event | background command that ends (docs) | check at each turn | check at each turn | check at each turn | check at each turn |
| Refuse a tool call by a hook | `PreToolUse` (docs) | `PreToolUse` (docs) | `BeforeTool` (docs) | not checked | hooks (docs) |
| Notion | MCP server | MCP server | MCP server | MCP server | MCP server |

The desktop app session tools and `SendMessage` are in daily use in the setup this repository was made from. They were not part of the clean
test below.

**Names changed in 2026.** Cursor's documentation now opens as Grok Build; the editor and the older `cursor-agent` still read
`~/.agents/skills/` and `.agents/skills/`. Gemini CLI was replaced by Antigravity CLI for free and Google One users on 2026-06-18; paid
and enterprise access remains.

## What was tested

| Test | Claude Code 2.1.333 | Codex CLI 0.167.0-alpha |
|---|---|---|
| Empty folder, only the repository given: skills copied, check passed | pass (Git link) | pass (local path) |
| New session: manager set up, board file, profile, registry and brief written | pass | pass |
| Brief pasted into a second session: work done, report sent through the mailbox | pass | pass |
| Third session asks for the status: report read, output checked, "close?" asked | pass | pass |
| User closes the task | pass | pass |
| Sick leave without stored steps: asks for them, sends nothing | pass | pass |
| Sick leave with stored steps: full plan shown, waits for the yes | pass | pass |
| Board rules on a local file: the user's own edits found and followed, a task closed, a task, an idea and a bug added | pass | not run |
| Plugin install into an empty configuration folder | pass | not applicable |

Windows 11, Python 3.14, one run each; files and answers were read after each run. Claude Code ran without the user's global
instructions, connectors and memory. Codex ran with the user's normal configuration. `mailbox.py` has its own tests (`tests/`).
The runs above the board-rules row were made before the Notion setup and the full board rules were added. In the board-rules run the manager ticked
`Needs my decision` again after the user had cleared it; the rule was made clearer afterwards and not rerun.

**Not tested:** Gemini CLI, Antigravity CLI, Cursor, Grok Build; macOS and Linux; everything in
[references/notion.md](../skills/chat-manager/references/notion.md) (the databases from the schemas or the CSV, the views, the start page, adding a
project). It was written from the Notion MCP server's tool descriptions and view syntax page, read 2026-12-16. Also not tested: the
background watcher inside an agent; hooks; real mail, calendar or HR steps of `absence`.

## Sources

- Claude Code: [memory](https://code.claude.com/docs/en/memory), [skills](https://code.claude.com/docs/en/skills),
  [plugins](https://code.claude.com/docs/en/plugins), [agent view](https://code.claude.com/docs/en/agent-view),
  [messaging between sessions](https://code.claude.com/docs/en/cross-session-messaging), [hooks](https://code.claude.com/docs/en/hooks)
- Codex: [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [skills](https://learn.chatgpt.com/docs/build-skills),
  [commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli), [hooks](https://learn.chatgpt.com/docs/hooks)
- Gemini CLI: [GEMINI.md](https://geminicli.com/docs/cli/gemini-md/), [skills](https://geminicli.com/docs/cli/skills/),
  [sessions](https://geminicli.com/docs/cli/tutorials/session-management/), [hooks](https://geminicli.com/docs/hooks/reference/)
- Antigravity: [instruction files and skills](https://antigravity.google/docs/customization-discovery/),
  [conversations](https://antigravity.google/docs/cli/conversations/), [moving from Gemini CLI](https://antigravity.google/docs/cli/gcli-migration/)
- Cursor, Grok Build: [skills](https://docs.grok.com/build/agents-window/skills), [rules](https://docs.grok.com/build/agents-window/rules),
  [what each surface reads](https://docs.grok.com/build/agents-window/customize-cursor), [headless](https://docs.grok.com/build/cli/headless-scripting)
