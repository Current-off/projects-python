# 第 17 章：Cloud Agents 云代理 — 学习笔记

> 状态：🔶 进行中 | 复习：[00-复习速查卡](./00-复习速查卡.md)

## 一句话

**Cloud Agent** 在 Cursor **云端虚拟机** 跑任务——关笔记本也能继续，适合长任务、开 PR、跑 CI。

---

## Local vs Cloud

| | Local Agent | Cloud Agent |
|--|-------------|-------------|
| 运行位置 | 你本机 | Cursor 云端 VM |
| 关电脑 | 任务中断 | **继续跑** |
| 适合 | 日常改代码、调试 | 长任务、migration、盯 PR |
| 入口 | 右侧面板 / Agents Window | Agents Window → **Run on: Cloud** |

---

## 架构（简化）

```
你 → Agents Window → Cloud Agent（云端 VM）
                         ↓
                    git 分支 + 装依赖 + 跑测试
                         ↓
                    push 分支 / 开 PR / 截图 demo
```

---

## Local ↔ Cloud Handoff

| 方向 | 场景 |
|------|------|
| Local → Cloud | 任务太长，offload 到云端 |
| Cloud → Local | 拉回本机调试、断点 |

在本地 Agent 会话输入 `/in-cloud` 可把子任务丢到云端 VM，**不阻塞**本地工作区。

---

## 启动方式

| 方式 | 操作 |
|------|------|
| Agents Window | `Ctrl+Shift+P` → Agents Window → **Run on → Cloud** |
| 斜杠命令 | 本地 Agent 里输入 `/in-cloud 任务描述` |
| 外部触发 | cursor.com/agents、GitHub @Cursor、Slack、Linear… |

---

## 常用斜杠命令（本章相关）

| 命令 | 干什么 | 练过？ |
|------|--------|--------|
| `/in-cloud` | 子 Agent 在云端 VM + 独立分支跑 | 了解 |
| `/babysit` | Cloud Agent 远程迭代 PR（修 CI、回 review） | 按需 |
| `/multitask` | 本地并行子任务（第 11 章已学） | ✅ |

---

## 云环境配置（了解）

### environment.json
提交 `.cursor/environment.json` 到 repo，团队共享环境快照：

```json
{
  "snapshot": "node-20-python-3.11",
  "install": "pip install -r requirements.txt",
  "start": "python -m pytest test_test.py -v"
}
```

**好处**：Cloud Agent 冷启动更快，能按你项目方式装依赖、跑测试。

### Dockerfile（进阶）
用 Dockerfile 定义运行时，支持 build secrets、缓存加速。

---

## 实战流程（标准 5 步）

1. Agents Window → New **Cloud Agent**
2. 选 repo、分支、模型
3. 写任务（含验收标准，如「pytest 全过并开 PR」）
4. 等待通知（push / Live Activity）
5. 审查 diff + 截图 → merge PR

---

## 从外部触发（了解）

| 来源 | 方式 |
|------|------|
| cursor.com/agents | Web 界面 |
| GitHub | @Cursor、PR comment |
| Slack / Linear / Jira | @Cursor 指派 |
| iOS App | 选 repo 启动 |

所有会话汇总到 **Agents Window**。

---

## 启用 Cloud 的前置条件

鼠标悬停 **Run on → Cloud** 时提示：

> Cloud agents work in secure, isolated VMs with a clone of your repo.  
> Connect your project and git provider to get started.

| 条件 | 你的状态 | 怎么做 |
|------|---------|--------|
| **git 仓库** | ❌ 未初始化 | `git init` + 首次 commit |
| **Git 提供商** | ❌ 未连接 | 推送到 GitHub，Cursor Settings 连接账号 |
| **Worktree** | 灰色 | 有 git 仓库后才可用 |

**结论**：Cloud 不是「切个开关就能用」，需要先把项目接上 Git。

- Cloud VM **环境级权限隔离**
- **Audit logs** 记录 Agent 操作
- Team Admin 管理 **cloud agent secrets**
- 长任务用 Cloud，敏感本地调试拉回 Local

---

## 动手练习

- [x] 练习 1：`Ctrl+Shift+P` → Agents Window，找到 **Cloud Agent** 入口（2026-07-07 学习）
- [x] 练习 2：了解 `/in-cloud` 与 New Cloud Agent 的区别（2026-07-07 学习）
- [ ] 练习 3（需 GitHub + git）：Cloud Agent 任务「给 test.py 加 docstring 并开 PR」
- [x] 练习 4：了解 `.cursor/environment.json` 格式（2026-07-07 学习）

---

## 实操记录（2026-07-07）

**练习 1 要点**（2026-07-07 实机确认）：

Agents Window 输入框下方有 **Run on** 下拉菜单：

| 选项 | 含义 |
|------|------|
| **This PC** | Local Agent（本机跑，默认） |
| **Cloud** | Cloud Agent（云端 VM 跑） |
| Worktree / New Worktree | 独立 git 工作树（需先有 git 仓库） |

切换 **Run on → Cloud** 再发任务 = 启动 Cloud Agent。底部提示「Configure MCPs in Cursor Settings」= 第 16 章学的 MCP 配置入口。

**练习 2 对比**：

| | New Cloud Agent | `/in-cloud` |
|--|-----------------|-------------|
| 入口 | Agents Window 点新建 | 本地 Agent 输入框 |
| 关系 | 独立云端会话 | 本地会话的**子任务** |
| 本机 | 完全在云端 | 父 Agent 可继续本地干活 |

**练习 4 示例**（本项目 Python）：

```json
{
  "snapshot": "python-3.13",
  "install": "pip install pytest",
  "start": "python -m pytest test_test.py -v"
}
```

放 `.cursor/environment.json`，Cloud Agent 冷启动更快、能自动跑 pytest 验收。

**练习 3 前置**（2026-07-07 实机确认）：悬停 Cloud 提示需 **Connect project + git provider**；Worktree 灰色因项目无 git。

---

## 与已学内容的关系

```
Plan 设计 → Agent 本地实现 → /in-cloud 长任务 offload
         → /multitask 并行 → /code-review 审查 → Cloud 开 PR
         → /babysit 盯 PR 直到可合并
```

---

## 下一步（按需）

→ 第 18 章 Automations（`/automate` 定时/触发自动化）
→ 或暂停，用 [00-复习速查卡](./00-复习速查卡.md) 巩固
