# 第 08 章：Agent 自主代理 — 学习笔记

> 复习：[00-复习速查卡](./00-复习速查卡.md) ① 模式怎么选

## 一句话

**Agent** = 改文件 + 跑终端 + 失败自动重试。
| 对比 | Plan | Agent |
|------|------|-------|
| 改文件 | 确认计划后 | 直接改 |
| 跑终端 | 通常不 | **会** |
| 验证 | 你手动 | **自动跑 pytest 等** |

---

## 启动方式

1. 右侧面板 → 模式选 **Agent**
2. `Ctrl+Shift+P` → Agents Window → 新建 Agent
3. `Ctrl+L` → Agent 模式

---

## 实操记录（2026-07-06）

**任务**：完善 test.py + test_test.py

**Agent 做了什么**：
1. 读两个文件
2. 给 7 个函数加 type hints + docstring
3. divide 加 `ValueError(b=0)`
4. 新增 multiply/subtract/divide 测试 + divide_by_zero 测试
5. 跑 `python -m pytest test_test.py -v` → **7 passed**

**修改文件**：`test.py`、`test_test.py`

---

## diff 与 Inline Diffs

| 概念 | 说明 |
|------|------|
| **diff** | 改动对比，红=删，绿=增 |
| **Inline Diffs** | 在编辑器里直接显示 diff（Settings → Agents → Inline Diffs） |
| **Agent 已保存后** | 用 git diff / Timeline / Ctrl+K 试改 看 diff |

---

## Agent 写任务三要素

```
目标：做什么
约束：不要改什么、用什么工具
验收：pytest 全过 / 具体输出
```

---

## 下一步

→ [07-第09章-Agents-Window](./07-第09章-Agents-Window.md)
