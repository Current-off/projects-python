# 19 - PARA 与 Zettelkasten

## 19.1 PARA 方法

由 Tiago Forte 提出，按 **行动性** 组织信息：

| 类别 | 英文 | 含义 | 文件夹示例 |
|------|------|------|------------|
| **项目** | Projects | 有截止日期的事 | `Projects/网站改版/` |
| **领域** | Areas | 持续维护的责任 | `Areas/健康/` |
| **资源** | Resources | 感兴趣的主题 | `Resources/Python/` |
| **归档** | Archives | 已完成/不再活跃 | `Archives/` |

### 在 Obsidian 中实现
```
Vault/
├── 1-Projects/
├── 2-Areas/
├── 3-Resources/
├── 4-Archives/
└── 0-Inbox/
```

配合 Properties：`type: project` + Bases 筛选。

---

## 19.2 Zettelkasten（卡片盒笔记法）

德国社会学家 Luhmann 的方法，强调 **原子化笔记** + **大量链接**。

### 三种笔记
| 类型 | 说明 |
|------|------|
| **Fleeting** |  fleeting 灵感，Inbox 暂存 |
| **Literature** | 读书/读文章的结构化摘要 |
| **Permanent** | 用自己的话写的永久笔记，一张一概念 |

### 流程
```
阅读 → 文献笔记 → 提炼 → 永久笔记（链到相关永久笔记）→ MOC 索引
```

### Obsidian 实现要点
- 一篇笔记 **一个核心概念**
- 大量 `[[链接]]`，少靠文件夹
- MOC 笔记聚合主题

---

## 19.3 选 PARA 还是 Zettelkasten？

| | PARA | Zettelkasten |
|---|------|--------------|
| 侧重 | 行动、项目交付 | 思考、知识创造 |
| 结构 | 文件夹清晰 | 链接网络 |
| 适合 | 职场、GTD | 研究、写作、学习 |

**可以混合**：PARA 管文件夹，Zettelkasten 管笔记写法与链接。

---

## 下一步

→ [20 - 知识管理工作流](./20-知识管理工作流.md)
