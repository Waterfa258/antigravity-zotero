---
name: zotero-pdf-deep-read
description: >-
  Use this skill when the user wants to deeply inspect figures, plots,
  microscopy images, tables, or mathematical equations in a Zotero PDF using
  multimodal vision, crop PDF regions to PNG files, or write structured study
  notes and highlights back to Zotero.
---

# Zotero Multimodal PDF Deep-Read Skill

Text extraction frequently scrambles multi-column tables, plots, microscopy images, and display equations. Use this multimodal pipeline to inspect visual regions directly at high resolution and optionally export cropped PNG figures.

## Multimodal Reading Pipeline

### 1. Locate Target Pages
- Call `zotero_get_pdf_outline(item_key=...)` to inspect the table of contents and page numbers.
- Call `zotero_read_pdf_pages(item_key=..., start_page=..., end_page=..., format='text')` on the target pages. Watch for pages flagged as having garbled math, figures, or tables.

### 2. Resolve `attachment_key` & Detect Page Layout
- `zotero_get_page_layout` requires the PDF **`attachment_key`** (NOT a parent article `item_key`).
- If you started from a parent article key, call `zotero_get_item_children(item_key=...)` first and pick the `application/pdf` attachment's key. (If the item itself is a standalone attachment, use its key directly.)
- Call `zotero_get_page_layout(attachment_key=..., page=N)` (1-indexed `page`) to obtain normalized `[x, y, width, height]` bounding boxes (`0..1`) for figures, tables, and display equations on page `N`.

### 3. Inspect Regions Visually via MCP Image Output
- **Full-page overview**: `zotero_read_pdf_pages(item_key=..., start_page=N, format='image')` when you need full visual context of a page (keep page ranges tight; up to 10 pages per call).
- **Zoomed region inspection**: Pass `rect=[x, y, width, height]` from `zotero_get_page_layout` into `zotero_read_pdf_pages(item_key=..., start_page=N, format='image', rect=[x, y, width, height])` to zoom directly into a chart, table, or equation at crisp resolution.

### 4. Export High-DPI Cropped PNGs to Disk (Optional)
When the user wants extracted figures/tables/equations saved as local PNG files (e.g., for slides, reports, or sharing):
1. Resolve the local PDF path via `zotero_get_attachment_path(item_key=...)`.
2. Run [export_pdf_crop.py](./scripts/export_pdf_crop.py) inside the plugin's `uv` environment:
   ```bash
   uv --directory ~/.gemini/config/plugins/zotero run python \
     ~/.gemini/config/plugins/zotero/skills/zotero-pdf-deep-read/scripts/export_pdf_crop.py \
     --pdf "/path/to/paper.pdf" \
     --page 4 \
     --rect 0.08,0.12,0.84,0.36 \
     --dpi 240 \
     --out "./figure_page4.png"
   ```
   - Omit `--rect` to render the entire page as PNG.
   - Verify the returned JSON (`path`, `width`, `height`, `rect`) and inspect the saved PNG with `read_file` if needed.

### 5. Save Notes or Annotations Back to Zotero (Only When Requested)
- Check `zotero_write_capabilities` first (and guide authorization via `zotero_authorize_local_writes` if needed on Zotero 10+).
- Create structured reading notes under the paper using `zotero_manage_note(action='create', item_key=..., note_title=..., note_text=...)`.
- Add highlights or area annotations using `zotero_create_annotation(attachment_key=..., page=..., text=..., rect=..., comment=...)` (remember `page` and `attachment_key` must match the PDF attachment).
