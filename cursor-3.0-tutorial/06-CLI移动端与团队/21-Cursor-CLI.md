# 21 - Cursor CLI 命令行

## 21.1 为什么用 CLI？

**Cursor CLI** 让你在 **终端** 里使用 Agent，适合：

- SSH 远程服务器开发
- CI/CD 脚本集成
- 不想开 GUI 的快速任务
- 与 tmux/screen 长期会话

---

## 21.2 安装

```bash
# macOS / Linux
curl https://cursor.com/install -fsS | bash

# 验证
cursor --version
agent --help   # 部分版本 agent 为独立命令
```

Windows：参考官方文档或使用 WSL。

---

## 21.3 基本用法

```bash
# 在当前目录启动 Agent 交互
cursor agent

# 非交互单次任务
cursor agent -p "列出所有 TODO 注释并汇总"

# 打开项目
cursor /path/to/project
```

具体 flag 以 `cursor agent --help` 为准。

---

## 21.4 CLI 斜杠命令

| 命令 | 说明 |
|------|------|
| `/debug` | 运行时诊断 |
| `/btw` | 旁路问题，不打断主任务 |
| `/config` | TUI 内配置面板 |
| `/plan` | Plan 模式菜单（2.5+） |

---

## 21.5 CLI 特性

- **Mermaid ASCII** 图在终端渲染（2.5+）
- **Custom status bar**（skill `statusline`）
- **Plan mode** 持久菜单
- `Ctrl+O` 切换 plan 可见性
- Team MCP 同样可用于 CLI（3.9+）

---

## 21.6 Cursor SDK（2026）

面向集成方，`@cursor/sdk`（TS）/ `cursor-sdk`（Python）：

- `Agent.create()` / `Agent.prompt()`
- 自定义 tools（`local.customTools`）
- Auto-review 分类器
- 自定义 metadata store（SQLite / JSONL）

适合：自建 bot、内部平台嵌入 Cursor Agent。

---

## 21.7 与 IDE 的关系

| 能力 | IDE | CLI |
|------|-----|-----|
| Tab 补全 | ✅ | ❌ |
| Design Mode | ✅ | ❌ |
| Agent | ✅ | ✅ |
| MCP | ✅ | ✅ |
| Cloud handoff | ✅ | 有限 |

---

## 21.8 实战

```bash
cd my-repo
cursor agent
> 运行 pytest，失败则修复直到全绿
```

---

## 下一步

→ [22 - 移动端与 Remote Control](./22-移动端与Remote-Control.md)
