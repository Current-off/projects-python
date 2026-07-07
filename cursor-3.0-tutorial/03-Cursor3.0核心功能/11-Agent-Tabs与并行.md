# 11 - Agent Tabs 与并行执行

## 11.1 Agent Tabs

**Agent Tabs**（3.0）让你像浏览器标签一样 **同时打开多个 Agent 对话**：

- **并排（side-by-side）** 或 **网格（grid）** 布局
- 在 Agents Window **或** 传统 Editor 中均可用
- Tab 栏在最大化 Chat 时可占满宽度（3.0 改进）

### 使用场景
- Agent A 跑重构，Agent B 写文档，Agent C 修 CI
- 对比同一任务在不同模型下的输出（配合 `/best-of-n`）

---

## 11.2 并行执行架构

Cursor 3.x 的并行能力分层：

```
/multitask      → 单 Agent 内并行多个 Subagent
/worktree       → 隔离 git 工作区，避免冲突
/best-of-n      → 多模型并行，比较结果
/in-cloud       → 云端 VM 并行，不占本机
Build in Parallel → Plan 步骤并行构建
```

---

## 11.3 /multitask（3.2+）

**作用**：Cursor 将大任务 **自动分解** 为独立子任务，**异步 Subagent 并行**执行（非队列串行）。

### 适用
- 跨模块重构
- 并行修多个测试文件
- 同时更新文档 + 代码

### 使用
在 Agent 输入框输入：
```
/multitask 将 utils 目录下所有 print 改为 logging，并更新对应测试
```

### 高级控制（3.3+）
可配置 Explore subagent：max depth、concurrency、cost ceiling。

---

## 11.4 /worktree（3.0+）

**作用**：创建 **独立 git worktree**，Agent 改动与主工作区 **完全隔离**。

### 为什么需要？
- 主分支保持干净
- 多个 Agent 同时改同一 repo 不冲突
- 实验性改动可随时丢弃 worktree

### 使用
```
/worktree 实现实验性的新 auth 方案，不要影响当前分支
```

### 注意
- 3.0 **废弃** 了 Editor 里旧的 worktree 选择 UI
- 统一用 `/worktree` 命令
- 与 `/multitask`、`/best-of-n` 共享 worktree 池（3.2+）

---

## 11.5 /best-of-n（3.0+）

**作用**：**同一任务** 在 **多个模型** 上 **并行** 运行，各用独立 worktree，最后 **对比结果** 选最佳。

### 使用
```
/best-of-n 用三种方式实现缓存层，比较代码质量和性能
```

### 适用
- 架构选型
- 不确定哪个模型更适合你的代码库
- 重要功能要多方案对比

---

## 11.6 Multi-Root Workspaces（3.2+）

单个 Agent 会话可绑定 **多个文件夹**（多 repo）：
- 前端 + 后端 + 共享库 **一次改完**
- 跨仓库 refactor
- 配置持久化，重开项目仍有效

---

## 11.7 Tiled Layout（3.1+）

- 将 Agents Window **分屏平铺**
- 拖拽 Agent 到不同 pane
- 与 Agent Tabs 配合：一屏监控 4 个 Agent

---

## 11.8 并行最佳实践

| 建议 | 原因 |
|------|------|
| 独立任务才并行 | 有依赖的步骤应串行 |
| 大改用 worktree | 避免污染 main |
| 设 cost ceiling | `/multitask` 可能消耗多倍 token |
| 合并前人工审查 | 并行产出需统一 code review |
| Cloud 跑长任务 | `/in-cloud` 解放本机 |

---

## 11.9 实战：并行修复 3 个 Bug

1. Agents Window 开 3 个 Agent Tab
2. 每个 Tab 粘贴一个 Bug 描述 + `@file`
3. 或单 Tab `/multitask 并行修复 issues #101 #102 #103`
4. 分别在 diff 中审查后 merge

---

## 下一步

→ [12 - 斜杠命令大全](./12-斜杠命令大全.md)
