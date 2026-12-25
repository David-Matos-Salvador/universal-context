# Universal Context plugin for Claude Code

Connects Claude Code to **your own** memory server, so what you save here is available to your other AI agents too.

This plugin does not include a server, and nobody hosts one for you. Your notes stay on the server you choose.

## Install

1. Run your server: see [Run your own server](https://github.com/David-Matos-Salvador/universal-context/blob/main/docs/self-host.md).
2. In a terminal, add this repository and install the plugin:

   ```sh
   claude plugin marketplace add David-Matos-Salvador/universal-context
   claude plugin install universal-context@universal-context
   ```

3. Start `claude` and run `/plugin configure universal-context@universal-context`. Enter your server's address (it ends in `/mcp`) and its API key.
4. Start a new session. `claude mcp list` should show `plugin:universal-context:memory` as connected.

## Use

Ask in your own words: "remember that I prefer window seats", "what did we decide about the trip?", "forget that note".

The included skill tells Claude to save only what you ask for or approve, to skip secrets and work information, and to show you a note before deleting it. A short message at the start of each session tells Claude to use this server instead of its built-in memory, which your other agents cannot read. These are instructions for the model, not limits enforced by the server.

## Privacy

The plugin sends your searches and saved notes only to the server address you enter. Its author receives nothing. Claude Code processes your conversations under its own terms.

## Before you connect it

- **The API key gives full access** to read, change, and delete everything on that server. Do not share it, and do not use one server for several people.
- Claude Code keeps the key in the macOS Keychain. On systems without a supported keychain, it goes in `~/.claude/.credentials.json`.
- Use `https://` for any server that is not on your own computer. The plugin does not check this for you.
- Notes that Claude reads become part of your conversation with Claude.

This plugin is for Claude Code. The same server also works with Antigravity, Gemini CLI, Codex, Hermes, and other MCP clients: see [Connect an MCP client](https://github.com/David-Matos-Salvador/universal-context/blob/main/docs/connecting-clients.md).
