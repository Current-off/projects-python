# 14 - Rules 项目规则

## 14.1 Rules 是什么？

**Rules** 是写给 AI 的 **持久化项目规范**，每次对话自动注入，确保输出符合团队标准。

类比：给 AI 的「员工手册」。

---

## 14.2 两种配置方式

### 方式一：`.cursorrules`（Legacy，仍支持）

项目根目录单文件，Markdown /plain text：

```markdown
# 项目规范
- 使用 Python 3.11+
- 所有函数必须有 type hints
- 测试用 pytest，文件命名 test_*.py
- 禁止 print，用 logging
- API 响应统一格式 {"data": ..., "error": null}
```

### 方式二：`.cursor/rules/`（2026 推荐）

多文件、可 scoped、带 metadata：

```
.cursor/
  rules/
    general.mdc
    python-backend.mdc
    react-frontend.mdc
```

**`.mdc` 文件示例**（`python-backend.mdc`）：

```markdown
---
description: Python 后端规范
globs: ["**/*.py", "**/pyproject.toml"]
alwaysApply: false
---

- 使用 FastAPI 依赖注入
- SQLAlchemy 2.0 async 风格
- 异常统一 raise HTTPException
```

---

## 14.3 Rule 元数据字段

| 字段 | 说明 |
|------|------|
| `description` | 规则描述，供 AI 选择是否加载 |
| `globs` | 匹配哪些文件时自动附加 |
| `alwaysApply` | 是否每次对话都注入 |
| `agentRequested` | AI 可主动请求此 rule |

---

## 14.4 规则层级

| 层级 | 位置 | 作用范围 |
|------|------|----------|
| User Rules | Cursor Settings → Rules | 所有项目 |
| Project Rules | `.cursor/rules/` | 当前仓库 |
| Team Rules | Dashboard（Teams+） | 全团队 |

3.9 **Customize** 页面统一管理各层级。

---

## 14.5 写好 Rules 的原则

1. **具体可执行**：「写好代码」→「函数不超过 50 行」
2. **分文件 scoped**：前后端分开，减少 token
3. **写禁止项**：「不要改 database/migrations 除非明确要求」
4. **给示例**：好的命名、目录结构示例
5. **定期精简**：过长 Rules 占上下文、降低效果

---

## 14.6 示例：全栈项目 Rules

**general.mdc**（alwaysApply: true）：
```markdown
---
alwaysApply: true
---
- 提交前运行 lint
- 不提交 .env
- 中文注释，英文标识符
```

**frontend.mdc**（globs: `**/*.{tsx,vue}`）：
```markdown
- 组件用 PascalCase
- 样式用 Tailwind，不写 inline style
- 表单必须 accessible（label、aria）
```

---

## 14.7 创建 Rule 的快捷方式

使用 Skill `/create-rule` 或在 Customize 页面 GUI 创建。

也可 Agent 对话：「根据这个项目风格生成 .cursor/rules/」

---

## 14.8 Rules vs Skills

| | Rules | Skills |
|---|-------|--------|
| 目的 | 约束行为、风格 | 执行特定工作流 |
| 触发 | 自动注入 | 自动或 `/command` |
| 格式 | .mdc / .cursorrules | SKILL.md |

---

## 下一步

→ [15 - Skills 技能系统](./15-Skills技能系统.md)
