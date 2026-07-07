# 08 - Agent 自主代理模式

## 8.1 Agent 是什么？

**Agent 模式** 是 Composer 的「完全体」：AI 不仅改文件，还能 **自主规划、执行终端命令、安装依赖、运行测试、读取输出、迭代修复**，直到任务完成或需要你介入。

你可以把它理解为：**一个会写代码、会跑命令的初级工程师**。

---

## 8.2 Agent 的能力边界

### Agent 可以
- 读写工作区内的文件
- 运行 shell 命令（需你批准或 Auto-run）
- 调用 MCP 工具（GitHub、数据库等）
- 启动子代理（Subagents）处理子任务
- 使用 Skills、Rules 中的工作流
- 等待后台任务（`Await` 工具，3.0+）

### Agent 不应该（需你约束）
- 未经确认删除生产数据
- 提交含密钥的文件
- 强制 push 到 main

通过 **Rules** 和 **Run Mode** 控制边界。

---

## 8.3 如何启动 Agent

### 方法一：Composer 切 Agent 模式
`Ctrl+I` → 切换到 **Agent** → 输入任务

### 方法二：Agents Window
`Ctrl+Shift+P` → `Agents Window` → 新建 Agent

### 方法三：Chat 切 Agent
`Ctrl+L` → 模式选 **Agent**

### 方法四：斜杠命令
见 [12 - 斜杠命令大全](../03-Cursor3.0核心功能/12-斜杠命令大全.md)

---

## 8.4 Agent 工作循环

```
用户任务
   ↓
理解需求 + 读代码（@codebase、搜索）
   ↓
制定 Plan（可选，复杂任务）
   ↓
编辑文件 / 跑终端 / 调 MCP
   ↓
读输出 → 成功？→ 汇报完成
              ↓ 失败
           分析错误 → 重试（迭代）
   ↓
（可选）询问用户澄清（Agent Clarification）
```

---

## 8.5 Run Mode（运行模式）

| 模式 | 行为 |
|------|------|
| **Ask every time** | 每次终端/MCP 都问你 |
| **Auto-run（allowlist）** | 白名单命令自动跑 |
| **Auto-review（3.6+）** | 分类器判断：自动跑 / 沙箱跑 / 问你 |

配置：`Cursor Settings` → `Agents` → **Run Mode`

Auto-review 可对 Shell、MCP、Fetch 分别配置 `allow_instructions` / `block_instructions`。

---

## 8.6 Subagents（子代理）

Agent 可将大任务 **拆分** 给 specialized subagents：

| 子代理类型 | 用途 |
|------------|------|
| explore | 快速搜索代码库 |
| shell | 跑命令 |
| generalPurpose | 通用复杂任务 |
| bugbot | 代码审查 |
| ci-investigator | 调查 CI 失败 |

子代理可 **嵌套**（2.4+），Async 并行（2.5+）。

自定义子代理：`.cursor/agents/` 目录。

---

## 8.7 实用 Agent 任务示例

### 示例 1：端到端功能
```
添加用户注册功能：表单、API、数据库迁移、测试。
跑 migrate 和 pytest，确保全部通过。
```

### 示例 2：修 CI
```
GitHub Actions 失败了，日志如下：[paste]
修复并本地验证 lint 和 test。
```

### 示例 3：依赖升级
```
把 Django 从 4.2 升到 5.0，修复所有 breaking changes，跑测试。
```

### 示例 4：生成文档
```
为 @folder:src/api/ 生成 OpenAPI 文档和 README 使用示例。
```

---

## 8.8 Agent 与 Todo 列表

Agent 执行复杂任务时会显示 **Todo 卡片**：
- 实时进度
- 完成后仍可见（3.0 修复了完成后消失的问题）
- 你可随时介入或取消

---

## 8.9 Await 工具（3.0+）

Agent 可 **等待**：
- 后台 shell 命令完成
- 子代理返回
- 特定输出（如 `"Ready"`、`"Error"`）

适合：启动 dev server 后等 "compiled successfully" 再测。

---

## 8.10 安全建议

1. **敏感项目开 Privacy Mode**
2. **`.env` 加入 .cursorignore**
3. **大改前 git commit**
4. **生产环境禁止 Auto-run 危险命令**
5. **审查 Agent 的 git push 请求**

---

## 8.11 Agent vs Background / Cloud Agent

| 类型 | 运行位置 | 特点 |
|------|----------|------|
| **Local Agent** | 本机 | 实时交互、可调试 |
| **Background Agent** | 云端沙箱 | 你离开也能跑，产出 PR |
| **Cloud Agent** | 云端 VM | 完整 dev 环境、可 handoff |

详见 [17 - Cloud Agents](../05-云代理与自动化/17-Cloud-Agents云代理.md)。

---

## 下一步

→ [09 - Agents Window（3.0 核心）](../03-Cursor3.0核心功能/09-Agents-Window.md)
