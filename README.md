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

## Notes for Codex
When modifying this repo:
- Do not introduce unnecessary complexity
- Do not refactor into classes/modules unless clearly beneficial
- Preserve simplicity and readability
- Prefer small, incremental changes over large rewrites
