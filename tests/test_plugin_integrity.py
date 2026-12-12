"""Integrity, schema, skill-accuracy, and privacy checks for antigravity-zotero."""

from __future__ import annotations

import asyncio
import json
import os
import re
import tomllib
from pathlib import Path

from zotero_mcp.toolsets import TOOLSETS, apply_toolsets, resolve_enabled

REPO_ROOT = Path(__file__).resolve().parent.parent

ALLOWED_PLUGIN_JSON_KEYS = {
    "name",
    "displayName",
    "version",
    "description",
    "logo",
    "suggestedPrompts",
    "author",
    "homepage",
    "repository",
    "disabled",
}

EXPECTED_SKILLS = {
    "zotero",
    "zotero-literature-review",
    "zotero-pdf-deep-read",
    "zotero-library-curation",
}


def _parse_frontmatter(skill_md: Path) -> dict[str, str]:
    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
    assert match, f"Missing YAML frontmatter in {skill_md}"
    meta: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, val = line.split(":", 1)
            meta[key.strip()] = val.strip()
    return meta


def test_plugin_json_and_pyproject_consistency() -> None:
    plugin = json.loads((REPO_ROOT / "plugin.json").read_text(encoding="utf-8"))
    pyproject = tomllib.loads((REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))

    assert set(plugin.keys()) <= ALLOWED_PLUGIN_JSON_KEYS
    assert plugin["name"] == "zotero"
    assert plugin["version"] == pyproject["project"]["version"]
    assert (REPO_ROOT / plugin["logo"]).is_file()
    prompts = plugin.get("suggestedPrompts", [])
    assert 1 <= len(prompts) <= 3
    assert all(isinstance(p, str) and p.strip() for p in prompts)


def test_mcp_config_and_toolsets_valid() -> None:
    mcp_cfg = json.loads((REPO_ROOT / "mcp_config.json").read_text(encoding="utf-8"))
    servers = mcp_cfg["mcpServers"]
    assert "zotero_mcp" in servers

    srv = servers["zotero_mcp"]
    assert srv["command"] == "uv"
    assert "${PLUGIN_ROOT}" in srv["args"]

    env = srv["env"]
    assert env["ZOTERO_LOCAL"] == "true"
    assert "localhost" in env.get("NO_PROXY", "")
    assert "127.0.0.1" in env.get("NO_PROXY", "")
    assert "localhost" in env.get("no_proxy", "")

    toolsets_spec = env["ZOTERO_MCP_TOOLSETS"]
    enabled = resolve_enabled(toolsets_spec, transport="stdio", semantic_installed=False)
    for expected_group in ("libraries", "pdf-geometry", "scite", "discovery", "duplicates", "relations"):
        assert expected_group in enabled


def test_skills_frontmatter_and_referenced_tool_names() -> None:
    skill_dirs = {p.name for p in (REPO_ROOT / "skills").iterdir() if p.is_dir()}
    assert EXPECTED_SKILLS <= skill_dirs

    mcp_cfg = json.loads((REPO_ROOT / "mcp_config.json").read_text(encoding="utf-8"))
    toolsets_spec = mcp_cfg["mcpServers"]["zotero_mcp"]["env"]["ZOTERO_MCP_TOOLSETS"]
    os.environ["ZOTERO_MCP_TOOLSETS"] = toolsets_spec

    from zotero_mcp.server import mcp

    apply_toolsets(mcp, raw=toolsets_spec, transport="stdio")
    registered_tools = asyncio.run(mcp.list_tools())
    all_tool_names = {t.name for t in registered_tools}
    enabled_groups = resolve_enabled(toolsets_spec, transport="stdio", semantic_installed=False)
    disabled_tools = {
        name
        for group, tools in TOOLSETS.items()
        if group not in enabled_groups
        for name in tools
    }
    active_tool_names = all_tool_names - disabled_tools
    assert len(active_tool_names) == 45

    tool_ref_pattern = re.compile(r"`((?:zotero|scite)_[a-z0-9_]+)(?:\(|`)")
    for skill_dir in sorted((REPO_ROOT / "skills").iterdir()):
        if not skill_dir.is_dir():
            continue
        skill_md = skill_dir / "SKILL.md"
        assert skill_md.is_file()
        meta = _parse_frontmatter(skill_md)
        assert meta.get("name") == skill_dir.name
        assert meta.get("description")

        content = skill_md.read_text(encoding="utf-8")
        referenced = set(tool_ref_pattern.findall(content)) - {"zotero_mcp"}
        unknown = referenced - active_tool_names
        assert not unknown, f"{skill_md} references unknown/disabled tools: {sorted(unknown)}"


def test_no_personal_paths_or_secrets_in_repo() -> None:
    skip_dirs = {".git", ".venv", "__pycache__", ".pytest_cache"}
    user_home_pattern = re.compile(r"(/Users/[A-Za-z0-9._-]+|C:\\Users\\[A-Za-z0-9._-]+)")
    secret_pattern = re.compile(r'"ZOTERO_API_KEY"\s*:\s*"(?!YOUR_)[A-Za-z0-9_-]{10,}"')

    for path in REPO_ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in skip_dirs for part in path.parts):
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        if path.suffix in {".png", ".jpg", ".webp", ".pdf"}:
            continue

        text = path.read_text(encoding="utf-8", errors="ignore")
        assert not user_home_pattern.search(text), f"Personal home path found in {path}"
        assert not secret_pattern.search(text), f"Possible hardcoded API key found in {path}"
