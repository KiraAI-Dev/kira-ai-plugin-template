<div align="center">

# KiraAI Plugin Template

A minimal starting point for KiraAI plugin development

English | [简体中文](README.zh.md)

[Documentation](https://docs.kira-ai.top/development/plugins/dev-guide.html)

</div>

This template provides a plugin entry point and metadata. The plugin currently logs initialization and termination; add the capabilities your plugin needs.

## Quick Start

1. Create your plugin repository with **Use this template** on GitHub. If you are publishing the template itself, enable **Template repository** in its repository settings first.
2. Update `manifest.json`: set your unique `plugin_id` (the recommended prefix is `kira-ai-plugin-`), author, version, and repository URL. Write the English display name and description in the top-level `display_name` and `description` fields, and their Chinese translations under `locales.zh`.
3. Review `core_version`. The current value is `>=3.0.0`; set the lower bound to the earliest KiraAI version you have actually tested with your implementation.
4. Rename `TemplatePlugin`, update its log messages, and implement your functionality in `main.py`. Replace this README with content for your plugin.
5. Clone your plugin repository into KiraAI's `data/plugins/<plugin_id>/` directory, then start or restart KiraAI. Confirm that the plugin is loaded and enabled in the WebUI and check its logs.

The template requires Python 3.10+ and runs inside KiraAI. Imports from `core.*` are supplied by the host; running the plugin's `main.py` directly does not start it. No additional runtime dependencies are currently required. If you add third-party dependencies, declare them in a `requirements.txt` file at the plugin root.

## Files

| Path | Purpose |
| --- | --- |
| `main.py` | `BasePlugin` subclass with `initialize()` and `terminate()` lifecycle methods |
| `manifest.json` | Plugin identity, core version requirement, repository URL and localized metadata |
| `.gitignore` | Excludes local environments, caches, and logs |
| `README.zh.md` | Chinese documentation |

## References

- [Development guide](https://docs.kira-ai.top/zh/development/plugins/dev-guide.html)
- [Manifest specification](https://docs.kira-ai.top/zh/development/plugins/manifest.html)
- [Configuration system](https://docs.kira-ai.top/zh/development/plugins/config-system.html)
- [Plugin lifecycle](https://docs.kira-ai.top/zh/development/plugins/main-class.html)
