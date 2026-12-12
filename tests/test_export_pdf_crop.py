"""Tests for skills/zotero-pdf-deep-read/scripts/export_pdf_crop.py."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pymupdf
import pytest

SCRIPT_PATH = (
    Path(__file__).resolve().parent.parent
    / "skills"
    / "zotero-pdf-deep-read"
    / "scripts"
    / "export_pdf_crop.py"
)


@pytest.fixture()
def sample_pdf(tmp_path: Path) -> Path:
    pdf_path = tmp_path / "sample.pdf"
    doc = pymupdf.open()
    for idx in range(2):
        page = doc.new_page(width=600, height=800)
        page.insert_text((60, 80), f"Sample Page {idx + 1}", fontsize=20)
        page.draw_rect(pymupdf.Rect(60, 160, 300, 400), color=(0.8, 0.1, 0.1), fill=(0.9, 0.85, 0.85))
    doc.save(str(pdf_path))
    doc.close()
    return pdf_path


def test_export_full_page_and_cropped_region(sample_pdf: Path, tmp_path: Path) -> None:
    full_out = tmp_path / "out" / "page1_full.png"
    res_full = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), "--pdf", str(sample_pdf), "--page", "1", "--out", str(full_out), "--dpi", "144"],
        capture_output=True,
        text=True,
        check=True,
    )
    full_meta = json.loads(res_full.stdout)
    assert full_meta["page"] == 1
    assert full_meta["total_pages"] == 2
    assert full_meta["dpi"] == 144
    assert full_meta["rect"] is None
    assert full_out.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")

    crop_out = tmp_path / "out" / "page1_crop.png"
    res_crop = subprocess.run(
        [
            sys.executable,
            str(SCRIPT_PATH),
            "--pdf",
            str(sample_pdf),
            "--page",
            "1",
            "--rect",
            "0.1,0.2,0.4,0.3",
            "--padding",
            "0.01",
            "--dpi",
            "144",
            "--out",
            str(crop_out),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    crop_meta = json.loads(res_crop.stdout)
    assert crop_meta["width"] < full_meta["width"]
    assert crop_meta["height"] < full_meta["height"]
    assert crop_meta["rect"] is not None
    assert crop_out.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")


def test_export_rejects_invalid_page_or_rect(sample_pdf: Path, tmp_path: Path) -> None:
    bad_page = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), "--pdf", str(sample_pdf), "--page", "99", "--out", str(tmp_path / "bad.png")],
        capture_output=True,
        text=True,
    )
    assert bad_page.returncode != 0
    assert "out of range" in bad_page.stderr

    bad_rect = subprocess.run(
        [
            sys.executable,
            str(SCRIPT_PATH),
            "--pdf",
            str(sample_pdf),
            "--page",
            "1",
            "--rect",
            "0.2,0.2,0,0.3",
            "--out",
            str(tmp_path / "bad_rect.png"),
        ],
        capture_output=True,
        text=True,
    )
    assert bad_rect.returncode != 0
    assert "Error:" in bad_rect.stderr
