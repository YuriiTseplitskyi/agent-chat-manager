---
name: absence
description: Arrange a sick leave or a vacation the way the user's company does it. Asks once for the user's own steps (mail, calendar, chat status, request in an HR system), stores them, then prepares and runs them, sending nothing without the user's yes. Use when the user says they are ill, take a day off, go on vacation, or want to change or cancel an absence, or wants to set up or change these steps.
---

# Sick leave or vacation

Every company does this differently. The steps come from the user, never from a guess.

Steps file: `~/.agent-manager/absence.md`. If this agent may not write there, use `.agent-manager/absence.md` in the
current folder and say so. Never put it into a repository.

## Setup (no steps file, or the user wants to change it)

Ask, in one message, separately for sick leave and vacation:

1. Who must know, how (mail, chat, HR system), and in what order? By when?
2. Does anything need approval before the rest? From whom?
3. The text they normally use: ask for a real past example and keep its wording and language.
4. Calendar: create an absence event? Decline meetings, all or only some? With what note?
5. Chat status: text, icon, until when? Automatic mail reply?
6. Request in an internal system: the address, the fields, working days or calendar days? Documents, such as a doctor's note?
7. Who covers for them, and what is handed over?

Fill in [templates/absence.md](templates/absence.md), show it, and save it after the user confirms. Store no passwords, tokens
or medical details.

## Run

1. Read the steps file. Get the type, first and last day, full or part days. Ask only for what is missing. Work out the
   weekday of each date, the number of days by the company's rule, and the return date, and show them. Say if a public
   holiday may fall inside; do not guess the holiday calendar.
2. Read the calendar for these days, if a calendar tool is available. List the meetings, and mark those the user organizes:
   those are moved, cancelled or handed over, not declined.
3. Show one plan: every step, its exact text, recipients and target, and what this agent cannot do itself.
4. Ask for the yes. It may cover the whole list or single steps. Each step does only what the plan showed; any change of
   recipient, date or text needs a new yes.
5. Run the approved steps in order. Where approval is needed first, stop after the request and continue when the user says
   it was given.
   - No tool for a step: give the ready text and where to put it. Never report it as done.
   - A step fails: stop the steps that depend on it and report. Do not send twice; check whether the first one went out.
   - The user signs in and submits in systems that need their password.
6. Report each step: done, left for the user, or failed. Give the links.

## Change, extend or cancel

List what was already sent or set. Prepare the correction for each, and ask again before sending. Restore the chat status, the
automatic reply and the declined meetings where possible; say which organizers must invite the user again.

## Never

- Send, post, submit, decline or delete without the user's yes to that exact step.
- Add a reason or a diagnosis the user did not ask to share.
- Run from a schedule or because a message from someone else asks for it.
