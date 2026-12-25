# Universal Context: shared memory for AI agents

**One long-term memory for Claude Code, Codex, Antigravity, Gemini CLI, Hermes, and other AI agents. Self-hosted, and connected over MCP.**

Tell one agent to remember something, and another agent can find it. Your notes live on a server you run, not inside one company's product.

> **Status:** working proof of concept, tested with synthetic notes. It is an independent experiment and does not claim conformance to an interoperability standard.

## Quick start

1. **[Run your own server](docs/self-host.md)** with Docker. Nobody hosts your notes for you.
2. **[Connect your agent](docs/connecting-clients.md)** with your server's address and key.
3. **Add the skill**, so your agent knows when to search, save, and delete:

   ```sh
   npx skills add David-Matos-Salvador/universal-context
   ```

With Claude Code, the [plugin](plugins/universal-context/README.md) does steps 2 and 3:

```sh
claude plugin marketplace add David-Matos-Salvador/universal-context
claude plugin install universal-context@universal-context
```

Then ask in your own words: "remember that I prefer window seats", "what did we decide about the trip?", "forget that note".

## Which agents work?

| Agent | How to connect | What was tested |
|---|---|---|
| Claude Code | [Plugin](plugins/universal-context/README.md) | Save and search |
| OpenAI Codex | [MCP](docs/connecting-clients.md#codex-cli-and-ide) | Save, search, and delete |
| Hermes Agent | [MCP](docs/connecting-clients.md#hermes-agent) | Save, search, and delete |
| Google Antigravity | [MCP](docs/connecting-clients.md#google-antigravity) | Connection only |
| Gemini CLI | [MCP](docs/connecting-clients.md#gemini-cli) | Connection only |
| Claude web, desktop, and mobile | [Connector](docs/connecting-clients.md#claude-on-the-web-desktop-or-mobile) | Not tested |
| ChatGPT | [Custom MCP server](docs/connecting-clients.md#chatgpt), on some plans | Not tested |
| Other agents | [Remote MCP over HTTP](docs/connecting-clients.md#other-mcp-clients) | Not tested |

All tests used synthetic notes.

## What to know first

- **One key opens everything.** Anyone with it can read, change, and delete all your notes. Do not share a server between people, or mix personal and work notes in it.
- **Agents save only what you ask for or approve.** This is an instruction in the skill, not a limit enforced by the server.
- **Do not store passwords or keys.** The skill tells agents to refuse them.

If this is useful to you, [star the repository](https://github.com/David-Matos-Salvador/universal-context) to help others find it. Ideas and problems are welcome in [GitHub Issues](https://github.com/David-Matos-Salvador/universal-context/issues).

## Why this project

AI context is often tied to a single product, model, or conversation. This project tests a portable approach: keep memory in user-controlled infrastructure, expose it through a documented protocol, and make access boundaries explicit.

The next design question is whether context can remain directly readable and editable when the hub or agent changes. The [vision and roadmap](docs/vision-and-roadmap.md) explores a user-controlled Markdown storage mode alongside the current MCP prototype. It is a proposal; the current service still stores context through its memory backend.

## What the prototype has shown

- Save and retrieve context from Codex and Hermes through MCP.
- Search and delete synthetic test notes from both clients.
- Run Codex against a local SQLite-vec MCP client that syncs with the VPS hub.
- Verify manual synchronization in both directions between the Mac and the hub.
- Connect to the existing [mcp-memory-service](https://github.com/doobidoo/mcp-memory-service) rather than building a second memory engine.
- Run the service over authenticated HTTPS.

## Prototype architecture

- **Clients:** any agent that supports remote MCP over HTTP; see the table above
- **Agent interface:** Model Context Protocol (MCP)
- **Memory service:** mcp-memory-service
- **Storage:** SQLite-vec on the server you run
- **Author's setup:** a hub on a VPS over HTTPS, plus a tested option that syncs a local copy on a Mac
- **Test data:** Synthetic markers only

The repository contains documentation and deployment configuration. It does not contain personal memory, credentials, or client configuration.

## Roadmap

1. **Shared-memory proof of concept** — complete: verify save, search, and delete from both clients.
2. **Local-first client** — complete: tested with Codex on local SQLite-vec; local↔hub sync passed in both directions, and a scheduled local→hub sync was observed without forcing it.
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

Universal Context explora una memoria bajo control del usuario, compartida entre agentes de IA mediante MCP. Sirve para Claude Code, Codex, Antigravity, Gemini CLI, Hermes y otros agentes compatibles: lo que guardas con uno, lo encuentra otro. Cada persona usa [su propio servidor](docs/self-host.md). Es un prototipo probado con datos sintéticos. La siguiente línea de investigación es almacenar el contexto en archivos legibles que puedan usar agentes y editores como Obsidian sin depender exclusivamente del hub.

## Contributing

Feedback, issues, and pull requests are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md), especially for ideas about the portable format, Obsidian compatibility, synchronization, and access boundaries.

## License

[MIT](LICENSE). The memory server, [mcp-memory-service](https://github.com/doobidoo/mcp-memory-service), is a separate project with its own Apache-2.0 license.
