# Universal Context

**An experimental, user-controlled context hub for interoperable memory across AI agents.**

Universal Context explores how AI assistants can share useful memory while the user controls where it lives and which clients can access it. This proof of concept connects **OpenAI Codex** and **Hermes Agent** to one shared memory service through the **Model Context Protocol (MCP)**.

> **Status:** Working proof of concept. Bidirectional save, search, and delete flows have been verified with synthetic test notes. This is an independent experiment; it does not claim conformance to an interoperability standard.

If this experiment is useful to you, please [⭐ star the repository](https://github.com/David-Matos-Salvador/universal-context) to help others discover it. Want to adapt or extend the prototype? [🍴 Fork it](https://github.com/David-Matos-Salvador/universal-context/fork). Ideas and constructive feedback are welcome through [GitHub Issues](https://github.com/David-Matos-Salvador/universal-context/issues).

## Why this project

AI context is often tied to a single product, model, or conversation. This project tests a portable approach: keep memory in user-controlled infrastructure, expose it through a documented protocol, and make access boundaries explicit.

The next design question is whether context can remain directly readable and editable when the hub or agent changes. The [vision and roadmap](docs/vision-and-roadmap.md) explores a user-controlled Markdown storage mode alongside the current MCP prototype. It is a proposal; the current service still stores context through its memory backend.

## What works today

- Save and retrieve context from Codex and Hermes through MCP.
- Search and delete synthetic test notes from both clients.
- Run Codex against a local SQLite-vec MCP client that syncs with the VPS hub.
- Verify manual synchronization in both directions between the Mac and the hub.
- Connect to the existing [mcp-memory-service](https://github.com/doobidoo/mcp-memory-service) rather than building a second memory engine.
- Run the service over authenticated HTTPS.

## Try it with your own server

Each person runs their own server and keeps their own notes; nobody hosts them for you.

1. [Run your own server](docs/self-host.md) with Docker.
2. [Install the Claude Code plugin](plugins/universal-context/README.md), or [connect another MCP client](docs/connecting-clients.md).

The plugin is an early version, tested on one Mac with synthetic notes.

## Prototype architecture

- **Clients:** OpenAI Codex and Hermes Agent
- **Agent interface:** Model Context Protocol (MCP)
- **Memory service:** mcp-memory-service
- **Storage:** Local SQLite-vec on the Mac, synced to SQLite-vec on the VPS
- **Hermes:** `life` connects directly to the VPS hub over HTTPS
- **Test data:** Synthetic markers only

The repository contains documentation and deployment configuration. It does not contain personal memory, credentials, or client configuration.

## Roadmap

1. **Shared-memory proof of concept** — complete: verify save, search, and delete from both clients.
2. **Local-first client** — complete: Codex uses local SQLite-vec; local↔hub sync passed in both directions, and a scheduled local→hub sync was observed without forcing it.
3. **Portable local storage** — proposed: test user-controlled Markdown records that a text editor, Obsidian, and an agent can read and edit directly.
4. **More clients and access controls** — connect additional personal AI clients, then define server-enforced scopes before any work profile uses the hub.
5. **Shared artifacts** — idea: publish pages and small apps to user-controlled infrastructure and open or edit them from different AI clients. Existing tools will be evaluated first.

See the [full vision and roadmap](docs/vision-and-roadmap.md) for goals, proof criteria, limitations, and contribution ideas. Follow the [client connection guide](docs/connecting-clients.md) to connect an existing deployment.

## Deployment status (2026-12-14)

Release `v0.1.0` runs the official mcp-memory-service v13.3.0 image on the VPS. Codex's MCP entry points to the local client at `127.0.0.1:18766`; Hermes `life` stays connected to the HTTPS hub. Both synchronization directions were tested manually and all synthetic test notes were deleted. The existing SQLite database was preserved and its pre-deployment backup passed `PRAGMA integrity_check`.

The hub currently uses one API key with full read/write/admin access. Work memory is not connected until server-side access boundaries or separate vaults are designed and verified.

## Design principles

- The user controls where memory is stored.
- Capture and sharing should be explicit.
- Personal, work, and other contexts remain separated unless access boundaries are deliberately defined.
- Export, migration, and deletion are core capabilities.
- Prefer existing protocols and tools over rebuilding infrastructure without a clear need.

## Scope

This is an independent research prototype exploring cross-agent context sharing, agent memory, and MCP-based interoperability. It is not affiliated with or endorsed by Obsidian, any standards body, or any industry working group. No standards compliance is claimed.

## Resumen en español

Universal Context explora una memoria bajo control del usuario, compartida entre agentes de IA mediante MCP. El prototipo conecta Codex y Hermes con un servicio común y verifica flujos de guardado, búsqueda y eliminación usando datos sintéticos. La siguiente línea de investigación es almacenar el contexto en archivos legibles que puedan usar agentes y editores como Obsidian sin depender exclusivamente del hub.

## Contributing

Feedback, issues, and pull requests are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md), especially for ideas about the portable format, Obsidian compatibility, synchronization, and access boundaries.
