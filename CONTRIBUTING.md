# Contributing

Thanks for your interest in Universal Context. This is an independent research prototype for user-controlled context shared across AI agents. Agents connect through MCP; the [README](README.md#which-agents-work) lists what has been tested with each one; the portable-file direction is still exploratory.

## Useful contributions

- Review the [vision and roadmap](docs/vision-and-roadmap.md), especially the proposed Markdown record format.
- Try editing the same test note in Obsidian and an AI client; report what preserves or loses fidelity.
- Propose a small, documented schema with realistic examples.
- Explore local storage, synchronization, and conflict handling using synthetic data.
- Improve client setup, architecture documentation, or reproducible verification steps.

## Before opening a pull request

1. For a substantial change, open an issue first to discuss the problem and approach.
2. Keep changes focused and explain how they affect portability, user control, and access boundaries.
3. Use synthetic examples only. Never commit personal memories, work conversations, API keys, tokens, databases, or private client configuration.
4. Describe what you verified and which clients or versions you used. Do not claim compatibility or standards conformance without evidence.
5. Keep deployment changes isolated and do not expose an MCP endpoint without HTTPS and authentication.

Issues and thoughtful design feedback are welcome even when you are not proposing code.
