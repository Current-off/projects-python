# 17 - Cloud Agents 云代理

## 17.1 Cloud Agent 是什么？

**Cloud Agent** 在 Cursor **云端虚拟机** 中运行，拥有完整 dev 环境，可：

- 关笔记本继续跑
- 并行多个 Cloud Agent
- 生成 demo、截图、日志供审查
- 完成后开 PR

入口：**Agents Window**（3.0 起不在传统 Editor）。

---

## 17.2 Local ↔ Cloud Handoff

| 方向 | 场景 |
|------|------|
| Local → Cloud | 任务太长， offload 到云端 |
| Cloud → Local | 拉回本机调试、断点 |

3.7 显著改善了 handoff 可靠性。

---

## 17.3 云环境配置（3.7+）

### 自动 setup
- Cursor 可在 **10 分钟内** 帮你在云端配好 dev 环境
- 共享终端可 **观看** Agent 装依赖过程

### environment.json
提交 `.cursor/environment.json` 到 repo，团队共享环境快照：

```json
{
  "snapshot": "node-20-python-3.11",
  "install": "npm ci && pip install -r requirements.txt",
  "start": "npm run dev"
}
```

后续 Cloud Agent **冷启动更快**，且能跑你的软件做验证。

### Dockerfile（3.4+ Cloud Agent Environments）
- 用 Dockerfile 定义运行时
- 支持 build secrets、缓存加速

---

## 17.4 /in-cloud（3.7+）

在本地 Agent 会话中：
```
/in-cloud 调查 issue #456 的根因并提 PR
```

- 子 Agent 在 **独立 VM + 分支** 运行
- **不阻塞** 本地工作区
- 父 Agent 可继续本地或云端工作

---

## 17.5 /babysit（3.7+）

```
/babysit
```
或点击 PR 上的 **quick-action pill**

Cloud Agent **远程迭代 PR**：
- 修 CI 失败
- 回应 review comment
- 直到 PR 可合并

本地会话不被占用。

---

## 17.6 从外部触发 Cloud Agent

| 来源 | 方式 |
|------|------|
| cursor.com/agents | Web 界面 |
| GitHub | @Cursor、PR comment |
| Slack | @Cursor、emoji 触发 Automation |
| Linear | 指派给 Cursor |
| Jira | @Cursor |
| Microsoft Teams | @Cursor |
| iOS App | 选 repo 启动（3.9+） |

所有会话汇总到 **Agents Window**。

---

## 17.7 Long-Running Agents（2.5+）

Research Preview：可 **运行数小时** 的自主 Agent：
- 建分支、跑 CI、迭代 review
- 适合大型 migration

---

## 17.8 Composer 2 与 Cloud

Cloud 执行默认使用 **Composer 2 / 2.5**（Cursor 自研模型），官方称 cloud 场景有 **更高 usage limits**。

---

## 17.9 安全与合规

- Cloud VM **环境级权限隔离**
- **Audit logs** 记录 Agent 操作
- Enterprise：**Network Access Controls**
- Team Admin 管理 **cloud agent secrets**

---

## 17.10 实战流程

1. Agents Window → New **Cloud Agent**
2. 选 repo、分支、模型
3. 任务：「实现 dark mode 并录屏 demo」
4. 等待 push 通知 / Live Activity（iOS）
5. 审查 diff + screenshot → merge PR

---

## 下一步

→ [18 - Automations 自动化](./18-Automations自动化.md)
