# 07 - Composer 多文件编辑

## 7.1 Composer 是什么？

**Composer** 是 Cursor 的 **多文件协同编辑** 工具。你用一句自然语言描述需求，AI 可以同时 **创建、修改、删除多个文件**，并保持项目整体一致。

| 快捷键 | Windows/Linux | macOS |
|--------|---------------|-------|
| 打开 Composer | `Ctrl+I` | `Cmd+I` |
| Composer 全屏 | `Ctrl+Shift+I` | `Cmd+Shift+I` |

---

## 7.2 Composer 能做什么？

- 新增功能（前端 + 后端 + 测试一次搞定）
- 跨文件重构（重命名、移动模块）
- 批量改 API 接口
- 添加新页面/路由/组件
- 升级依赖并修复 breaking changes

---

## 7.3 两种运行模式

### Normal 模式（默认）
- AI 生成 **diff 预览**
- 你 **逐文件或批量 Accept/Reject**
- **不会** 自动跑终端
- 适合：生产代码、需要严格审查的场景

### Agent 模式
- AI **自动应用** 修改
- 可 **运行终端、安装包、跑测试**
- 失败会 **自动迭代**
- 适合：原型、脚手架、测试项目

切换：Composer 输入框上方的模式开关。

---

## 7.4 使用步骤

### 步骤 1：打开 Composer
`Ctrl+I` 或 Agents Window 中新建 Agent（选 Normal）。

### 步骤 2：写清楚需求
```
为 User 模型添加 email 验证功能：
1. 在 models/user.py 添加 verified 字段
2. 创建 services/email_verification.py
3. 添加 API 路由 POST /verify-email
4. 写单元测试
```

### 步骤 3：添加上下文（可选）
`@folder:src/` `@file:models/user.py`

### 步骤 4：审查 diff
- 查看每个文件的变更
- Accept All / 逐文件 Accept
- 不满意 → 继续对话微调

### 步骤 5：验证
手动运行测试，或切 Agent 模式让 AI 跑。

---

## 7.5 写好 Prompt 的技巧

1. **分点列出**要改什么
2. **指定文件路径**（若你知道）
3. **说明约束**：「不要改 database schema」「用现有 auth 中间件」
4. **给出示例**：输入输出格式
5. **引用 Rules**：项目 Rules 会自动注入

---

## 7.6 Composer 2.5（2026）

Cursor 自研 **Composer 2.5** 模型（2026年5月发布）：
- 长任务 sustained work 更强
- 复杂指令遵循更可靠
- Agent 场景默认推荐
- 定价：Standard / Fast 两档（见 [24 - 模型选择](../06-CLI移动端与团队/24-模型选择与用量.md)）

---

## 7.7 与 Git 配合

**强烈建议** Composer 大改前先 commit：

```bash
git add -A && git commit -m "before composer refactor"
```

改完后：
```bash
git diff          # 审查
git checkout -- . # 一键回滚（若未 commit 新改动）
```

---

## 7.8 高级功能

### Split Changes into PRs（3.3+）
一个大改动可 **拆成多个 PR**，Agent 分析依赖关系后提议拆分方案。

### Build in Parallel（3.3+）
Plan 中独立步骤可 **并行构建**，加速交付。

### 队列 Prompt（3.0+）
Agent 编辑过程中可 **排队** 下一条指令，编辑完成后自动继续。

---

## 7.9 何时不用 Composer？

| 场景 | 更好选择 |
|------|----------|
| 改一行 | Tab 或 Cmd+K |
| 只问不改 | Chat Ask |
| 需要并行 5 个独立任务 | Agents Window + `/multitask` |
| 隔离实验性改动 | `/worktree` |

---

## 7.10 实战练习

1. 打开一个简单 Web 项目
2. Composer Normal 模式输入：
   ```
   添加 /health 路由，返回 JSON { "status": "ok" }
   ```
3. 审查 diff 并 Accept
4. 手动启动服务验证

---

## 下一步

→ [08 - Agent 自主代理模式](./08-Agent自主代理.md)
