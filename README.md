<div align="center">

<img src="assets/logo.svg" alt="Zotero for Antigravity Logo" width="88" height="88" />

<h1>Zotero for Antigravity</h1>

<p>
  <strong>面向 Antigravity 的本地 Zotero 桌面端文献库接入插件</strong><br />
  <sub>Zotero 7 / 10+ 本地免密直连 · 中英文检索与分类浏览 · PDF 大纲与分页精读 · 批注笔记汇总 · BibTeX 导出 · 可选本地写入</sub>
</p>

<p>
  <a href="https://github.com/Waterfa258/antigravity-zotero/tags">
    <img src="https://img.shields.io/badge/version-v1.0.0-CC2936?style=flat-square" alt="Version" />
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
  <a href="#-工作原理">🏗️ 工作原理</a> &nbsp;·&nbsp;
  <a href="#-快速安装">📦 快速安装</a> &nbsp;·&nbsp;
  <a href="#-开启本地写入权限zotero-10-可选">✍️ 本地写入</a> &nbsp;·&nbsp;
  <a href="#-内置-mcp-工具一览">🧰 工具清单</a> &nbsp;·&nbsp;
  <a href="#-english-summary">🌐 English</a>
</p>

</div>

---

## ✨ 核心亮点

| 能力模块 | 痛点解决与体验亮点 |
| :--- | :--- |
| ⚡ **本地直连零密钥读取** | 基于本地 Zotero SQLite 数据库与 Local API（`http://localhost:23119`），**无需申请 Zotero Web API Key**，数据完全留在本地；多数只读检索即使关闭客户端也可直接读取 |
| 📖 **高省 Token 的 PDF 精读流** | 优先通过 `zotero_get_pdf_outline` 获取目录大纲与页码，再用 `zotero_read_pdf_pages` 按页码区间读取关键章节，配合 `zotero_get_page_layout` 定位图表/公式区域；需要时也可提取整篇全文 |
| 📝 **批注与笔记智能汇总** | 直接读取 Zotero 原生 PDF 高亮、下划线、批注评论与子笔记，支持 `zotero_synthesize_annotations` 跨文献聚合读书笔记与高亮摘录 |
| 📚 **完整检索与引用导出** | 支持按关键词、高级条件、BetterBibTeX Citation Key、分类文件夹树与标签检索，支持导出 **BibTeX** 或通过 Zotero CSL 引擎格式化参考文献 |
| ✍️ **支持 Zotero 10+ 本地写入** | 授权后可直接在对话中按 DOI / URL / ISBN / PMID / BibTeX / 本地文件新增文献、管理分类与标签、创建笔记和 PDF 批注 |
| 📦 **开箱即用，零硬编码路径** | 采用 `uv` + `pyproject.toml` + `uv.lock` 托管 Python 环境（锁定 `3.10–3.13` 以确保 PyMuPDF 等二进制轮子开箱稳定），克隆后无需手动全局安装任何命令行工具 |
| 🛡️ **防代理拦截回环地址** | 内置 `NO_PROXY` / `no_proxy` 规则（`localhost,127.0.0.1,::1`），避免本机全局 HTTP 代理拦截导致本地 Zotero API 报错 |
| 🔗 **与 Scientific Literature 插件联动** | 可通过 `zotero_get_attachment_path` 获取本地 PDF 路径，无缝配合 Antigravity 的 `Scientific Literature` 插件做引文核查（`citation-checker`）与结构化数据抽取 |

---

## 🏗️ 工作原理

```mermaid
flowchart LR
    A["Antigravity Agent + zotero Skill"] <-->|"MCP (stdio) via uv"| B["zotero-mcp-server[pdf]"]
    B -->|"只读直连（快速/离线可用）"| C["本地 Zotero SQLite & storage/"]
    B <-->|"实时读取与 Zotero 10+ 授权写入 (NO_PROXY)"| D["Zotero Desktop Local API (localhost:23119)"]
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

默认配置下即可进行所有**只读检索、PDF 读取与引用导出**。如果你希望让 Antigravity 也能向本地 Zotero 10+ 文库**新增文献、创建笔记、添加标签或整理分类**，任选以下一种方式授权：

### 方式 A：在对话中直接让助手触发授权

保持 Zotero 桌面端处于运行状态，对 Antigravity 说：

> “帮我授权 Zotero 本地写入权限。”

助手会调用 `zotero_authorize_local_writes`，此时切换到 Zotero 窗口并在弹窗中点击 **Always Allow** 即可保存可复用的本地 API Key。

### 方式 B：命令行一次授权

```bash
uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp authorize-local
```

> [!TIP]
> 若今后需要撤销本地写入权限，可运行 `uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp authorize-local --revoke`，或在 Zotero **设置 → 高级** 中清除已授权的写入应用。

---

## 💬 对话使用示例

- *“列出我 Zotero 文库里最近添加的 10 篇文献。”*
- *“查看我 Zotero 里的分类文件夹，汇总某个分类下的所有论文并导出 BibTeX。”*
- *“先读取这篇论文的 PDF 大纲，再帮我精读实验设计和方法部分，并结合我之前做的划线批注做个总结。”*
- *“把这篇论文（DOI: `10.xxxx/xxxxx`）添加到我的 Zotero 指定分类中，并附带生成一条中文阅读笔记。”*

---

## 🧰 内置 MCP 工具一览

本插件默认启用核心工具集与 `libraries`、`pdf-geometry` 工具组（共 **35** 个工具，不拉取沉重的本地向量模型依赖）：

| 类别 | 包含工具 | 说明 |
| :--- | :--- | :--- |
| **检索与浏览** | `zotero_get_recent`、`zotero_search_items`、`zotero_advanced_search`、`zotero_search_by_citation_key`、`zotero_get_collections`、`zotero_search_collections`、`zotero_get_collection_items`、`zotero_get_tags` | 近期文献、关键词/高级字段/BetterBibTeX 引用键检索、分类树与标签浏览 |
| **元数据与引用** | `zotero_get_item_metadata`、`zotero_get_item_children`、`zotero_get_attachment_path`、`zotero_export_bibliography` | 详细信息（Markdown / BibTeX）、子附件路径、CSL 参考文献格式化导出 |
| **PDF 精读与排版** | `zotero_get_pdf_outline`、`zotero_read_pdf_pages`、`zotero_get_page_layout`、`zotero_get_item_fulltext` | PDF 目录大纲、按页码区间读取、图表/公式区域坐标探测、全文提取 |
| **批注与笔记** | `zotero_get_annotations`、`zotero_get_notes`、`zotero_synthesize_annotations` | 读取 PDF 高亮/下划线/评论与笔记，跨条目聚合批注摘要 |
| **写入与文库整理** | `zotero_add_item`、`zotero_attach_file`、`zotero_update_item`、`zotero_delete_item`、`zotero_manage_note`、`zotero_create_annotation`、`zotero_update_annotation`、`zotero_delete_annotation`、`zotero_manage_collection`、`zotero_set_item_collections`、`zotero_set_item_parent`、`zotero_batch_update` | 按 DOI/URL/ISBN/PMID/BibTeX/本地文件入库，管理笔记、批注、标签与分类（需 Zotero 10+ 本地授权或 Web API） |
| **多文库与授权状态** | `zotero_list_libraries`、`zotero_switch_library`、`zotero_write_capabilities`、`zotero_authorize_local_writes` | 查看/切换个人与群组文库、检查读写模式并触发 Zotero 10+ 本地授权弹窗 |

---

## ⚙️ 可选进阶配置

### 升级 `zotero-mcp-server`

```bash
uv --directory ~/.gemini/config/plugins/zotero sync --upgrade
```

### 自定义工具集（`ZOTERO_MCP_TOOLSETS`）

默认 [mcp_config.json](mcp_config.json) 配置为 `"ZOTERO_MCP_TOOLSETS": "libraries,pdf-geometry"`，如需开启去重（`duplicates`）、关联条目（`relations`）、RSS 订阅（`feeds`）或 OpenAlex 拓展探索（`discovery`），可直接在 `mcp_config.json` 的 `env` 中追加：

```json
"ZOTERO_MCP_TOOLSETS": "libraries,pdf-geometry,duplicates,relations"
```

### 开启语义向量检索（可选）

如果希望使用 `zotero_semantic_search`，可将 `pyproject.toml` 中的依赖改为 `"zotero-mcp-server[pdf,semantic]>=0.17.5"`，重新 `uv sync`，并在 `ZOTERO_MCP_TOOLSETS` 中加入 `semantic,search-admin` 后执行：

```bash
uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp update-db
```

---

## 🙏 致谢

本插件的底层 MCP 服务由优秀的开源项目 [`54yyyu/zotero-mcp`](https://github.com/54yyyu/zotero-mcp)（[`zotero-mcp-server`](https://pypi.org/project/zotero-mcp-server/)）强力驱动。

---

## 🌐 English Summary

**Zotero for Antigravity** packages [`zotero-mcp-server[pdf]`](https://pypi.org/project/zotero-mcp-server/) as a zero-config, portable Antigravity plugin managed by `uv`:

- **Zero-Key Local Access (`ZOTERO_LOCAL=true`)**: Connects directly to your local Zotero 7 / 10+ SQLite database and Local API (`http://localhost:23119`), with built-in `NO_PROXY` rules so local HTTP proxies never block loopback calls.
- **35 Ready-to-Use MCP Tools + Guided Skill**: Search papers, browse collections and tags, inspect PDF outlines (`zotero_get_pdf_outline`) and targeted page ranges (`zotero_read_pdf_pages`), detect page figures/tables/equations (`zotero_get_page_layout`), synthesize annotations and notes (`zotero_synthesize_annotations`), and export BibTeX/CSL citations.
- **Optional Local Writes on Zotero 10+**: Authorize writes locally without cloud API keys via `zotero_authorize_local_writes` or `uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp authorize-local`.
- **Quick Install**:
  ```bash
  git clone https://github.com/Waterfa258/antigravity-zotero.git ~/.gemini/config/plugins/zotero
  uv --directory ~/.gemini/config/plugins/zotero sync
  ```
