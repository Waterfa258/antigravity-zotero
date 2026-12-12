# Changelog

All notable changes to **Zotero for Antigravity** will be documented in this file.

## [1.0.0] - 2026-12-12

### Added
- **Local Zotero 7 / 10+ MCP Integration**: Bundled [`zotero-mcp-server[pdf]`](https://pypi.org/project/zotero-mcp-server/) over stdio with `ZOTERO_LOCAL=true` and `libraries,pdf-geometry` toolsets (35 tools covering search, collections, tags, BibTeX/CSL export, PDF outlines, page-range reading, page layout detection, annotations/notes synthesis, and library management).
- **Zero-Config Portable `uv` Runtime**: Added `pyproject.toml`, `uv.lock`, and `${PLUGIN_ROOT}`-scoped `mcp_config.json` with Python `>=3.10,<3.14` pinning so users can install and run without hardcoding local binary paths.
- **Optional Local Writes for Zotero 10+**: Supports interactive local write authorization via `zotero_authorize_local_writes` or `uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp authorize-local`.
- **Proxy-Safe Local Loopback**: Configured `NO_PROXY` and `no_proxy` for `localhost,127.0.0.1,::1` to prevent local HTTP proxies from intercepting Zotero Local API (`http://localhost:23119`) traffic.
- **Antigravity Skill & Open-Source Release**: Added `skills/zotero/SKILL.md` workflow guide, `assets/logo.svg`, MIT `LICENSE`, and bilingual `README.md`.
