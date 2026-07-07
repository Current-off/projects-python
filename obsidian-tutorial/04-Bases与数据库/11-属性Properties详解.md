# 11 - 属性 Properties 详解

## 11.1 为什么属性很重要？

2026 年 Obsidian 的 **Bases** 插件把笔记变成「可查询的数据库行」。  
**Properties（属性）** 就是每行数据的字段——状态、日期、优先级、标签等。

---

## 11.2 添加属性的方式

### 可视化（推荐）
笔记顶部 **Properties** 区域 → 点击 **Add property**

### 快捷键
`Ctrl+;` 添加新属性

### YAML 手写
```yaml
---
status: 进行中
priority: 高
due: 2026-07-15
progress: 60
tags:
  - 项目
---
```

---

## 11.3 属性类型

| 类型 | 用途 | 示例 |
|------|------|------|
| Text | 短文本 | `author: 张三` |
| List | 多值 | `tags: [a, b]` |
| Number | 数字 | `rating: 4` |
| Checkbox | 布尔 | `done: true` |
| Date | 日期 | `date: 2026-07-06` |
| Date & time | 日期时间 | `created: 2026-07-06T10:00` |

---

## 11.4 公式（Bases 中）

Bases 支持在 `.base` 文件里写 **公式列**，例如：

- 计算截止剩余天数
- 根据 status 显示图标
- 合并多个属性

详见 [12 - Bases](./12-Bases数据库视图.md) 与官方 [Formulas 文档](https://help.obsidian.md/bases/formulas)。

---

## 11.5 属性设计建议

### 项目笔记示例 schema
```yaml
---
type: project          # project / note / resource
status: 进行中         # 待办 / 进行中 / 完成 / 归档
priority: 中           # 高 / 中 / 低
start: 2026-07-01
due: 2026-07-31
area: 学习             # PARA 的 Area
---
```

### 原则
1. **少而稳**：先 5–8 个核心属性，别一次搞 20 个
2. **统一枚举值**：status 全库用同一套词（进行中 vs 进行中有时）
3. **type 字段**：区分笔记种类，Bases 筛选必备

---

## 11.6 批量编辑属性

- 在 **Bases 表格视图** 中直接点击单元格编辑
- 或 Search 多选后插件批量改（Advanced URI 等）

---

## 下一步

→ [12 - Bases 数据库视图](./12-Bases数据库视图.md)
