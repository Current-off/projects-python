# 10 - Design Mode 设计模式

## 10.1 Design Mode 是什么？

**Design Mode** 是 Cursor 3.0 引入的 **可视化 UI 编辑** 功能。在 Agents Window 的 **内置浏览器预览** 中，你可以 **圈选、点击页面元素**，Agent 直接定位并修改对应的源代码。

告别「请把右上角那个蓝色按钮改红」这类模糊描述。

---

## 10.2 如何开启

| 操作 | macOS | Windows/Linux |
|------|-------|---------------|
| 切换 Design Mode | `Cmd+Shift+D` | `Ctrl+Shift+D` |

前提：Agents Window 中已打开 **浏览器预览**（通常 Agent 启动 dev server 后自动出现）。

---

## 10.3 核心操作

| 操作 | 快捷键/方式 | 效果 |
|------|-------------|------|
| 切换 Design Mode | `Cmd/Ctrl+Shift+D` | 进入/退出设计模式 |
| 框选区域 | `Shift + 拖拽` | 选中矩形区域内的 UI |
| 添加到 Chat | `Cmd/Ctrl+L` | 将选中元素送入对话 |
| 添加到输入框 | `Option/Alt + 点击` | 元素引用到 prompt |
| 多选元素 | 连续点击（3.7+） | 同时选中多个组件 |

---

## 10.4 工作流程示例

### 场景：修改登录按钮样式

1. Agent 启动 `npm run dev`，浏览器预览显示登录页
2. `Cmd+Shift+D` 进入 Design Mode
3. 点击「登录」按钮（或 Shift 框选）
4. `Cmd+L` 添加到 Chat
5. 输入：「改成圆角、主色 #6366f1、hover 时加深 10%」
6. Agent 修改 CSS/组件代码，预览自动刷新

---

## 10.5 3.7 增强功能

### 多选元素
- 点击多个元素，Agent 看到 **代码 + 布局关系**
- 示例：「让这两个卡片样式一致」「删除重复的 header」

### 语音输入（Voice Input）
- Design Mode  overlay 支持 **语音描述修改**
- 麦克风在 Agent 运行中 **保持开启**，可排队下一条语音指令
- 全局语音：`Ctrl+M`（3.1+ 升级了 batch STT 质量）

### Canvas 中的 Design Mode（3.7+）
- 在 **Canvas** 画布内也可圈选 UI 元素
- 见 [20 - Canvas](../05-云代理与自动化/20-Canvas交互画布.md)

---

## 10.6 浏览器自动化

Agent 内置 **Browser 工具**（3.0 优化）：
- 自动导航、点击、输入
- DOM 不可靠时 **截图坐标点击** fallback
- 减少 error loop，更聚焦任务

适合：E2E 验证、UI 回归、Agent 自测页面。

---

## 10.7 适用技术栈

Design Mode 对以下栈支持较好：
- React / Next.js
- Vue / Nuxt
- 静态 HTML/CSS
- Tailwind 项目

原生移动 App 需配合相应 preview 方案。

---

## 10.8 最佳实践

1. **先让 Agent 跑起 dev server**，预览可用后再进 Design Mode
2. **选中比描述快**：点选元素 > 长篇文字描述位置
3. **小步迭代**：改一个组件 → 刷新确认 → 再改下一个
4. **配合 @file**：若 Agent 找错组件，手动 `@` 对应 `.tsx` 文件

---

## 10.9 常见问题

**Q：Design Mode 灰掉不可用？**  
确认在 Agents Window、预览已加载、非纯静态无 DOM 页面。

**Q：Agent 改错文件？**  
多选相关元素，或 `@file` 指定组件路径。

**Q：Windows 快捷键冲突？**  
在 Keyboard Shortcuts 中检查 `Ctrl+Shift+D` 是否被占用。

---

## 下一步

→ [11 - Agent Tabs 与并行执行](./11-Agent-Tabs与并行.md)
