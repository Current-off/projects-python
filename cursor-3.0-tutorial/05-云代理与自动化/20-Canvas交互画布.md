# 20 - Canvas 交互画布

## 20.1 Canvas 是什么？

**Canvas** 是 Agent 生成的 **交互式可视化面板**，可展示：

- 数据表格、图表
- 架构图、流程图
- 仪表盘、分析报告
- 带 Design Mode 的 UI 原型

适合：数据分析、方案对比、向非工程师展示结果。

---

## 20.2 如何生成

在 Agent 中请求：
```
用 Canvas 展示过去 30 天 API 错误率趋势，按 endpoint 分组
```

或安装带 Canvas 的 Plugin（Hex、Atlassian 等）。

Agent 产出 `.canvas.tsx` 或类似文件，在 Cursor 内嵌渲染。

---

## 20.3 主要能力

| 能力 | 版本 | 说明 |
|------|------|------|
| 交互图表 | 3.5+ | 可筛选、缩放 |
| Design Mode in Canvas | 3.7+ | 画布内圈选 UI |
| 全屏浏览器打开 | 3.7+ | 共享 Canvas 链接 |
| Agent 嵌入按钮 | 3.7+ | Canvas 内可点击触发 Agent |
| 共享 Canvas | 3.5+ | Pro/Teams/Enterprise 团队共享 |

---

## 20.4 与 MCP 数据结合

Canvas 可拉 MCP 实时数据：
- Datadog 指标
- Notion 数据库
- GitHub PR 统计

Plugin Canvas 提供预置模板。

---

## 20.5 使用场景

1. **Billing 调查**：用量、成本 breakdown
2. **安全审计**：依赖漏洞表格 + 优先级
3. **架构评审**：Mermaid / 交互式组件图
4. **Sprint 复盘**：Linear/Jira 工单统计

---

## 20.6 开发 .canvas.tsx

若自行编写 Canvas 组件，阅读 skill `canvas`（`~/.cursor/skills-cursor/canvas/SKILL.md`）了解规范。

---

## 20.7 与 Design Mode 联动

在 Canvas 渲染的 UI 上：
- `Cmd+Shift+D` 进入 Design Mode
- 多选组件批量修改
- 语音描述布局调整

---

## 下一步

→ [21 - Cursor CLI 命令行](../06-CLI移动端与团队/21-Cursor-CLI.md)
