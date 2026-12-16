# Guards: rules checked by code

A written rule is forgotten after a long session; a hook is not. Add one when the same rule was broken twice. Most agents
run a command before a tool call and let it refuse; see the hooks page of your agent's docs.

| Guard | Runs | Does |
|---|---|---|
| Own task only | before a board write | a chat titled `<ID> …` may write only to that task, new `IDEA` and `FIX` rows and new knowledge pages; refuses Done, Cancelled and deletes |
| Publish text | before a commit, PR or comment | refuses local paths, private hosts, tokens, names that must not appear |
| Main branch | before a push or merge | refuses the main branch |
| Reload after compaction | when a compacted session starts | tells the chat to re-read its skill, profile and task before continuing |
| Waiting for permission | on a permission prompt | adds a line to a file or shows a notification, so the user knows which chat waits |

A guard names what to fix in its refusal, has a test, and shows its own failure instead of passing silently. A chat that is
refused fixes the cause and never works around the guard.
