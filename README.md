# Watchman

## Purpose
Monitor antique watch listings and surface only meaningful opportunities (e.g., ≤£100 items) with minimal noise and minimal system load.

## Philosophy
- Automate detection, not decision
- Keep things simple and low-friction
- Prefer clarity over cleverness
- This is a tool, not a product

## Constraints
- Poll infrequently (e.g., 2x per day)
- Avoid aggressive scraping or behavior that could trigger blocking
- Use lightweight parsing (BeautifulSoup, no heavy frameworks)
- No unnecessary dependencies

## Design Principles
- Single-file script preferred
- Procedural over object-oriented unless clearly justified
- Local state (simple JSON) instead of databases
- Human-in-the-loop: output should be easy to scan quickly

## Output Behavior
- Only surface new items meeting criteria
- Keep output concise and readable
- Avoid duplicates

## Anti-Goals
- No GUI
- No database
- No over-engineering
- No automatic purchasing or actions beyond notification

## Future Extensions (Optional)
- macOS notifications
- Multiple sites
- Keyword tiers (e.g., "high interest", "low interest")

## Documentation TODOs
- Add minimal setup/run notes for local use (`venv`, dependencies, interpreter selection)
- Document where seen-state is stored (`~/.antique_watchstore_seen.json`)

## Codex Session Traceability
For Codex-assisted commits, prefer a short `What`/`Why` summary in the commit body plus a link back to the chat session for the fuller rationale. Avoid separate note files unless there is a clear need.

Preferred pattern:
- Keep the commit subject normal and concise
- Add a short `Why` section in the commit body
- Add a short `What` section in the commit body
- Add Codex trailers that point back to the chat session

Recommended commit trailers:
- `Codex-Session: <session-id>`
- `Codex-Thread: <thread-name>`

Example:

```text
Add README and improve watchman logging

Why:
- make Codex-assisted commits traceable back to their chat rationale

What:
- document the workflow in the README
- add a helper to print Codex commit trailers

Codex-Session: 019d9985-031e-71e1-a607-beef867403db
Codex-Thread: Locate codex folder
```

Lookup flow:
- Read `Codex-Session` from the commit body
- Search `~/.codex/session_index.jsonl` for that session id
- Open the matching transcript from `~/.codex/sessions/...` or `~/.codex/archived_sessions/...`
- Use the commit body for the compact rationale
- Use the chat transcript for the fuller discussion, assumptions, and dead ends

Helper:
- Run `python3 codex_session_trailers.py` to print trailers for the latest session
- Run `python3 codex_session_trailers.py --include-rollout` to include the matching transcript filename when available
- Run `python3 codex_session_trailers.py --id <session-id>` to target a specific session

## Notes for Codex
When modifying this repo:
- Do not introduce unnecessary complexity
- Do not refactor into classes/modules unless clearly beneficial
- Preserve simplicity and readability
- Prefer small, incremental changes over large rewrites
