# agent-chat-manager

Skills for any coding agent: `skills/chat-manager` (one manager chat per project) and `skills/absence` (sick leave, vacation).

- Asked to set this up, connect or install it: follow [SETUP.md](SETUP.md).
- Asked to change it: the content lives only in `skills/`. `CLAUDE.md`, `GEMINI.md` and `.claude-plugin/` only point to it.
  Run `python -m unittest discover tests` after a change to the script.
- Never commit a user's data: profiles, registries, absence steps, names, addresses, tokens.
