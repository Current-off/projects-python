# 第 16 章：MCP 与 Plugins — 学习笔记

> 状态：✅ 已完成（2026-07-07）| 复习：[00-复习速查卡](./00-复习速查卡.md)

## 一句话

**MCP = 让 Agent 连接外部工具**（Notion、语雀、GitHub、数据库…），而不只读本地代码。

---

## MCP vs 其他上下文

| 方式 | 能访问什么 |
|------|-----------|
| `@file` / `@codebase` | 本地项目文件 |
| `@web` / Browser | 公开网页 |
| **MCP** | **已授权的外部服务**（Notion、语雀、Linear、GitHub…） |

---

## 架构（简化）

```
你 → Agent → MCP Server → 外部 API（Notion / 语雀 / GitHub / …）
                ↑
         Cursor Settings → MCP / Plugins 配置
```

---

## 配置方式

| 方式 | 位置 |
|------|------|
| 全局 | Cursor Settings → **MCP** → Add Server |
| 项目级 | `.cursor/mcp.json`（团队可提交模板，密钥用 env） |
| **Plugins** | Settings → **Customize / Plugins** → 一键安装（含 MCP + Skills） |

---

## MCP 操作流程（核心）

Agent 调用 MCP 的标准步骤：

```
1. 发现工具   → Settings 里已启用的 MCP Server 暴露 tools 列表
2. 读 schema  → Agent 必须先读工具描述（参数、必填项）
3. 调用工具   → CallMcpTool(server, toolName, arguments)
4. 处理结果   → 文本 / 结构化内容返回给 Agent，再组织回答
```

| 步骤 | 你要知道的 |
|------|-----------|
| 触发方式 | 自然语言即可，如「搜语雀里 Cursor 相关文档」 |
| 授权 | 未登录的 Plugin 需先 **Connect / Authenticate** |
| 安全 | **MCP Tools Protection** 开启 → 调用前弹确认 |
| 失败重试 | 鉴权失败 → `mcp_auth` 重新登录后再调 |

---

## mcp.json 配置格式（了解）

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${env:GITHUB_TOKEN}"
      }
    }
  }
}
```

**要点**：密钥用环境变量，勿提交真实 token。

---

## Plugins = MCP + Skills + Rules 打包

| 组件 | 作用 |
|------|------|
| MCP Server | 连外部 API |
| Skills | 教 Agent 按步骤做事（如 `search`、`create-task`） |
| Rules | 插件附带的规范（可选） |

安装 Plugin 后，Agent 在相关任务时会 **自动加载** 对应 Skill。

---

## 你已安装的 Plugins（本机）

| Plugin | 用途 | 状态 |
|--------|------|------|
| **Notion** | 搜文档、建任务、写页面 | 需登录授权 |
| **语雀 (yuque)** | 读/搜语雀文档 | 需配置 token |
| **Linear** | 工单管理 | 需登录授权 |
| **Slack** | 发消息 | 需登录授权 |
| **Figma** | 读设计稿 | 需登录授权 |
| **Railway** | 部署/基础设施 | 需登录授权 |
| **Datadog** | 监控指标 | 需登录授权 |
| **cursor-app-control** | Cursor 内置控制 | 通常可用 |

---

## MCP vs Rules vs Skills

| | Rules | Skills | MCP |
|--|-------|--------|-----|
| 管什么 | 规范（怎么写代码） | 流程（怎么做某事） | 数据（连外部系统） |
| 文件 | `.cursor/rules/` | `SKILL.md` | MCP Server 配置 |
| 例子 | 用 pytest、加 type hints | `/create-skill` 引导创建 | 查 Notion 数据库 |

---

## 安全要点

- **MCP Tools Protection** 建议开启（Agents 设置里）→ 调用 MCP 前需确认
- **勿在 mcp.json 提交真实 token**，用环境变量
- Enterprise 可限制第三方 Plugin
- Run Mode 勿用 Run Everything → 避免 Agent 无确认调用外部 API

---

## 已完成练习 ✅

- [x] 练习 1：理解 MCP 架构（Agent → Server → 外部 API）
- [x] 练习 2：了解 Plugins 与 MCP 的关系（一揽子安装）
- [x] 练习 3：掌握 Agent 调用 MCP 的四步流程（发现→读schema→调用→结果）
- [x] 练习 4：了解 mcp.json 配置格式与安全注意

---

## 按需继续练

- [ ] Settings → MCP，查看已安装 Server 列表
- [ ] 未授权的 Plugin 点 **Connect / Authenticate**
- [ ] 语雀授权后：Agent 问「搜语雀里和 Cursor 相关的笔记」
- [ ] 看项目 `.cursor/mcp.json` 是否有团队模板

---

## 下一步

→ [17-第17章-Cloud-Agents](./17-第17章-Cloud-Agents.md)
