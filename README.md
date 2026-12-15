# Universal Context

**An experimental, user-controlled context hub for interoperable memory across AI agents.**

Universal Context explores how AI assistants can share useful memory while the user controls where it lives and which clients can access it. This proof of concept connects **OpenAI Codex** and **Hermes Agent** to one shared memory service through the **Model Context Protocol (MCP)**.

> **Status:** Working proof of concept. Bidirectional save, search, and delete flows have been verified with synthetic test notes. This is an independent experiment; it does not claim conformance to an interoperability standard.

## Why this project

AI context is often tied to a single product, model, or conversation. This project tests a portable approach: keep memory in user-controlled infrastructure, expose it through a documented protocol, and make access boundaries explicit.

## What works today

- Save and retrieve context from Codex and Hermes through MCP.
- Search and delete synthetic test notes from both clients.
- Connect to the existing [mcp-memory-service](https://github.com/doobidoo/mcp-memory-service) rather than building a second memory engine.
- Run the service over authenticated HTTPS.

## Prototype architecture

- **Clients:** OpenAI Codex and Hermes Agent
- **Agent interface:** Model Context Protocol (MCP)
- **Memory service:** mcp-memory-service
- **Storage:** SQLite and SQLite-vec
- **Test data:** Synthetic markers only

The repository contains documentation and deployment configuration. It does not contain personal memory, credentials, or client configuration.

## Roadmap

1. **Shared-memory proof of concept** — complete: verify save, search, and delete from both clients.
2. **Local-first client** — develop local SQLite storage with controlled synchronization.
3. **Additional connectors** — add clients and sources with explicit capture and per-source permissions.
4. **Portability controls** — document export, restore, migration, and verifiable deletion.

## Design principles

- The user controls where memory is stored.
- Capture and sharing should be explicit.
- Personal, work, and other contexts remain separated unless access boundaries are deliberately defined.
- Export, migration, and deletion are core capabilities.
- Prefer existing protocols and tools over rebuilding infrastructure without a clear need.

## Scope

This is an independent research prototype exploring cross-agent context sharing, agent memory, and MCP-based interoperability. It is not affiliated with or endorsed by any standards body or industry working group. No standards compliance is claimed.

## Resumen en español

Universal Context explora una memoria bajo control del usuario, compartida entre agentes de IA mediante MCP. El prototipo conecta Codex y Hermes con un servicio común y verifica flujos de guardado, búsqueda y eliminación usando datos sintéticos.

## Contributing

This is currently a personal research prototype. Issues and thoughtful feedback about context portability, privacy boundaries, and interoperability are welcome.
