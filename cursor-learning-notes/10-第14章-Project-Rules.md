# 第 14 章：Project Rules — 学习笔记

> 状态：✅ 已完成 | 规则文件：`../.cursor/rules/python.mdc`
## 核心概念

**Project Rules** = 仅对当前项目生效的 AI 规范，存在 `.cursor/rules/*.mdc`。

| 层级 | 位置 | 范围 |
|------|------|------|
| User Rules | Cursor Settings | 所有项目 |
| **Project Rules** | `.cursor/rules/` | 当前项目 |
| Team Rules | Dashboard | 全团队 |

---

## 本项目规则文件

路径：`.cursor/rules/python.mdc`

- `globs: ["**/*.py"]` — 编辑 Python 文件时自动加载
- 要求：type hints、docstring、divide 用 ValueError、pytest 测试

---

## 验证方式

1. Cursor Settings → Rules → 过滤器选 **projects_python**
2. 应能看到 `python.mdc` 规则
3. Agent 改 `.py` 文件时会遵守这些规范

---

## 实操记录（2026-07-06）

- 创建 Project Rules
- 修复 `test.py`：type hints、docstring、divide ValueError
- 补 `test_root` 测试
- pytest 全部通过

---

## 下一步

→ 第 11 章 Agent Tabs / `/multitask`（进阶）
