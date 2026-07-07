# 09 - Agents Window（Cursor 3.0 核心）

## 9.1 为什么需要 Agents Window？

Cursor 3.0（2026年4月2日）是 **自 1.0 以来最大的一次界面变革**：

> 从「以文件为中心」→「以 Agent 为中心」

**Agents Window** 是新的 **代理指挥中心**，统一管理：
- 本地 Agent
- Cloud Agent（云端）
- Git Worktree 中的 Agent
- Remote SSH 上的 Agent
- 从 Slack、GitHub、Linear、Jira、Teams 触发的 Agent

---

## 9.2 如何打开

```
Ctrl+Shift+P（Mac: Cmd+Shift+P）
→ 输入 "Agents Window"
→ 回车
```

可同时打开 **传统 IDE + Agents Window**。

---

## 9.3 界面结构

```
┌─────────────────────────────────────────────────────────────┐
│ Agents Window                                               │
├──────────────┬──────────────────────────────────────────────┤
│              │  [Tab: Agent A] [Tab: Agent B] [Tab: Agent C] │
│  Agent 列表   │                                              │
│              │  ┌─────────────────────────────────────────┐ │
│  🟢 本地-1   │  │ 对话 / Plan / Diff / 终端 / 浏览器预览    │ │
│  ☁️  Cloud-2 │  │                                         │ │
│  🌿 worktree │  │                                         │ │
│  📱 Mobile   │  └─────────────────────────────────────────┘ │
│              │                                              │
│  + 新建 Agent │  [输入框 + 斜杠命令 + 模型选择]              │
└──────────────┴──────────────────────────────────────────────┘
```

---

## 9.4 核心能力

### 9.4.1 并行多 Agent
- 不同 Agent 可同时跑 **不同仓库、不同分支、不同环境**
- 3.0 之前编辑器内难以原生并行，3.0 成为一等公民

### 9.4.2 统一视图
- 手机、Web、Slack 发起的 Cloud Agent 也出现在同一列表
- Cloud Agent 会生成 **demo、截图** 供审查

### 9.4.3 Local ↔ Cloud Handoff（3.7+）
- **本地 → 云**：笔记本合上，Agent 继续跑
- **云 → 本地**：拉回本机调试、跑测试
- 会话状态尽量保持连续

### 9.4.4 Tiled Layout（3.1+）
- 分屏平铺多个 Agent 视图
- 拖拽 Agent 到不同 tile
- 布局跨会话保持

---

## 9.5 Cloud Agents 迁移说明（重要）

**3.0 变更**：
- Cloud Agents **从传统 Editor 移除**
- 必须在 **Agents Window** 中创建和管理
- 若你习惯在编辑器里点 Cloud Agent，需适应新入口

---

## 9.6 新建 Agent 的步骤

1. 打开 Agents Window
2. 点击 **+ New Agent** 或输入框直接描述任务
3. 选择：
   - **Local** / **Cloud** / **SSH**
   - 模型（Composer 2.5、Claude 等）
   - 仓库与分支（Cloud 可选分支，3.1+）
4. 发送任务，观察 Plan → 执行 → Diff

---

## 9.7 Automations 入口（3.5+）

**Automations**（自动化 Agent）也整合进 Agents Window：
- 常驻、事件触发
- 支持多仓库 Automation
- 无仓库 Automation（监控 Slack、分析等）

见 [18 - Automations](../05-云代理与自动化/18-Automations自动化.md)。

---

## 9.8 Full-Screen Tabs（3.4+）

- Agent 对话可 **全屏 Tab** 专注工作
- 浮动 prompt bar
- Compact 响应模式：减少 tool call 细节干扰

---

## 9.9 状态栏与监控

- 长时间任务在状态栏显示进度
- Agent 更好地监控 long-running jobs（3.0 改进）
- **Scroll to bottom** 按钮（内容溢出时）

---

## 9.10 从 2.x 迁移 Checklist

- [ ] 找到 Agents Window 新入口
- [ ] Cloud Agent 改从这里启动
- [ ] Worktree / Best-of-N 改用 `/worktree`、`/best-of-n` 命令
- [ ] 尝试 Agent Tabs 并排查看
- [ ] 体验 Local ↔ Cloud handoff

---

## 9.11 实战练习

1. 打开 Agents Window
2. 新建 **Local Agent**：「列出项目根目录所有 .md 文件并统计行数」
3. 再新建一个 Agent Tab，任务：「检查 package.json / requirements.txt 依赖是否过时」
4. 并排观察两个 Agent 并行工作

---

## 下一步

→ [10 - Design Mode 设计模式](./10-Design-Mode.md)
