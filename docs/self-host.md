# Run your own server

Each person runs their own server and keeps their own notes. This guide starts one on your computer with Docker. It uses the existing [mcp-memory-service](https://github.com/doobidoo/mcp-memory-service), pinned to a reviewed version.

You need Docker with Compose and about 1 GB of free disk space. The image is built for Intel/AMD; on Apple Silicon, Docker Desktop emulates it.

## Start

```sh
git clone https://github.com/David-Matos-Salvador/universal-context.git
cd universal-context
(umask 077 && echo "MCP_API_KEY=$(openssl rand -hex 32)" > deploy/.env.selfhost)
docker compose --env-file deploy/.env.selfhost -f deploy/compose.selfhost.yaml up -d
```

Run the third line only once: it creates your key, and running it again replaces it. Git ignores that file. Do not commit or share it.

The first start downloads a language model, so it can take a few minutes. The server is ready when this prints `200`:

```sh
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:18780/api/health
```

## Connect your agent

For Claude Code, install and configure the [plugin](../plugins/universal-context/README.md) with:

- **Server URL:** `http://127.0.0.1:18780/mcp`
- **API key:** the value after `MCP_API_KEY=` in `deploy/.env.selfhost`

For Antigravity, Gemini CLI, Codex, Hermes, and other clients, see [Connect an MCP client](connecting-clients.md).

## Use it from other devices

This setup only accepts connections from the same computer. To reach it from a phone, another computer, or a cloud service, run it on a machine that is always on, behind HTTPS. Never publish the port directly. [`deploy/compose.yaml`](../deploy/compose.yaml) shows the author's setup with Traefik.

## Stop, back up, and delete

Stop the server and keep your notes:

```sh
docker compose --env-file deploy/.env.selfhost -f deploy/compose.selfhost.yaml down
```

Your notes live in the Docker volume `universal-context-selfhost_memory-data`. With the server stopped, copy it to a file:

```sh
docker run --rm -v universal-context-selfhost_memory-data:/data:ro -v "$PWD":/backup alpine \
  tar czf /backup/universal-context-backup.tgz -C /data .
```

The backup contains your notes without encryption, so keep it out of Git and shared folders.

Adding `--volumes` to the `down` command deletes all your notes permanently.

## Limits

- One server has one key, and that key can read, change, and delete everything. Do not share a server between people, or mix personal and work notes in it.
- There are no automatic backups.
