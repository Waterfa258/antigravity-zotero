# Changelog

All notable changes to **Zotero for Antigravity** will be documented in this file.

## [1.1.0] - 2026-12-12

### Added
- **45 Research MCP Tools Enabled by Default**: Enabled `scite` (retraction alerts and supporting/contrasting/mentioning citation tallies), `discovery` (OpenAlex related papers and library coverage gaps), `duplicates` (preview-first duplicate detection and merge), and `relations` alongside `libraries` and `pdf-geometry` in `mcp_config.json`.
- **4-Skill Research Workflow Suite**:
  - `zotero` (updated router & general library workflow)
  - `zotero-literature-review` (collection scoping, Scite vetting, annotation synthesis, OpenAlex gap discovery, comparison tables & CSL/BibTeX export)
  - `zotero-pdf-deep-read` (multimodal figure/table/equation inspection via `zotero_get_page_layout` + `zotero_read_pdf_pages(..., format='image', rect=...)` plus reusable `scripts/export_pdf_crop.py` high-DPI PNG exporter)
  - `zotero-library-curation` (smart ingestion, standalone/Chinese PDF parent metadata recovery via `zotero_set_item_parent`, safe duplicate merging, and item relations)
- **Optional `[semantic]` Extra & Multi-Mode Configuration Guide**: Added `[project.optional-dependencies].semantic` and `dev` in `pyproject.toml`, plus `docs/configuration.md` covering Hybrid mode, Cloud Web API, WebDAV, semantic search setup, and troubleshooting.
- **Automated Tests & GitHub Actions CI**: Added `tests/test_plugin_integrity.py` (manifest consistency, toolset resolution, 45-tool registration, skill tool-name verification, and privacy checks), `tests/test_export_pdf_crop.py`, and `.github/workflows/ci.yml`.

## [1.0.0] - 2026-12-12

### Added
- **Local Zotero 7 / 10+ MCP Integration**: Bundled [`zotero-mcp-server[pdf]`](https://pypi.org/project/zotero-mcp-server/) over stdio with `ZOTERO_LOCAL=true` and `libraries,pdf-geometry` toolsets (35 tools covering search, collections, tags, BibTeX/CSL export, PDF outlines, page-range reading, page layout detection, annotations/notes synthesis, and library management).
- **Zero-Config Portable `uv` Runtime**: Added `pyproject.toml`, `uv.lock`, and `${PLUGIN_ROOT}`-scoped `mcp_config.json` with Python `>=3.10,<3.14` pinning so users can install and run without hardcoding local binary paths.
- **Optional Local Writes for Zotero 10+**: Supports interactive local write authorization via `zotero_authorize_local_writes` or `uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp authorize-local`.
- **Proxy-Safe Local Loopback**: Configured `NO_PROXY` and `no_proxy` for `localhost,127.0.0.1,::1` to prevent local HTTP proxies from intercepting Zotero Local API (`http://localhost:23119`) traffic.
- **Antigravity Skill & Open-Source Release**: Added `skills/zotero/SKILL.md` workflow guide, `assets/logo.svg`, MIT `LICENSE`, and bilingual `README.md`.
