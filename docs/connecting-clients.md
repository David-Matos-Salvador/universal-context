# Connect an MCP client to Universal Context

This guide covers the current proof of concept. To start a server first, see [Run your own server](self-host.md).

## What is installed where?

The `universal-context` repository describes the project and its deployment. The current prototype uses the existing [mcp-memory-service](https://github.com/doobidoo/mcp-memory-service) as its MCP server and memory backend. The service is deployed separately; clients connect to its remote Streamable HTTP endpoint.

The endpoint URL and authentication token belong to the operator of an instance. They are not published in this repository. Do not guess an endpoint from the repo name, and do not commit or paste a real token into a repository, issue, screenshot, or prompt.

Claude Code, Codex, and Hermes have saved and found test notes through this server. Antigravity and Gemini CLI have been checked for connection only. Other clients can connect if they support remote MCP over Streamable HTTP and the authentication method that instance requires.

## Before connecting

You need all of the following from the instance operator:

- The complete HTTPS MCP URL, including its path (the current deployment pattern uses `/mcp`).
- A token or OAuth sign-in method for that instance.
- Permission to use the instance and its personal data.

Keep the token in your local credential store or the client’s secret manager. Never put it in a shared config file, public chat, or Git.

> **Current access boundary:** the prototype’s shared `MCP_API_KEY` grants broad read, write, and administrative access. It is intended for the owner’s personal profiles and synthetic test data, not for workplace profiles or sharing with other people. The project needs verified per-agent, per-scope authorization before recommending shared or work use. See [architecture and access limits](architecture.md#límites-de-acceso).

## Add the skill

The connection gives your agent the memory tools. The skill teaches it when to use them: search before guessing, save only what you approve, and never store secrets.

```sh
npx skills add David-Matos-Salvador/universal-context
```

The [skills installer](https://github.com/vercel-labs/skills) asks which agents to install it for, including Codex, Antigravity, Gemini CLI, Cursor, and Hermes. It sends anonymous usage data; set `DISABLE_TELEMETRY=1` to turn that off.

Claude Code users do not need this step: the plugin below already includes the skill.

## Claude Code

Install the [Universal Context plugin](../plugins/universal-context/README.md). It asks for your server's address and key, keeps the key in Claude Code's credential store, and adds a skill for searching and saving notes.

If you do not have a server yet, see [Run your own server](self-host.md).

## Google Antigravity

The Antigravity app, CLI, and IDE share one MCP configuration. With your key in the `UNIVERSAL_CONTEXT_TOKEN` environment variable, run:

```sh
agy mcp add --type http \
  -H "Authorization: Bearer $UNIVERSAL_CONTEXT_TOKEN" \
  universal-context https://YOUR_HOST/mcp
```

This writes the key as plain text in `~/.gemini/config/mcp_config.json`. Do not commit or share that file.

Official guide: [Antigravity MCP](https://antigravity.google/docs/mcp).

## Gemini CLI

```sh
gemini mcp add --scope user --transport http \
  --header "Authorization: Bearer $UNIVERSAL_CONTEXT_TOKEN" \
  universal-context https://YOUR_HOST/mcp
```

This writes the key as plain text in `~/.gemini/settings.json`. Do not commit or share that file. Check the connection with `gemini mcp list`.

Official guide: [Gemini CLI MCP servers](https://github.com/google-gemini/gemini-cli/blob/main/docs/tools/mcp-server.md).

## Codex CLI and IDE

Codex CLI and the IDE extension share MCP configuration. Put the token in the environment available to Codex, then register the remote server:

```sh
codex mcp add universal-context \
  --url https://YOUR_HOST/mcp \
  --bearer-token-env-var UNIVERSAL_CONTEXT_TOKEN
```

Set `UNIVERSAL_CONTEXT_TOKEN` using your operating system’s secret manager or a private shell configuration file. Do not replace the placeholder URL with a guessed address. Check the connection with:

```sh
codex mcp list
```

Official guide: [Codex MCP servers](https://learn.chatgpt.com/docs/extend/mcp).

## Hermes Agent

MCP support is included with Hermes. Add the server using the interactive command:

```sh
hermes mcp add universal-context --url https://YOUR_HOST/mcp
```

When Hermes asks whether the server needs authentication, choose the authenticated option and provide the token. The CLI stores it in Hermes’ private credential configuration and places only a variable reference in the server config. Review the tool list before enabling it; allow only the tools you need.

Check the connection with:

```sh
hermes mcp test universal-context
```

Start a new chat or run `/reload mcp` in an existing session after changing the configuration. The Hermes mobile app does not install this MCP server by itself: pair the phone with the Hermes gateway/profile where this server is already configured.

Official guide: [MCP in Hermes](https://hermesagent.com/docs/user-guide/features/mcp).

## Claude on the web, Desktop, or mobile

Claude’s remote custom connectors are account-level and work across Claude clients. For an individual Pro or Max account:

1. Open [Claude Connectors](https://claude.ai/settings/connectors).
2. Select **Add custom connector** and enter the HTTPS MCP URL supplied by the instance operator.
3. Choose the detected sign-in method. If the instance uses an API key, select that option and send it as **Authorization: Bearer**.
4. Add the connector, connect it, and enable it in the conversation.

For Team or Enterprise, an organization owner may need to add the connector before members can connect. Anthropic’s servers must be able to reach the endpoint over HTTPS on port 443. A local-only or VPN-only endpoint cannot serve Claude’s cloud connector.

Official guide: [Custom connectors with remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## ChatGPT

Custom MCP server connections are currently available on ChatGPT web for Business and Enterprise/Edu workspaces, subject to workspace permissions. A personal Free, Plus, or Pro account may not have this custom-server connection option.

1. Open **Plugins** in ChatGPT web and choose **Add custom MCP server**.
2. Enter the HTTPS MCP URL supplied by the operator.
3. Configure the authentication required by the instance. For a bearer API key, use the supported bearer authentication option.
4. Review the risk notice, create the plugin, inspect the discovered tools, then install and enable it in a new conversation.

Custom-server setup is web-only; it is not configured from the ChatGPT mobile app. Private servers may require OpenAI’s Secure MCP Tunnel instead of public exposure.

Official guide: [Connect custom MCP servers in ChatGPT](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt).

## Other MCP clients

Use the client’s **remote HTTP / Streamable HTTP MCP** option, provide the exact endpoint and configure the authentication specified by the instance operator. Client settings differ; there is no single “install everywhere” file. If a client only supports local `stdio` servers, it cannot connect directly to this remote endpoint without a compatible bridge.

## Verify access with synthetic data

Use a unique synthetic marker, not personal, health, financial, or workplace content:

1. Save a marker from one approved client.
2. Search for it from another client connected to the same instance.
3. Delete the marker and confirm it no longer appears.

This checks cross-client access; it does not prove fine-grained authorization. Current project status and limitations are in the [README](../README.md).
