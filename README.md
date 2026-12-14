# Universal Context

**User-controlled memory for AI agents, connected through open interfaces.**

Universal Context explores how a personal knowledge store can remain under the user's control while being useful across different AI clients. The project currently connects Codex and Hermes to a shared memory service through the Model Context Protocol (MCP).

> **Status:** Working proof of concept. Bidirectional save-and-retrieve flows have been verified with synthetic test notes. The project is evolving; it does not claim conformance to an interoperability standard.

## Why

AI context is often tied to one product or conversation. This project tests a more portable approach: keep memory in infrastructure the user controls, make access explicit, and let compatible clients exchange useful context through a documented interface.

## Current prototype

- **Memory backend:** [mcp-memory-service](https://github.com/doobidoo/mcp-memory-service)
- **Storage:** SQLite and SQLite-vec
- **Client interface:** MCP over authenticated HTTPS
- **Verified clients:** Codex and Hermes
- **Test data:** Synthetic markers only

The repository contains project documentation and deployment configuration. It does **not** contain personal memory, credentials, or client configuration.

## Roadmap

1. **Shared-memory proof of concept** — complete: verify save, search, and delete from both clients.
2. **Local-first client** — develop local SQLite storage with controlled synchronization.
3. **Additional connectors** — add clients and sources with explicit capture and per-source permissions.
4. **Portability controls** — document export, restore, migration, and verifiable deletion.

## Design principles

- The user controls where memory is stored.
- Sharing and capture should be explicit.
- Personal, work, and other contexts should remain separated unless access boundaries are deliberately defined.
- Export, migration, and deletion are core capabilities.
- Prefer existing protocols and tools over rebuilding infrastructure without a clear need.

## Scope

This is an independent prototype exploring cross-agent context sharing. It is not affiliated with, endorsed by, or a member of any standards group or industry working group. The implementation may inform future interoperability work, but no standards compliance is claimed.

## Language

Este proyecto explora una memoria personal bajo control del usuario, accesible desde distintos agentes mediante MCP. El prototipo ha verificado flujos bidireccionales con datos sintéticos; todavía está en desarrollo.

## Contributing

The project is currently a personal research prototype. Issues and thoughtful feedback about portability, privacy boundaries, and interoperability are welcome.

---

**Topics:** AI agents · context portability · MCP · personal knowledge management · local-first · SQLite
