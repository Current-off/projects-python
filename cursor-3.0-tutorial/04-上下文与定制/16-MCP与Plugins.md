# 16 - MCP 与 Plugins

## 16.1 MCP 是什么？

**MCP（Model Context Protocol）** 是连接 AI 与外部工具的开放协议。Cursor 原生支持 MCP，Agent 可：

- 查 Postgres 数据库
- 在 GitHub 开 PR、读 Issue
- 读 Sentry 报错、Linear 工单
- 操作 Figma、Stripe、AWS 等

---

## 16.2 配置 MCP Server

### 路径
`Cursor Settings` → **MCP** → Add Server

### 配置示例（JSON）
```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "ghp_xxx"
      }
    }
  }
}
```

也可在项目 `.cursor/mcp.json` 配置（团队可提交模板，密钥用 env）。

---

## 16.3 常用 MCP Server

| Server | 用途 |
|--------|------|
| GitHub | PR、Issue、Actions |
| PostgreSQL | 执行 SQL 查询 |
| Linear / Jira | 工单管理 |
| Sentry | 错误监控 |
| Slack | 发消息 |
| Figma | 读设计稿 |
| Notion | 文档/数据库 |
| Datadog | 监控指标 |

Marketplace 和 Plugin 常 **捆绑 MCP**。

---

## 16.4 Plugins 与 Marketplace

### Plugins 系统（2.5+）
- 扩展 Cursor 能力的一揽子包
- 通常含：MCP + Skills + Subagents + Rules
- 启动伙伴：Amplitude、AWS、Figma、Linear、Stripe 等

### 安装
1. `Cursor Settings` → **Customize** / **Plugins**
2. 浏览 Marketplace 或 Team Marketplace
3. 一键安装

### Team Marketplace（3.9+）
- 从 GitLab / BitBucket / Azure DevOps **导入插件仓库**
- 管理员配置 **Team MCP**，成员一键安装，无需自行配 server
- 按 **Organization Group** 限制访问

---

## 16.5 MCP Apps 结构化内容（3.0+）

MCP 工具返回值支持 **structured content**，Agent 可渲染更丰富的 UI（表格、图表等），而不只是纯文本。

---

## 16.6 安全与权限

- MCP 调用受 **Run Mode / Auto-review** 约束
- Enterprise 可 **默认关闭第三方 Plugin 导入**
- Team Admin 统一管理 **Team Secrets**（3.0+）
- 勿在 MCP config 提交真实 token

---

## 16.7 自定义 MCP

可自行编写 MCP Server（Node/Python），暴露 `tools` 给 Agent。

社区资源：[modelcontextprotocol.io](https://modelcontextprotocol.io)

---

## 16.8 Plugin Canvases（3.9+）

插件可带 **预置 Canvas**：
- Hex Canvas — 数据可视化
- Atlassian Canvas — Issue/文档实时视图

---

## 16.9 实战：接入 GitHub MCP

1. 创建 GitHub PAT（repo 权限）
2. MCP 设置添加 github server
3. Agent：「列出我 open 的 PR 并总结每个的 CI 状态」
4. Agent 调用 MCP 工具返回结果

---

## 下一步

→ [17 - Cloud Agents 云代理](../05-云代理与自动化/17-Cloud-Agents云代理.md)
