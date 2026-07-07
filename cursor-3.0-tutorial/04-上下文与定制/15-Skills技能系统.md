# 15 - Skills 技能系统

## 15.1 Skills 是什么？

**Skills** 是可复用的 **Agent 工作流说明书**，以 `SKILL.md` 文件定义。Agent 在相关任务时 **自动加载** 或通过 **斜杠命令** 手动触发。

与 Rules 区别：
- **Rules**：「要遵守什么规范」
- **Skills**：「按什么步骤做某件事」

---

## 15.2 存放位置

| 位置 | 作用域 |
|------|--------|
| `~/.cursor/skills/` | 用户全局 |
| `~/.cursor/skills-cursor/` | Cursor 内置 |
| 项目 `.cursor/skills/` | 当前项目 |
| Plugin 附带 | 安装插件时带入 |

---

## 15.3 SKILL.md 结构

```markdown
---
name: my-deploy-skill
description: 部署到 staging 的标准流程
---

# Deploy to Staging

## 何时使用
用户提到 deploy、staging、发布时。

## 步骤
1. 运行 `npm run test`
2. 运行 `npm run build`
3. 执行 `./scripts/deploy-staging.sh`
4. 验证 https://staging.example.com/health

## 注意
- 不要部署到 production
- 需要 AWS_PROFILE=staging
```

---

## 15.4 内置 Skills 示例（Cursor 官方）

| Skill | 用途 |
|-------|------|
| `automate` | 创建 Automation |
| `loop` | 定时循环执行 |
| `create-rule` | 创建 Rules |
| `create-skill` | 创建 Skills |
| `create-hook` | 创建 Hooks |
| `split-to-prs` | 拆分 PR |
| `review-bugbot` | 触发 Bugbot 审查 |
| `canvas` | 创建 Canvas 分析页 |

路径通常在 `~/.cursor/skills-cursor/`。

---

## 15.5 /loop 详解（3.5+）

```
/loop [间隔] [条件] [任务描述]
```

示例：
```
/loop 10m 直到所有 pytest 通过：修复 failing tests
```

Agent 按 schedule 重复执行，直到满足停止条件。

---

## 15.6 /automate 详解（3.8+）

在本地 Agent 会话中：
```
/automate 每次 PR 有 review comment 时自动回复并尝试修复
```

Cursor 自动配置 triggers、instructions、tools。

---

## 15.7 Hooks（相关）

**Hooks** 在 Agent 生命周期事件触发脚本：
- `beforeSubmitPrompt`
- `afterAgentResponse`
- 等

Skill `create-hook` 可引导创建。配置在 `hooks.json`。

---

## 15.8 团队共享 Skills

- 放入 repo `.cursor/skills/` 提交 Git
- 或通过 **Team Marketplace** 分发
- Customize 页面查看 **团队排行榜** 热门 Skills

---

## 15.9 创建自定义 Skill 步骤

1. 新建 `~/.cursor/skills/my-skill/SKILL.md`
2. 写清 description（Agent 靠它决定是否加载）
3. 写步骤、示例、边界
4. 测试：「使用 my-skill 帮我 xxx」

或用 `/create-skill` 让 Agent 代写。

---

## 下一步

→ [16 - MCP 与 Plugins](./16-MCP与Plugins.md)
