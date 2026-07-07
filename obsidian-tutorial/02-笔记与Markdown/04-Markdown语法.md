# 04 - Markdown 语法

Obsidian 笔记本质是 **Markdown 文件**。本章覆盖 Obsidian 最常用的语法。

---

## 4.1 标题

```markdown
# 一级标题
## 二级标题
### 三级标题
```

`Ctrl+1` ~ `Ctrl+6` 可快速设置标题级别。

---

## 4.2 文本格式

```markdown
**粗体**
*斜体*
~~删除线~~
==高亮==
`行内代码`
```

---

## 4.3 列表

```markdown
- 无序项 1
- 无序项 2
  - 嵌套项

1. 有序项
2. 第二项

- [ ] 待办（Task 语法）
- [x] 已完成
```

---

## 4.4 链接与图片

```markdown
[显示文字](https://example.com)
![图片描述](attachments/image.png)
```

Obsidian 特有链接见 [05 - 链接与反向链接](./05-链接与反向链接.md)。

---

## 4.5 代码块

````markdown
```python
def hello():
    print("Hello Obsidian")
```
````

支持语法高亮，可在代码块第一行指定语言。

---

## 4.6 引用与 Callout

```markdown
> 普通引用

> [!note] 提示
> 这是 Callout 块，Obsidian 扩展语法

> [!warning] 注意
> 重要警告
```

常用 Callout 类型：`note`、`tip`、`warning`、`danger`、`info`、`question`

---

## 4.7 表格

```markdown
| 列1 | 列2 |
|-----|-----|
| A   | B   |
| C   | D   |
```

---

## 4.8 分隔线

```markdown
---
```

---

## 4.9 脚注

```markdown
这是一句带脚注的话[^1]。

[^1]: 脚注内容在这里。
```

---

## 4.10 数学公式（可选）

需启用 **LaTeX** 相关设置：

```markdown
行内：$E = mc^2$

块级：
$$
\sum_{i=1}^{n} i = \frac{n(n+1)}{2}
$$
```

---

## 4.11 快捷键速记

| 操作 | Win | Mac |
|------|-----|-----|
| 粗体 | `Ctrl+B` | `Cmd+B` |
| 斜体 | `Ctrl+I` | `Cmd+I` |
| 插入链接 | `Ctrl+K` | `Cmd+K` |
| 代码块 | `Ctrl+Shift+K` | — |

---

## 下一步

→ [05 - 链接与反向链接](./05-链接与反向链接.md)
