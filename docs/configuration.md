# 配置指南：本地 / 混合 / 云端与语义检索

本插件默认采用 **纯本地零配置模式（`ZOTERO_LOCAL=true`）**，通过本机 SQLite 与 Zotero Local API 运行。如果你的设备环境需要跨设备云端访问、WebDAV 附件同步，或希望开启语义向量检索，可参考以下配置。

---

## 1. 运行模式对照

| 模式 | 适用场景 | 核心环境变量 | 特点 |
| :--- | :--- | :--- | :--- |
| **纯本地模式（默认）** | 本机安装了 Zotero 7 / 10+ 桌面端 | `ZOTERO_LOCAL=true` | 读操作无需任何密钥；Zotero 10+ 授权后可本地直接写入 |
| **混合模式（Hybrid）** | 本地读库 + 云端写入，或附件存放在 WebDAV | `ZOTERO_LOCAL=true` + `ZOTERO_API_KEY` + `ZOTERO_LIBRARY_ID` | 本地极速读取 `zotero.sqlite`，写入通过 Zotero Web API 同步 |
| **纯云端模式（Web API）** | 无桌面端的服务器/远程容器环境 | `ZOTERO_LOCAL=false` + `ZOTERO_API_KEY` + `ZOTERO_LIBRARY_ID` | 所有读写均走 Zotero 云端 API |

---

## 2. 混合模式与 WebDAV 配置示例

1. 前往 [Zotero API Keys](https://www.zotero.org/settings/keys) 创建具有读写权限的 API Key，并记录你的 **User ID**（或 Group ID）。
2. 修改 `~/.gemini/config/plugins/zotero/mcp_config.json` 中的 `env`：

```json
{
  "mcpServers": {
    "zotero_mcp": {
      "command": "uv",
      "args": [
        "--quiet",
        "--directory",
        "${PLUGIN_ROOT}",
        "run",
        "zotero-mcp",
        "serve"
      ],
      "env": {
        "ZOTERO_LOCAL": "true",
        "ZOTERO_LIBRARY_TYPE": "user",
        "ZOTERO_LIBRARY_ID": "YOUR_ZOTERO_USER_ID",
        "ZOTERO_API_KEY": "YOUR_ZOTERO_API_KEY",
        "ZOTERO_MCP_TOOLSETS": "libraries,pdf-geometry,scite,discovery,duplicates,relations",
        "NO_PROXY": "localhost,127.0.0.1,::1",
        "no_proxy": "localhost,127.0.0.1,::1"
      }
    }
  }
}
```

> [!CAUTION]
> 如果你准备将自己的插件目录推送到 Git 仓库，**切勿**把真实 `ZOTERO_API_KEY` 或 WebDAV 密码提交到 `mcp_config.json`！请改用本机 `~/.config/zotero-mcp/config.json` 的 `client_env` 字段保存密钥，或保持 `.env` 不入库。

### 若附件存储在 WebDAV

如果 PDF 附件未缓存在本地 `storage/`，而保存在坚果云 / Nextcloud 等 WebDAV 服务中，可在本地 `~/.config/zotero-mcp/config.json`（或环境变量）中补充：

- `ZOTERO_WEBDAV_URL`: WebDAV 根目录 URL（例如 `https://dav.jianguoyun.com/dav/zotero/`）
- `ZOTERO_WEBDAV_USERNAME`: WebDAV 用户名
- `ZOTERO_WEBDAV_PASSWORD`: WebDAV 应用专用密码

---

## 3. 开启语义向量检索（`[semantic]` 可选扩展）

如果你希望通过自然语言概念/研究思路检索整个 Zotero 全文库（而不只是关键词匹配），可按以下步骤开启 `zotero_semantic_search`：

1. 安装包含 `[semantic]` 扩展的依赖（会拉取 ChromaDB 与嵌入模型支持）：
   ```bash
   uv --directory ~/.gemini/config/plugins/zotero sync --extra semantic
   ```
2. 在 `mcp_config.json` 的 `ZOTERO_MCP_TOOLSETS` 中追加 `semantic,search-admin`：
   ```json
   "ZOTERO_MCP_TOOLSETS": "libraries,pdf-geometry,scite,discovery,duplicates,relations,semantic,search-admin"
   ```
3. 初始化语义索引配置并构建本地向量库（可选本地默认模型、Ollama、Gemini 或 OpenAI Embedding）：
   ```bash
   uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp setup --semantic-config-only
   uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp update-db
   ```

*(如需将向量索引目录隔离到 Antigravity 插件数据目录，可在 `~/.config/zotero-mcp/config.json` 的 `semantic_search.persist_directory` 中指定路径。)*

---

## 4. 工具集裁剪（`ZOTERO_MCP_TOOLSETS`）

默认开启 **6 个研究工具组**（连同核心工具共 **45** 个工具）：
- `libraries`：多文库列举与切换（个人库 / 群组库）
- `pdf-geometry`：`zotero_get_pdf_outline` 与 `zotero_get_page_layout`（配合多模态图片裁剪）
- `scite`：撤稿检测与 Supporting / Contrasting / Mentioning 引文质量分析
- `discovery`：基于 OpenAlex 的文献覆盖度评估与引文网络拓展
- `duplicates`：重复文献查找与安全确认合并
- `relations`：文献之间的关联条目维护

如果希望精简上下文占用，可随时调整 `ZOTERO_MCP_TOOLSETS`（支持逗号分隔与 `-` 排除语法）：
- 仅保留核心读写 + PDF 几何 + 多文库：`libraries,pdf-geometry`
- 全量（含 `feeds` 订阅）：`all`
- 仅核心工具：`none`

---

## 5. 常见问题排查

1. **提示 `Direct IP access is not allowed` 或连接 `localhost:23119` 失败**
   - 确认 Zotero 桌面端已打开，且 **设置 → 高级 → 允许此计算机上的其他应用程序与 Zotero 通信** 已勾选。
   - 保持 `mcp_config.json` 中的 `NO_PROXY` / `no_proxy` 设置为 `localhost,127.0.0.1,::1`。
2. **Zotero 10+ 提示无写入权限**
   - 运行 `uv --directory ~/.gemini/config/plugins/zotero run zotero-mcp authorize-local` 或让助手调用 `zotero_authorize_local_writes`，在 Zotero 弹窗中选择 **Always Allow**。
3. **中文独立 PDF 检索不到**
   - 直接拖入 Zotero 的中文 PDF 若未创建父条目，在 Zotero 中属于独立 `attachment`。可用 `zotero_get_collection_items` 查看对应分类，或使用 `zotero-library-curation` Skill 读取首页信息并为其补全父条目元数据。
