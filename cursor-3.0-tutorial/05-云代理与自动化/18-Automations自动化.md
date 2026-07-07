# 18 - Automations 自动化

## 18.1 Automations 是什么？

**Cursor Automations** 是 **事件驱动的常驻 Agent**：当某事发生时（GitHub PR、Slack 消息等），自动启动 Cloud Agent 执行任务。

适合：重复性、规则明确的工程流程。

---

## 18.2 入口（3.5+）

- **Agents Window** → Automations 标签
- 或本地 Agent 中用 `/automate` 创建

---

## 18.3 /automate（3.8+）

在 Agent 输入框：
```
/automate 当 GitHub Actions 在 PR 上失败时，自动分析日志并推送修复 commit
```

Cursor 配置：
- **Triggers**（触发器）
- **Instructions**（指令）
- **Tools**（MCP、PR、computer use 等）

---

## 18.4 触发器类型

### GitHub
| 触发 | 说明 |
|------|------|
| PR opened / updated | PR 开或更新 |
| Issue comment | Issue 评论 |
| PR review comment | PR diff 行内评论 |
| PR review submitted | 提交 review |
| Review thread updated | 线程 resolve/unresolve |
| Workflow run completed | Actions 跑完 |

### Slack
- **Emoji 反应** 触发指定 Automation
- @Cursor 提及

### 其他
- 定时 schedule
- 无 repo Automation（监控外部工具，3.5+）

---

## 18.5 Computer Use（3.8+）

Automation 触发的 Cloud Agent 可使用 **computer use**：
- 操作虚拟桌面
- 生成 **demo 视频、截图** 作为工作产物

默认开启，指令里写「请包含 demo」即可。

---

## 18.6 多仓库 Automation（3.5+）

单个 Automation 可跨 **多个 codebase**：
- 改 API repo + 前端 repo + 跑集成测试

---

## 18.7 Marketplace 模板

官方提供模板，例如：
- Triaging failed GitHub Actions
- Auto-fix PR review comments
- Slack digest
- Customer health 监控

---

## 18.8 管理 Tips

- 可 **保存未完成** 的 Automation（配 MCP auth 时，3.8+）
- 默认 **自动开 PR**（3.8+）
- 可在 UI **删除 memory files** 或 prompt Agent 清理过时 memory
- 新建 Automation 前 7 天 agent runs **50% off**（3.5 促销）

---

## 18.9 示例 Automation

**名称**：Fix CI on Failure

**Trigger**：Workflow run completed (failure) on PR

**Instructions**：
```
1. 读取 failed workflow 日志
2. 定位根因，修改代码
3. push 到同一分支
4. 若 3 次仍失败，在 PR comment 说明并 @ 人类
5. 附 demo screenshot
```

---

## 下一步

→ [19 - Bugbot 代码审查](./19-Bugbot代码审查.md)
