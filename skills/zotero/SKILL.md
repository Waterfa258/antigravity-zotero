---
name: zotero
description: >-
  Use this skill when the user wants to read, search, browse, or summarize papers,
  collections, tags, notes, PDF full text, or PDF annotations/highlights from their
  local Zotero library, or export BibTeX/CSL citations from Zotero.
---

# Zotero Library Skill

This plugin exposes the local Zotero MCP server (`zotero_mcp`, configured with `ZOTERO_LOCAL=true` and `libraries,pdf-geometry` toolsets). Read tools read directly from your local Zotero SQLite database and Local API (`http://localhost:23119`), so no cloud API key is needed.

## Recommended Read Workflow

### 1. Discover Items & Browse Structure
- **Recent papers**: Call `zotero_get_recent` (optionally scoped by `collection_key`) to see recently added items.
- **Collections (分类/文件夹)**: Call `zotero_get_collections` for the full indented tree, or `zotero_search_collections` for fuzzy name matching, then `zotero_get_collection_items` (`detail`: `'keys_only'`, `'summary'`, or `'full'`).
  - Note: Standalone PDFs without parent items appear inside collections with `Type: attachment` and can be inspected via `zotero_get_collection_items` or `zotero_get_item_fulltext` / `zotero_read_pdf_pages`.
- **Keyword / Structured Search**:
  - `zotero_search_items`: Keyword search (`query`, optional `qmode='everything'` to include fulltext/notes, optional `tag`, `item_type`).
  - `zotero_advanced_search`: Multi-condition filtering (date ranges, specific fields, item types).
  - `zotero_search_by_citation_key`: Exact lookup by BetterBibTeX citation key.
  - `zotero_get_tags`: List all tags in the active library.
- **Multiple Libraries**: Use `zotero_list_libraries` and `zotero_switch_library` when working across personal and group libraries.

### 2. Inspect Metadata, Citations & Children
- `zotero_get_item_metadata`: Retrieve detailed metadata for an 8-character `item_key` (supports Markdown or `format='bibtex'`).
- `zotero_get_item_children`: List child attachments (PDFs) and child notes for a parent item.
- `zotero_get_attachment_path`: Resolve the local filesystem path of attachments under `~/Zotero/storage/`.
- `zotero_export_bibliography`: Format up to 100 `item_keys` (or a collection) using Zotero's CSL engine.

### 3. Read PDFs Efficiently (Prefer Outline + Page Ranges)
- **Step A**: Call `zotero_get_pdf_outline` on the `item_key` to inspect the table of contents and page numbers (<200 tokens).
- **Step B**: Call `zotero_read_pdf_pages` with `item_key`, `start_page`, and `end_page` to read only the relevant sections.
- **Step C**: Use `zotero_get_page_layout` to inspect figure/table/equation bounding boxes on a specific page when needed.
- **Full text fallback**: Only call `zotero_get_item_fulltext` when the user asks for the entire paper or when no outline/page range is suitable, as it returns full extracted text (~10K+ tokens).

### 4. Read Notes & PDF Annotations (批注/高亮)
- `zotero_get_annotations`: Fetch PDF/EPUB highlights, underlines, and user comments for one item or across the library.
- `zotero_get_notes`: Read or search Zotero notes.
- `zotero_synthesize_annotations`: Gather highlights, comments, and child notes across a scope into a per-paper digest for literature synthesis.

## Write Operations (Zotero 10+ Opt-In)
- Write tools (`zotero_add_item`, `zotero_attach_file`, `zotero_update_item`, `zotero_delete_item`, `zotero_manage_note`, `zotero_create_annotation`, `zotero_update_annotation`, `zotero_delete_annotation`, `zotero_manage_collection`, `zotero_set_item_collections`, `zotero_set_item_parent`, `zotero_batch_update`) require local write authorization in Zotero 10+.
- Only invoke write tools when the user explicitly asks to modify their Zotero library. Check `zotero_write_capabilities` first; if unauthorized, guide the user to authorize via `zotero_authorize_local_writes` (which triggers a Zotero confirmation dialog) or run `uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp authorize-local`.

## Combining with `scientific-literature`
- When the user wants to audit citations, download open-access supplements, or perform structured multi-paper extraction from files found in Zotero, retrieve the local PDF path with `zotero_get_attachment_path` and pair with the `scientific-literature` skills (`citation-checker`, `paper-processing`, `dataset-curator`).
