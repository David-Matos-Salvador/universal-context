# Vision and roadmap: context the user can carry

**Status:** Exploration proposal, not an implementation plan or interoperability standard.  
**Last updated:** 2026-12-15

## Why this project exists

Universal Context began as a practical experiment: let Codex and Hermes save and retrieve context through one MCP-connected memory service. That working prototype showed that agents from different environments can use the same context.

The next question is about ownership: can the useful context remain understandable and editable if the hub, agent, or provider changes?

A helpful test comes from the [Interoperable Context project](https://github.com/kepano/interoperable), started by Steph Ango of Obsidian: independent tools should be able to read and write the same user-controlled working data in open formats. Universal Context can explore that test while keeping its existing MCP prototype useful. This reference is inspiration for a design criterion; it does not imply affiliation, endorsement, or standards compliance.

## Direction

Treat **portable files as a possible source of truth** and MCP as one way for agents to access them.

- Let the user choose where their context lives.
- Use documented, open files that people can inspect and edit without Universal Context.
- Preserve the current MCP-connected service as a useful bridge while testing a portable storage mode.
- Keep indexes and embeddings rebuildable from the user-owned data.
- Require explicit capture, visible provenance, and clear boundaries between personal, work, and project context.
- Make export, migration, and deletion demonstrable rather than promises.

This direction is a proposal. The storage format, synchronization method, and conflict behavior still need design and implementation work.

## A staged path

### 1. Publish a small portable context format

Prototype human-readable Markdown files with documented YAML metadata. A record should have a stable identifier, schema version, creation/update timestamps, source, user-selected scope, and content. Keep the first format small; do not add an ontology or a new protocol without a demonstrated need.

**Proof:** a person can open and edit a record in a text editor or Obsidian without a plugin, account, API key, or proprietary database.

### 2. Add a local storage adapter

Let a user point a local MCP adapter at a folder they control. It should read and write those same files directly. A SQLite or vector index may speed up search, but it should be rebuildable and should not become the only copy.

**Proof:** create a note in Obsidian and retrieve it with an agent; create one with an agent and edit it in Obsidian; verify updates and deletion in both directions.

### 3. Preserve the shared-agent workflow

Connect the existing Codex and Hermes experiment to the portable records. Decide how remote clients reach user-controlled files and how edits synchronize before claiming multi-device support. Detect conflicts and avoid silent data loss.

**Proof:** repeat the existing cross-client save/search/delete scenarios with portable records and synthetic test data.

### 4. Make boundaries and portability inspectable

Document scopes, source attribution, permissions, backup, restore, migration, and deletion. Personal, work, and project contexts must not be mixed by default. Server-side authorization must enforce access; labels supplied by a client are not authorization.

**Proof:** show which client can access each scope, export without data loss, restore it, and verify deletion.

### 5. Invite independent implementations

Publish the format and example fixtures so another tool can implement a reader or writer without using this project. Add an interoperability matrix for tested clients and versions. Invite maintainers to challenge the design before describing it as a stable format.

**Proof:** at least one independent reader and writer can exchange the same records with fidelity.

## What this project is not claiming

- It is not a new protocol or an approved standard.
- It is not an Obsidian feature, plugin, or affiliated project.
- It does not make provider-owned conversation history or hidden model state portable.
- The current authenticated MCP service is not yet proof that context can be read and edited independently of that service.
- A Markdown export alone is not enough; the portable files must be usable as working data.

## Ways to help

Feedback is especially useful on the record format, Obsidian compatibility, synchronization and conflict handling, access boundaries, and reproducible cross-agent tests. See [CONTRIBUTING.md](../CONTRIBUTING.md) for how to take part.
