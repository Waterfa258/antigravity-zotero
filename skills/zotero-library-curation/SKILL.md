---
name: zotero-library-curation
description: >-
  Use this skill when the user wants to add papers to Zotero via DOI, URL,
  ISBN, PMID, BibTeX, or local files; recover parent metadata for standalone PDF
  attachments (including Chinese PDFs); find and merge duplicates; batch-tag or
  organize collections; or link related papers in Zotero.
---

# Zotero Library Curation & Ingestion Skill

Use this skill for organizing, enriching, deduplicating, and importing items into the user's Zotero library.

## 1. Pre-Check Write Authorization
Before any mutating operation (`zotero_add_item`, `zotero_attach_file`, `zotero_update_item`, `zotero_delete_item`, `zotero_manage_collection`, `zotero_set_item_collections`, `zotero_set_item_parent`, `zotero_batch_update`, `zotero_manage_note`, `zotero_merge_duplicates`, `zotero_add_item_relation`, `zotero_remove_item_relation`):
- Call `zotero_write_capabilities`.
- If in local mode on Zotero 10+ with no saved key, tell the user to switch to the Zotero desktop window and call `zotero_authorize_local_writes` (or instruct them to run `uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp authorize-local`).
- Never perform destructive merges or deletions (`zotero_merge_duplicates`, `zotero_delete_item`) without first showing a preview and getting explicit user confirmation.

## 2. Smart Paper Ingestion
- **By identifier or snippet**: Call `zotero_add_item(source=..., source_type=..., collections=..., tags=..., create_missing_collections=True)` for DOI, arXiv URL/ID, ISBN, PMID, BibTeX, CSL JSON, or local PDF files (`attach_mode` defaults to attaching open-access/local PDFs cleanly).
- **Attach file to existing item**: Use `zotero_attach_file(item_key=..., file_path=...)`.
- **Sync with `scientific-literature` searches**: When literature search skills (`literature-search-openalex`, `literature-search-arxiv`, `pubmed-database`, `literature-search-biorxiv`, `literature-search-europepmc`) discover relevant papers not yet in Zotero, offer to import selected DOIs/URLs via `zotero_add_item`.

## 3. Recover Parent Metadata for Standalone PDFs (Especially Chinese / Local PDFs)
Local or CNKI PDFs dropped into Zotero frequently sit in collections as standalone `attachment` items with no parent bibliographic record:
1. List the collection via `zotero_get_collection_items(collection_key=..., detail='summary')` and spot entries with `Type: attachment`.
2. Read page 1 (and page 2 if needed) via `zotero_read_pdf_pages(item_key=<att_key>, start_page=1, end_page=2, format='text')` to extract title, authors, journal/conference, year, abstract, and DOI (if present).
3. Present the extracted bibliographic metadata to the user for confirmation, then:
   - If a valid DOI was found, create the parent item via `zotero_add_item(source=<doi>, source_type='doi', collections=...)` (or if no DOI exists, pass structured CSL JSON via `zotero_add_item(source=<csl_json>, source_type='csl_json', collections=...)`).
   - Re-parent the original standalone PDF attachment under the newly created parent item using `zotero_set_item_parent(item_key=<att_key>, parent_key=<new_parent_key>)` so existing highlights/annotations stay intact!

## 4. Deduplication & Library Hygiene
- **Find duplicates first (read-only)**: Call `zotero_find_duplicates(collection_key=..., method=..., limit=...)` and report candidate duplicate groups (`keeper_key`, `duplicate_keys`, fields/attachments difference) to the user.
- **Merge only after confirmation**: Once the user confirms which item to keep, invoke `zotero_merge_duplicates` with `confirm=True` (and `plan_token` / `keeper_key` + `duplicate_keys` as guided by the preview output).
- **Collections & Tags**:
  - `zotero_manage_collection` to create, rename, or reorganize collections.
  - `zotero_set_item_collections` to add/remove items across collections without disturbing other memberships.
  - `zotero_batch_update` to batch-add/remove tags or update `Extra` key-value lines (e.g., Citation Keys).
  - `zotero_update_item` to patch individual item metadata fields or creators.

## 5. Maintain Item Relations
- Inspect existing links with `zotero_get_item_related(item_key=...)`.
- Link follow-up, replication, dataset, or companion papers via `zotero_add_item_relation(item_key=..., related_item_key=...)` (or unlink via `zotero_remove_item_relation`).
