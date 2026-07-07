# 21 - 与 Cursor 配合使用

## 21.1 为什么搭配？

- **Obsidian**：长期知识、笔记、文档、学习总结
- **Cursor**：AI 辅助写代码、项目开发

两者都是 **本地 Markdown 生态**，天然互补。

---

## 21.2 实践方式

### 方式一：Obsidian 写文档，Cursor 写代码
```
项目/
├── docs/              ← 可用 Obsidian 打开为 Vault 或子文件夹
│   └── 架构设计.md
├── src/
└── README.md
```

Cursor 的 `@file` 可引用 docs 里的设计文档。

### 方式二：学习笔记在 Obsidian，练习在 Cursor
- Obsidian：`Python 学习 MOC`、概念笔记
- Cursor：按教程写代码，Chat 问问题
- 把 Cursor 里整理的要点 **回写到 Obsidian** 永久笔记

### 方式三：用 Obsidian 管 Cursor 教程
例如本仓库：
```
projects_python/
├── cursor-3.0-tutorial/    ← Cursor 教程
└── obsidian-tutorial/      ← Obsidian 教程
```
可用 Obsidian 打开整个 `projects_python` 作 Vault，统一学习管理。

---

## 21.3 同步技巧

- 项目 `docs/` 提交 Git，Obsidian 和 Cursor 都读同一份
- Obsidian 的 `.cursor/rules` 说明可写在 Obsidian 项目笔记里，再复制到代码库

---

## 21.4 相关教程

本仓库 Cursor 教程：[cursor-3.0-tutorial](../cursor-3.0-tutorial/README.md)

---

## 下一步

→ [22 - 快捷键速查表](../08-速查与进阶/22-快捷键速查表.md)
