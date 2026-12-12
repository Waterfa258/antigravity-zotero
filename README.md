<div align="center">

<img src="assets/logo.svg" alt="Zotero for Antigravity Logo" width="88" height="88" />

<h1>Zotero for Antigravity</h1>

<p>
  <strong>面向 Antigravity 的本地 Zotero 桌面端文献库与科研工作流插件</strong><br />
  <sub>Zotero 7 / 10+ 本地直连 · 45 个 MCP 工具 · 4 个科研 Skill · Scite 撤稿检测 · OpenAlex 空白发现 · 多模态 PDF 图表公式精读</sub>
</p>

<p>
  <a href="https://github.com/Waterfa258/antigravity-zotero/tags">
    <img src="https://img.shields.io/badge/version-v1.1.0-CC2936?style=flat-square" alt="Version" />
  </a>
  <a href="https://github.com/Waterfa258/antigravity-zotero/actions/workflows/ci.yml">
    <img src="https://github.com/Waterfa258/antigravity-zotero/actions/workflows/ci.yml/badge.svg?style=flat-square" alt="CI" />
  </a>
  <a href="https://antigravity.google/">
    <img src="https://img.shields.io/badge/Antigravity-Plugin%20%2B%20MCP-4285f4?style=flat-square&logo=google&logoColor=white" alt="Antigravity Plugin" />
  </a>
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.10--3.13-3776ab?style=flat-square&logo=python&logoColor=white" alt="Python 3.10-3.13" />
  </a>
  <a href="https://docs.astral.sh/uv/">
    <img src="https://img.shields.io/badge/managed%20by-uv-de5fe9?style=flat-square" alt="uv" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/license-MIT-16a34a?style=flat-square" alt="MIT License" />
  </a>
  <a href="https://github.com/Waterfa258/antigravity-zotero/stargazers">
    <img src="https://img.shields.io/github/stars/Waterfa258/antigravity-zotero?style=flat-square&color=f59e0b" alt="GitHub Stars" />
  </a>
</p>

<p>
  <a href="#-核心亮点">✨ 核心亮点</a> &nbsp;·&nbsp;
  <a href="#-4-大科研工作流-skill">🧭 Skill 套件</a> &nbsp;·&nbsp;
  <a href="#-工作原理">🏗️ 工作原理</a> &nbsp;·&nbsp;
  <a href="#-快速安装">📦 快速安装</a> &nbsp;·&nbsp;
  <a href="#-内置-mcp-工具一览45-个">🧰 工具清单</a> &nbsp;·&nbsp;
  <a href="docs/configuration.md">⚙️ 进阶配置</a> &nbsp;·&nbsp;
  <a href="#-english-summary">🌐 English</a>
</p>

</div>

---

## ✨ 核心亮点

| 能力模块 | 痛点解决与体验亮点 |
| :--- | :--- |
| ⚡ **本地直连零密钥读取** | 基于本地 Zotero SQLite 数据库与 Local API（`http://localhost:23119`），**无需申请 Zotero Web API Key**，数据完全留在本地；只读检索即使关闭客户端也可直接读取 |
| 🖼️ **多模态 PDF 图表与公式精读** | 先用 `zotero_get_pdf_outline` 定位章节，再通过 `zotero_get_page_layout` 探测图表/表格/公式坐标，直接用 `zotero_read_pdf_pages(..., format='image', rect=...)` 放大看图，也支持用内置 `export_pdf_crop.py` 导出高清 PNG |
| 🛡️ **Scite 撤稿检测与引文可信度** | 综述或引用前可一键排查整个分类或标签下是否存在 **撤稿（Retracted）/ 更正 / 关注声明**，并查看 Supporting / Contrasting / Mentioning 引文数量 |
| 🔭 **OpenAlex 文献查漏补缺** | 通过 `zotero_library_coverage` 与 `zotero_find_related_papers` 追踪引文网络，自动标记哪些高影响相关论文尚未入库 |
| 🧹 **文库去重与中文独立 PDF 补全** | 支持预览后安全合并重复条目（`zotero_find_duplicates` / `zotero_merge_duplicates`），并支持识别只有单独 PDF 附件的中文论文首页信息、自动创建父条目并关联原附件 |
| ✍️ **支持 Zotero 10+ 本地写入** | 授权后可直接在对话中按 DOI / URL / ISBN / PMID / BibTeX / 本地文件新增文献、管理分类与标签、创建笔记和 PDF 批注，支持导出 **BibTeX** 与 CSL 引用 |
| 📦 **开箱即用，零硬编码路径** | 采用 `uv` + `pyproject.toml` + `uv.lock` 托管 Python 环境（锁定 `3.10–3.13`），内置 `NO_PROXY` / `no_proxy` 防代理拦截回环地址 |
| 🔗 **与 Scientific Literature 插件联动** | 可通过 `zotero_get_attachment_path` 获取本地 PDF 路径，无缝配合 Antigravity 的 `Scientific Literature` 插件做引文核查（`citation-checker`）与在线检索入库 |

---

## 🧭 4 大科研工作流 Skill

| Skill | 目录 | 核心场景 |
| :--- | :--- | :--- |
| **`zotero`** | [`skills/zotero`](skills/zotero/SKILL.md) | 通用总控路由：检索文库、浏览分类与标签、查看近期文献、导出 BibTeX/CSL、检查读写授权 |
| **`zotero-literature-review`** | [`skills/zotero-literature-review`](skills/zotero-literature-review/SKILL.md) | 分类文献综述：Scope 梳理 → Scite 撤稿与争议排查 → 批注笔记聚合 → OpenAlex 覆盖度与缺失文献发现 → 输出对比表与引用 |
| **`zotero-pdf-deep-read`** | [`skills/zotero-pdf-deep-read`](skills/zotero-pdf-deep-read/SKILL.md) | 多模态 PDF 精读：`zotero_get_pdf_outline` → 文本预读 → `zotero_get_page_layout` 定位图表/公式 → 区域放大看图 / [`export_pdf_crop.py`](skills/zotero-pdf-deep-read/scripts/export_pdf_crop.py) 裁剪导出 PNG → 写回读书笔记 |
| **`zotero-library-curation`** | [`skills/zotero-library-curation`](skills/zotero-library-curation/SKILL.md) | 入库与整理：按 DOI/文件批量入库、中文/本地独立 PDF 补全父条目（`zotero_set_item_parent`）、去重预览合并、标签/关联条目维护 |

---

## 🏗️ 工作原理

```mermaid
flowchart LR
    A["Antigravity Agent + 4 Research Skills"] <-->|"MCP (stdio) via uv"| B["zotero-mcp-server[pdf] (45 Tools)"]
    B -->|"只读直连（快速/离线可用）"| C["本地 Zotero SQLite & storage/"]
    B <-->|"实时读写 & Zotero 10+ 授权写入 (NO_PROXY)"| D["Zotero Desktop Local API (localhost:23119)"]
    B <-->|"Scite / OpenAlex 公开学术接口"| E["撤稿排查与引文网络拓展"]
```

---

## 📦 快速安装

> [!NOTE]
> **环境要求**：
> 1. 已安装 [Antigravity](https://antigravity.google/) 与 [`uv`](https://docs.astral.sh/uv/getting-started/installation/)。
> 2. 已安装 **Zotero 7 或 Zotero 10+** 桌面端，并在 Zotero **设置（Settings）→ 高级（Advanced）** 中勾选 **「允许此计算机上的其他应用程序与 Zotero 通信（Allow other applications on this computer to communicate with Zotero）」**。

### 方式一：发给 Antigravity 自动安装（推荐）

把下面这段话直接发送给 Antigravity，让它帮你拉取并重载插件：

> 帮我把 GitHub 仓库 `https://github.com/Waterfa258/antigravity-zotero.git` 作为 Antigravity 插件安装到 `~/.gemini/config/plugins/zotero`（如果目录已存在请先拉取更新），并在该目录下运行 `uv sync` 初始化依赖后刷新加载 `zotero_zotero_mcp`。

### 方式二：手动克隆安装

```bash
git clone https://github.com/Waterfa258/antigravity-zotero.git ~/.gemini/config/plugins/zotero
uv --directory ~/.gemini/config/plugins/zotero sync
```

然后重启 Antigravity（或在设置中的 **MCP Servers** 刷新 `zotero_zotero_mcp`），即可开始在对话中直接读取你的 Zotero 文库。

---

## ✍️ 开启本地写入权限（Zotero 10+ 可选）

默认配置下即可进行所有**只读检索、PDF 精读、Scite 排查与引用导出**。如果你希望让 Antigravity 也能向本地 Zotero 10+ 文库**新增文献、补全父条目、创建笔记或合并重复项**，任选以下一种方式授权：

- **对话内触发**：保持 Zotero 打开，对 Antigravity 说 *“帮我授权 Zotero 本地写入权限”*（调用 `zotero_authorize_local_writes`），并在 Zotero 弹窗点击 **Always Allow**。
- **命令行触发**：
  ```bash
  uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp authorize-local
  ```

---

## 💬 对话使用示例

- *“列出我 Zotero 最近添加的 10 篇文献，并检查有没有被撤稿或存在争议的论文。”*
- *“汇总我某个 Zotero 分类下的全部论文，结合我的划线批注做对比表，再看看 OpenAlex 上有没有漏掉的关键文献。”*
- *“帮我精读这篇论文第 4 页的实验曲线图和公式，如有需要顺便把图裁剪导出成 PNG 并写一条结构化笔记回 Zotero。”*
- *“检查我这个分类里有哪些只有单独 PDF 没有父条目信息的中文论文，提取首页元数据帮我补全并整理标签。”*

---

## 🧰 内置 MCP 工具一览（45 个）

本插件默认启用核心工具集与 `libraries`、`pdf-geometry`、`scite`、`discovery`、`duplicates`、`relations` 工具组（共 **45** 个工具，不拉取沉重的本地向量模型依赖）：

| 类别 | 包含工具 | 说明 |
| :--- | :--- | :--- |
| **检索与浏览** | `zotero_get_recent`、`zotero_search_items`、`zotero_advanced_search`、`zotero_search_by_citation_key`、`zotero_get_collections`、`zotero_search_collections`、`zotero_get_collection_items`、`zotero_get_tags` | 近期文献、关键词/高级字段/BetterBibTeX 引用键检索、分类树与标签浏览 |
| **元数据与引用** | `zotero_get_item_metadata`、`zotero_get_item_children`、`zotero_get_attachment_path`、`zotero_export_bibliography` | 详细信息（Markdown / BibTeX）、子附件路径、CSL 参考文献格式化导出 |
| **PDF 精读与多模态** | `zotero_get_pdf_outline`、`zotero_read_pdf_pages`、`zotero_get_page_layout`、`zotero_get_item_fulltext` | PDF 目录大纲、按页码区间文本/PNG 图片读取、图表与公式区域探测、全文提取 |
| **批注与笔记** | `zotero_get_annotations`、`zotero_get_notes`、`zotero_synthesize_annotations` | 读取 PDF 高亮/下划线/评论与笔记，跨条目聚合批注摘要 |
| **引文排查与发现** | `scite_check_retractions`、`scite_enrich_item`、`scite_enrich_search`、`zotero_find_related_papers`、`zotero_library_coverage` | Scite 撤稿预警与正反引文统计，OpenAlex 覆盖度评估与引文网络拓展 |
| **文库维护与写入** | `zotero_add_item`、`zotero_attach_file`、`zotero_update_item`、`zotero_delete_item`、`zotero_manage_note`、`zotero_create_annotation`、`zotero_update_annotation`、`zotero_delete_annotation`、`zotero_manage_collection`、`zotero_set_item_collections`、`zotero_set_item_parent`、`zotero_batch_update`、`zotero_find_duplicates`、`zotero_merge_duplicates`、`zotero_add_item_relation`、`zotero_remove_item_relation`、`zotero_get_item_related` | 按 DOI/URL/ISBN/PMID/BibTeX/本地文件入库，独立 PDF 补全父条目、查重合并、关联条目、管理笔记批注与分类 |
| **多文库与授权状态** | `zotero_list_libraries`、`zotero_switch_library`、`zotero_write_capabilities`、`zotero_authorize_local_writes` | 查看/切换个人与群组文库、检查读写模式并触发 Zotero 10+ 本地授权弹窗 |

---

## ⚙️ 进阶配置与本地测试

- **混合模式 / WebDAV / 纯云端 / `[semantic]` 语义向量检索**：详见完整文档 [docs/configuration.md](docs/configuration.md)。
- **升级底层服务**：
  ```bash
  uv --directory ~/.gemini/config/plugins/zotero sync --upgrade
  ```
- **运行本地开发与完整性测试**：
  ```bash
  uv --directory ~/.gemini/config/plugins/zotero sync --extra dev
  uv --directory ~/.gemini/config/plugins/zotero run pytest -v
  ```

---

## 🙏 致谢

本插件的底层 MCP 服务由优秀的开源项目 [`54yyyu/zotero-mcp`](https://github.com/54yyyu/zotero-mcp)（[`zotero-mcp-server`](https://pypi.org/project/zotero-mcp-server/)）强力驱动。

---

## 🌐 English Summary

**Zotero for Antigravity** (`v1.1.0`) packages [`zotero-mcp-server[pdf]`](https://pypi.org/project/zotero-mcp-server/) as a zero-config, portable Antigravity plugin managed by `uv`:

- **45 MCP Tools Out of the Box**: Combines core Zotero read/write tools with `libraries`, `pdf-geometry`, `scite` (retraction & citation vetting), `discovery` (OpenAlex related papers & library coverage), `duplicates`, and `relations`.
- **4 Guided Research Skills**: `zotero` (router & general lookup), `zotero-literature-review`, `zotero-pdf-deep-read` (multimodal `zotero_get_page_layout` + zoomed PNG reading + [`export_pdf_crop.py`](skills/zotero-pdf-deep-read/scripts/export_pdf_crop.py)), and `zotero-library-curation` (including standalone PDF parent metadata recovery and safe duplicate merging).
- **Zero-Key Local Access & Proxy-Safe**: Reads directly from local Zotero SQLite and `http://localhost:23119` with `NO_PROXY` rules pre-configured; supports optional Zotero 10+ local writes, Hybrid/WebDAV, Cloud Web API, and `[semantic]` search (see [docs/configuration.md](docs/configuration.md)).
- **Quick Install & Test**:
  ```bash
  git clone https://github.com/Waterfa258/antigravity-zotero.git ~/.gemini/config/plugins/zotero
  uv --directory ~/.gemini/config/plugins/zotero sync
  ```
