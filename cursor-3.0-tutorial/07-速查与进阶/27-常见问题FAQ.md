# 27 - 常见问题 FAQ

## 27.1 安装与账号

**Q：Cursor 和 VS Code 能同时装吗？**  
A：可以，互不影响。Cursor 可导入 VS Code 配置。

**Q：免费版够用吗？**  
A：学习 Tab + 有限 Chat 可以； serious Agent 工作需 Pro。

**Q：换电脑如何迁移？**  
A：登录同一账号，Settings Sync 可同步部分配置；Rules 应在 Git 里。

---

## 27.2 AI 功能

**Q：Agent 改了不该改的文件？**  
A：用 Normal 模式审查 diff；Rules 写「禁止修改 X」；小任务用 Cmd+K。

**Q：AI 幻觉乱编 API？**  
A：加 `@docs` 或 `@web`；Rules 指定官方库版本。

**Q：上下文太长被截断？**  
A：开新 Chat；减 Rules；`.cursorignore` 大文件；用 Gemini 长上下文。

**Q：Tab 不弹出？**  
A：检查登录、额度、Cursor Tab 开关、文件类型。

---

## 27.3 Cursor 3.0 特有

**Q：找不到 Cloud Agent 按钮？**  
A：3.0 起只在 **Agents Window**，不在 Editor。

**Q：/worktree 后代码在哪？**  
A：独立 git worktree 目录，Agent 完成后会说明路径；可 merge 或 discard。

**Q：Design Mode 打不开？**  
A：需 Agents Window + 浏览器预览已加载页面。

---

## 27.4 Git 与 PR

**Q：Agent 会自动 commit 吗？**  
A：视任务和 Rules；默认可能改文件不 commit。可明确要求「改完 commit」。

**Q：如何禁止 Agent push？**  
A：Rules + Run Mode block `git push`；或不要给 git write 权限。

---

## 27.5 团队与企业

**Q：Rules 放 Git 还是 Dashboard？**  
A：项目规范放 Git；组织级 policy 放 Dashboard/Team Rules。

**Q：Bugbot 和 Agent /review 区别？**  
A：Bugbot 专精 review 模型与 PR 集成；`/review` 是本地预检入口。

---

## 27.6 性能

**Q：Cursor 很卡？**  
A：关多余 Agent Tab；大 repo 加强 `.cursorignore`；硬件建议 16GB RAM。

**Q：diff 很慢？**  
A：3.0 已优化大文件 diff；仍慢则分批 Accept。

---

## 27.7 获取帮助

- 官方文档：[docs.cursor.com](https://docs.cursor.com)
- 论坛：[forum.cursor.com](https://forum.cursor.com)
- Changelog：[cursor.com/changelog](https://cursor.com/changelog)
- 支持：Cursor App → Help → Contact Support

---

## 下一步

→ [28 - 参考资源链接](./28-参考资源.md)
