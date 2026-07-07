# 12 - Bases 数据库视图（2026 重点）

## 12.1 Bases 是什么？

**Bases** 是 Obsidian **核心插件**（2026 年初发布），提供类似 Notion 数据库的能力：

- **Table（表格）**、**Cards（卡片）**、**List（列表）**、**Map（地图）**
- 基于笔记 **Properties** 筛选、排序、编辑
- 数据仍是本地 Markdown，视图存在 `.base` 文件
- **完全离线**，大库（万级笔记）也流畅

---

## 12.2 启用 Bases

Settings → **Core plugins** → 开启 **Bases**

---

## 12.3 创建 Base

### 方法一
`Ctrl+P` → **Bases: Create new base**

### 方法二
笔记中嵌入：
````markdown
```base
filters:
  and:
    - file.hasTag("项目")
views:
  - type: table
    name: 项目列表
```
````

---

## 12.4 四种视图

| 视图 | 适合 |
|------|------|
| **Table** | 项目管理、书单、任务清单 |
| **Cards** | 画廊、阅读列表、人物卡 |
| **List** | 简洁列表、待办 |
| **Map** | 带坐标的笔记（需 Maps 插件） |

同一 Base 可配置 **多个 View**，一键切换。

---

## 12.5 筛选（Filters）

```yaml
filters:
  and:
    - file.inFolder("项目")
    - note.status == "进行中"
  or:
    - note.priority == "高"
```

### 上下文筛选 `this`
在笔记内嵌 Base 时，可用 `this` 指当前笔记：

```yaml
filters:
  and:
    - note.area == this.file.name
```

→ 当前笔记作为「领域」，自动列出该领域下所有相关笔记。

---

## 12.6 Bases vs Dataview vs 搜索

| 工具 | 最佳场景 | 能否原地编辑 |
|------|----------|--------------|
| **Bases** | 数据库视图、仪表盘 | ✅ |
| **Dataview** | 复杂查询、计算 |  mostly 否 |
| **Search** | 快速找内容 | 否 |

**2026 建议**：新项目优先 Bases；已有 Dataview 工作流可并存。

---

## 12.7 仪表盘示例

创建 `Dashboard.md`：

````markdown
# 我的工作台

## 进行中项目
```base
filters:
  and:
    - note.type == "project"
    - note.status == "进行中"
views:
  - type: table
    name: 项目
    order:
      - property: due
        direction: ascending
```

## 本周待办
```base
...
```
````

---

## 12.8 导出

Bases 表格可 **导出 CSV**，配合 CLI 做自动化（进阶）。

---

## 下一步

→ [13 - 核心插件](../05-插件生态/13-核心插件.md)
