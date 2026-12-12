"""Render a PDF page or normalized bounding-box region to a PNG image."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pymupdf


def parse_rect(raw: str) -> tuple[float, float, float, float]:
    """Parse a comma-separated normalized rect ``x,y,w,h`` into floats."""
    parts = [p.strip() for p in raw.split(",")]
    if len(parts) != 4:
        raise ValueError(f"--rect must have 4 comma-separated floats (x,y,w,h), got: {raw!r}")
    try:
        x, y, w, h = (float(p) for p in parts)
    except ValueError as exc:
        raise ValueError(f"--rect contains non-numeric value: {raw!r}") from exc
    if not (0.0 <= x < 1.0 and 0.0 <= y < 1.0):
        raise ValueError(f"--rect origin (x, y) must satisfy 0 <= v < 1, got ({x}, {y})")
    if w <= 0.0 or h <= 0.0:
        raise ValueError(f"--rect width and height must be > 0, got ({w}, {h})")
    return x, y, w, h


def export_crop(
    pdf_path: Path,
    page_num: int,
    out_path: Path,
    *,
    rect: tuple[float, float, float, float] | None = None,
    dpi: int = 200,
    padding: float = 0.01,
) -> dict:
    """Render a full page or normalized crop region from ``pdf_path`` to ``out_path``."""
    if not pdf_path.is_file():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    dpi = max(72, min(400, int(dpi)))
    padding = max(0.0, min(0.1, float(padding)))

    with pymupdf.open(str(pdf_path)) as doc:
        total_pages = doc.page_count
        if page_num < 1 or page_num > total_pages:
            raise ValueError(f"Page {page_num} out of range (1..{total_pages})")

        page = doc.load_page(page_num - 1)
        page_rect = page.rect
        clip_rect = page_rect
        applied_rect: list[float] | None = None

        if rect is not None:
            x, y, w, h = rect
            x0 = max(0.0, x - padding)
            y0 = max(0.0, y - padding)
            x1 = min(1.0, x + w + padding)
            y1 = min(1.0, y + h + padding)
            if x1 <= x0 or y1 <= y0:
                raise ValueError(f"Degenerate crop rect after clamping: {[x0, y0, x1, y1]}")
            clip_rect = pymupdf.Rect(
                page_rect.x0 + x0 * page_rect.width,
                page_rect.y0 + y0 * page_rect.height,
                page_rect.x0 + x1 * page_rect.width,
                page_rect.y0 + y1 * page_rect.height,
            )
            applied_rect = [
                round(x0, 4),
                round(y0, 4),
                round(x1 - x0, 4),
                round(y1 - y0, 4),
            ]

        scale = dpi / 72.0
        pixmap = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), clip=clip_rect, alpha=False)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        pixmap.save(str(out_path))

        return {
            "path": str(out_path),
            "page": page_num,
            "total_pages": total_pages,
            "dpi": dpi,
            "width": pixmap.width,
            "height": pixmap.height,
            "rect": applied_rect,
        }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Render a PDF page or normalized [x, y, w, h] region to a PNG file."
    )
    parser.add_argument("--pdf", required=True, help="Path to local PDF file")
    parser.add_argument("--page", required=True, type=int, help="1-based page number")
    parser.add_argument("--out", required=True, help="Output PNG file path")
    parser.add_argument(
        "--rect",
        default=None,
        help="Optional normalized crop box x,y,w,h (0..1), e.g. from zotero_get_page_layout",
    )
    parser.add_argument("--dpi", type=int, default=200, help="Render DPI (72..400, default 200)")
    parser.add_argument(
        "--padding",
        type=float,
        default=0.01,
        help="Normalized margin padding around --rect (0..0.1, default 0.01)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        parsed_rect = parse_rect(args.rect) if args.rect else None
        result = export_crop(
            Path(args.pdf),
            args.page,
            Path(args.out),
            rect=parsed_rect,
            dpi=args.dpi,
            padding=args.padding,
        )
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
