# Universal Context

## Project rules

- Keep memory contents, SQLite databases, OAuth state, API keys, tokens, and personal exports out of Git.
- Never ingest work conversations or confidential company material automatically. Use explicit scopes and user approval.
- Do not expose an MCP endpoint without HTTPS and authentication.
- Prefer the existing mcp-memory-service backend; avoid building a second memory engine unless a verified gap requires it.
- Keep infrastructure changes isolated from existing Hermes profiles and other Coolify apps.
- Production changes must be requested for the specific change; use the Infra repo's infra-vps skill.
- Keep the deployment image pinned to a reviewed version.
- Tasks and ideas live in this repo's GitHub Issues. Read `README.md` and `docs/vision-and-roadmap.md` before starting work.
- The hub runs on the VPS at `memory.davidmatos.lat` with Docker Compose, outside Coolify. See `docs/deploy.md`.
