# AI Commit Traceability

## Problem
AI-assisted coding sessions often contain useful context that never makes it into git:
- why a change was made
- alternatives that were considered
- assumptions and dead ends
- the human prompts that shaped the result

Teams usually end up with one of two bad outcomes:
- the commit is too terse to capture the real rationale
- the full conversation is too noisy or bulky to live in the repository

## Idea
Keep git commits compact, but add a lightweight pointer back to the AI session that produced the change.

That means:
- normal commit subject
- short `Why` block in the commit body
- short `What` block in the commit body
- stable trailers that identify the AI session

Example:

```text
Add Codex traceability helper and paginate listings

Why:
- make Codex-assisted commits traceable back to their chat rationale
- scan paginated listing pages so qualifying items are not missed beyond page one

What:
- document Codex session commit trailers in the README
- add a helper script that prints the current Codex session/thread trailers
- fetch candidate listings across paginated pages with a safety cap and duplicate filtering

Codex-Session: 019d9985-031e-71e1-a607-beef867403db
Codex-Thread: Locate codex folder
```

## Why This Is Useful
- Preserves the real rationale without stuffing long transcripts into git
- Gives reviewers and future maintainers a path back to the full discussion
- Makes AI-assisted work more auditable and easier to hand off
- Keeps the repository clean while still preserving decision context

## Why Session IDs Work Well
- A session id is stable and compact
- It avoids machine-specific absolute paths
- It still works if session files move from live to archived storage
- It can be resolved later through a local index or tooling

## Minimal Workflow
1. Work with your coding assistant as usual.
2. When committing, write a normal subject line.
3. Add brief `Why` and `What` sections to the commit body.
4. Add trailers such as:
   - `Codex-Session: <session-id>`
   - `Codex-Thread: <thread-name>`
5. Later, resolve the session id to the stored transcript when you need deeper context.

## Lookup Flow
1. Read `Codex-Session` from the commit body.
2. Search a local session index for that id.
3. Open the matching session transcript.
4. Use the commit body for the short rationale.
5. Use the transcript for the full discussion and dead ends.

## Design Principle
Do not put the whole chat in git.

Git should store the compact engineering record.
The session transcript should store the exploratory reasoning and collaboration trail.
The session trailer is the bridge between them.

## Operational Guidance
- Keep chats roughly commit-scoped when possible
- Start a new chat after a meaningful commit
- Use this pattern when rationale matters, not necessarily on every tiny change

## What This Could Become
This can stay a small local convention, or grow into a tool that:
- reads a commit
- resolves `Codex-Session`
- finds the matching transcript
- renders a human-readable conversation view

That starts to look like a practical workflow for teams that use AI coding tools every day.
