---
name: zotero
description: >-
  Use this skill when the user wants to search, browse, read, or export items,
  collections, tags, notes, PDF text, or citations from their local Zotero
  library, or route specialized tasks to the Zotero literature review, PDF
  deep-read, or library curation skills.
---

# Zotero Library Skill

This plugin exposes the local Zotero MCP server (`zotero_mcp`, `ZOTERO_LOCAL=true`, with `libraries,pdf-geometry,scite,discovery,duplicates,relations` toolsets — **45** tools). Read operations query your local Zotero SQLite database and Local API (`http://localhost:23119`) without requiring any cloud API key.

## Choose the Right Workflow Skill

For specialized multi-step tasks, also read the matching skill in this plugin:
- **Literature synthesis, retraction vetting & gap discovery** → `zotero-literature-review`
- **Multimodal PDF figures, tables, equations & PNG cropping** → `zotero-pdf-deep-read`
- **Adding papers, fixing standalone PDFs, deduplication & tagging** → `zotero-library-curation`

## Core Read Workflow

### 1. Discover Items & Browse Structure
- **Recent additions**: `zotero_get_recent(limit=10, collection_key=...)`.
- **Collections (分类/文件夹)**: `zotero_get_collections` or `zotero_search_collections(query=...)`, then `zotero_get_collection_items(collection_key=..., detail='summary')`.
  - Standalone PDFs without parent metadata appear inside collections as `Type: attachment`; they can be read directly via `zotero_get_pdf_outline`, `zotero_read_pdf_pages`, or `zotero_get_item_fulltext`, or promoted to full items via `zotero-library-curation`.
- **Keyword & Structured Search**:
  - `zotero_search_items(query=..., qmode=..., item_type=..., tag=..., collection_key=...)` (`qmode='everything'` includes full text and notes).
  - `zotero_advanced_search` for date ranges, field filters, and library-wide conditions.
  - `zotero_search_by_citation_key` for exact BetterBibTeX citekey lookups.
  - `zotero_get_tags` to inspect all tags before filtering.
- **Personal & Group Libraries**: `zotero_list_libraries` and `zotero_switch_library`.

### 2. Inspect Metadata, Children & Export Citations
- `zotero_get_item_metadata(item_key=..., format=...)` (Markdown or `'bibtex'`).
- `zotero_get_item_children(item_key=...)` to obtain child attachment keys (`attachment_key`) and child notes.
- `zotero_get_attachment_path(item_key=...)` to resolve local files in Zotero storage.
- `zotero_export_bibliography(item_keys=..., collection_key=..., style=..., export_format=...)` using Zotero's CSL engine.

### 3. Read PDFs, Annotations & Notes Efficiently
- **Outline first**: `zotero_get_pdf_outline(item_key=...)` → then `zotero_read_pdf_pages(item_key=..., start_page=..., end_page=..., format='text')` to avoid dumping full papers unless requested.
- **Math/Figures/Tables**: When `zotero_read_pdf_pages` flags garbled equations or figures, switch to `zotero-pdf-deep-read` (`zotero_get_page_layout` + `format='image'`).
- **Full text fallback**: `zotero_get_item_fulltext(item_key=...)` only when full-paper text is genuinely required.
- **Annotations & Notes**: `zotero_get_annotations`, `zotero_get_notes`, and `zotero_synthesize_annotations`.

### 4. Citation Intelligence & Related Works
- `scite_check_retractions`, `scite_enrich_item`, `scite_enrich_search` (Scite supporting/contrasting/mentioning counts & retraction notices).
- `zotero_library_coverage`, `zotero_find_related_papers` (OpenAlex citation graph & gap analysis).
- `zotero_find_duplicates`, `zotero_get_item_related` (read-only hygiene & relation lookup).

## Write Operations (Zotero 10+ Opt-In)
- Only invoke mutating tools when the user explicitly requests modifying their Zotero library.
- Always check `zotero_write_capabilities` first; if local writes are supported on Zotero 10+ without a saved key, guide the user to authorize via `zotero_authorize_local_writes` (triggers a Zotero desktop confirmation dialog) or run `uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp authorize-local`.

## Combining with `scientific-literature`
- Pair local Zotero attachment paths (`zotero_get_attachment_path`) with `scientific-literature` skills (`citation-checker`, `paper-processing`, `dataset-curator`) for citation auditing and structured dataset extraction.
