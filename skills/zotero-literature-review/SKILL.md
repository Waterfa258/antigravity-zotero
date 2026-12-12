---
name: zotero-literature-review
description: >-
  Use this skill when the user wants to synthesize a Zotero collection or research
  topic into a structured literature review or comparison table, vet cited papers
  for retractions or contrasting evidence via Scite, analyze library coverage and
  missing papers via OpenAlex, or export formatted bibliographies.
---

# Zotero Literature Review Skill

Use this workflow to turn a Zotero collection, tag, or topic search into an evidence-grounded synthesis with citation quality checks and gap analysis.

## Step-by-Step Workflow

### 1. Define the Review Scope
- **By collection**: Call `zotero_get_collections` or `zotero_search_collections(query=...)` to locate the target `collection_key`, then call `zotero_get_collection_items(collection_key=..., detail='summary')`.
- **By topic or tag**: Call `zotero_search_items(query=..., qmode='everything', tag=...)` or `zotero_advanced_search`.
- Remember: standalone PDFs inside a collection appear as `Type: attachment`; inspect them via `zotero_get_pdf_outline` / `zotero_read_pdf_pages` instead of assuming they have complete metadata.

### 2. Vet Paper Reliability & Retractions (Scite)
Before building conclusions on top of a set of papers:
- Run `scite_check_retractions(collection=..., tag=..., limit=...)` across the target collection or tag to flag any retracted, corrected, or expression-of-concern papers immediately.
- For core anchor papers, call `scite_enrich_item(item_key=...)` (or `doi=...`) to inspect supporting vs. contrasting vs. mentioning citation counts.
- Use `scite_enrich_search(query=..., limit=...)` when comparing search candidates by reception.

### 3. Synthesize User Highlights & Reading Notes
- Run `zotero_synthesize_annotations(collection_key=..., tag=...)` to gather existing highlights, comments, and child notes across the scope into one digest.
- For individual papers with rich child notes, supplement with `zotero_get_notes(item_key=...)` and `zotero_get_annotations(item_key=...)`.

### 4. Read Missing Method & Result Sections Efficiently
- For papers lacking annotations or needing exact experimental parameters:
  1. `zotero_get_pdf_outline(item_key=...)` to find Methodology / Results / Discussion pages.
  2. `zotero_read_pdf_pages(item_key=..., start_page=..., end_page=..., format='text')` to read only the relevant pages.
  3. If a critical page contains garbled tables, charts, or equations, switch to `zotero-pdf-deep-read` (`zotero_get_page_layout` + `zotero_read_pdf_pages(..., format='image')`).

### 5. Identify Research Gaps & Related Literature (OpenAlex)
- Run `zotero_library_coverage(collection_key=...)` to assess citation coverage and surface highly cited works in the field that are not yet in the Zotero collection.
- For key seminal or recent papers, run `zotero_find_related_papers(identifier=..., direction=...)` to find upstream references and downstream follow-up studies, flagging which ones are already in Zotero vs. missing.
- If the user wants to import missing papers found via OpenAlex (or `scientific-literature` search skills), delegate to `zotero-library-curation` (`zotero_add_item`).

### 6. Format Output & Export Bibliography
- Present a structured comparison table (Paper & Year, Problem/Material/Domain, Method/Parameters, Key Quantitative Findings, Limitations, Scite Notices).
- Export formal citations via `zotero_export_bibliography(item_keys=..., collection_key=..., style=..., export_format=...)` or BibTeX via `zotero_get_item_metadata(item_key=..., format='bibtex')`.
- When drafting a manuscript section from the review, recommend running the `citation-checker` skill from `scientific-literature` to audit attributed claims against the PDFs.
