<div align="center">

# KiraAI Plugin Template

快速开始 KiraAI 插件开发的最小骨架

[English](README.md) | 简体中文

[文档](https://docs.kira-ai.top/zh/development/plugins/dev-guide.html)

</div>

本模板提供插件入口和清单。当前插件仅记录初始化与终止日志，供你按需添加插件能力。

## 快速开始

1. 在 GitHub 点击 **Use this template** 创建插件仓库。如果你要发布模板本身，先在仓库设置中启用 **Template repository**。
2. 修改 `manifest.json`：设置唯一的 `plugin_id`（推荐使用 `kira-ai-plugin-` 前缀）、作者、版本和仓库 URL。英文显示名称和描述填写在外层的 `display_name` 和 `description` 中，中文翻译填写在 `locales.zh` 中。
3. 检查 `core_version`。当前值为 `>=3.0.0`，请将下限设为你实际验证过的、能够运行自己实现的最早 KiraAI 版本。
4. 重命名 `TemplatePlugin`，更新日志，并在 `main.py` 中实现功能。将 README 替换为自己的插件内容。
5. 将插件仓库克隆到 KiraAI 的 `data/plugins/<plugin_id>/`，启动或重启 KiraAI。在 WebUI 确认插件已加载并启用，检查对应日志。

模板要求 Python 3.10+，运行于 KiraAI 内部。`core.*` 由宿主提供，直接执行插件的 `main.py` 不会启动插件。当前无需额外运行时依赖；新增第三方依赖时，在插件根目录的 `requirements.txt` 中声明。

## 文件说明

| 路径 | 用途 |
| --- | --- |
| `main.py` | 继承 `BasePlugin`，实现 `initialize()` 和 `terminate()` 生命周期方法 |
| `manifest.json` | 插件标识、核心版本要求、仓库 URL 和本地化元信息 |
| `.gitignore` | 排除本地环境、缓存和日志 |
| `README.zh.md` | 中文文档 |

## 参考文档

- [开发指南](https://docs.kira-ai.top/zh/development/plugins/dev-guide.html)
- [清单文件规范](https://docs.kira-ai.top/zh/development/plugins/manifest.html)
- [配置系统](https://docs.kira-ai.top/zh/development/plugins/config-system.html)
- [插件生命周期](https://docs.kira-ai.top/zh/development/plugins/main-class.html)
