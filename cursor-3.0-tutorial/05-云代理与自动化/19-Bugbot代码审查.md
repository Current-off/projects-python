# 19 - Bugbot 代码审查

## 19.1 Bugbot 是什么？

**Bugbot** 是 Cursor 的 **AI 代码审查 Agent**，自动分析 PR / 本地改动，发现：
- 逻辑 Bug
- 安全漏洞
- 边界条件
- 性能问题
- 风格不一致（可配置）

---

## 19.2 使用方式

### GitHub / GitLab 集成
- 连接 repo 后，PR 自动触发 Bugbot review
- 评论同步到 PR thread
- 3.3+ **PR Review 体验重做**：Reviews / Commits / Changes 三 Tab

### 本地 /review（3.6+）
推送 **前** 在 Agent 中：
```
/review 重点检查 auth 和 SQL 注入
```
本地跑 Bugbot，当场 fix。

---

## 19.3 Bugbot 3× 升级（2026年6月）

| 指标 | 改进 |
|------|------|
| 速度 | ~5 分钟 → ~90 秒 |
| 成本 | 降低 22% |
| 检出 | +10% bugs per review |

---

## 19.4 Effort Levels（3.4+）

| 级别 | 说明 | 检出率（约） |
|------|------|--------------|
| Default | 效率优先 | 0.7 bugs/run |
| High | 扩展推理 | 0.95 bugs/run |
| Custom | 自然语言 tuning | 自定义 |

Custom 需 usage-based billing。

---

## 19.5 计费变化

Bugbot 转向 **纯用量计费**：
- Teams：on-demand spend
- Individual：从 included usage 扣
- **不再有 seat fee**

---

## 19.6 PR Review 界面（3.3+）

在 Cursor 内审查 PR：
- **Reviews** — Bugbot / 人工 review
- **Commits** — 提交历史
- **Changes** — diff + 文件树导航
- 行内 thread、top-level comment
- 大 PR 多行 snippet 上下文

---

## 19.7 与 Agent 工作流结合

```
# 开发
Agent 实现功能 → /review 本地抓 Bug → git push

# PR 阶段
Bugbot 自动 review → /babysit 云端修 review 意见

# Automation
PR review comment 触发 Automation 自动 fix
```

---

## 19.7 Bugbot Subagent

Agent 可 spawn **bugbot** subagent 做专项审查，或通过 skill `review-bugbot`。

---

## 19.8 配置建议

- 对安全敏感 repo 开 **High effort**
- 配置只 review **新变更**（Enterprise）
- 结合 Rules：「Bugbot 必须检查 OWASP Top 10」

---

## 下一步

→ [20 - Canvas 交互画布](./20-Canvas交互画布.md)
