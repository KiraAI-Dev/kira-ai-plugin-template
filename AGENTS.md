# AGENTS.md

This repository is a plugin for **KiraAI** (always use the full project name `KiraAI`, not shortened).

## Authoritative Sources

- **KiraAI Core Repository**: https://github.com/KiraAI-Dev/KiraAI
- **Plugin Store**: https://plugins.kira-ai.top/
- **Plugin Development Guide**: https://docs.kira-ai.top/development/plugins/dev-guide.html
- **Chinese Documentation**:
  - Development guide: https://docs.kira-ai.top/zh/development/plugins/dev-guide.html

## Local Context

- **Read `manifest.json` first** before inspecting or editing code to confirm the plugin's `plugin_id`and metadata
- Plugins run inside the KiraAI host (Python 3.10+); `core.*` modules are supplied by the host at runtime.
