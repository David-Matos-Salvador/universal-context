#!/usr/bin/env python3
"""Print Codex MCP auth headers from this checkout's private deploy/.env."""
from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    env_path = Path(__file__).with_name(".env")
    values: dict[str, str] = {}
    for line in env_path.read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.lstrip().startswith("#"):
            name, value = line.split("=", 1)
            values[name.strip()] = value.strip().strip('"').strip("'")
    token = values["MCP_API_KEY"]
    if not token:
        raise SystemExit("MCP_API_KEY is empty")
    print(json.dumps({"Authorization": f"Bearer {token}"}))


if __name__ == "__main__":
    main()
