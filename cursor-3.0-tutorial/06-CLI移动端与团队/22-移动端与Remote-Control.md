# 22 - 移动端与 Remote Control

## 22.1 Cursor for iOS（3.9+）

2026年6月，Cursor **iOS App** 公测（付费计划）：

- 选 repo 启动 **Cloud Agent**
- 选模型、**语音输入**、斜杠命令
- Cloud Agent 在 VM 完整 dev 环境中跑

下载：App Store 搜 "Cursor" 或官网链接。

---

## 22.2 核心功能

### Cloud Agents on Mobile
与桌面一样选仓库、描述任务、看 Agent 执行。

### Remote Control（3.9+）
- 电脑上跑的 Agent，**手机继续指挥**
- Agents Window → Remote Control
- 可设 **保持电脑唤醒**（离开工位不断连）
- Teams/Enterprise 需 Admin 在 Dashboard 开启

### Live Activities & 推送
- 锁屏显示 Agent 状态
- 完成 / 需输入 / 待 review 时 **推送通知**

### Artifacts & SCM
手机可查看：
- Demo 视频、截图
- 日志、diff
- 留 follow-up 指令
- **直接 merge PR**

---

## 22.3 Local → Cloud 场景

```
办公室：Local Agent 开始大 refactor
↓ handoff to cloud
通勤：iOS 上看进度、语音追加指令
↓
到家：pull 回 local 跑 integration test
```

---

## 22.4 Web 端

[cursor.com/agents](https://cursor.com/agents) 可在浏览器：
- 启动 Long-Running / Cloud Agent
- 与桌面 Agents Window 同步

---

## 22.5 使用建议

1. 重要任务先 **handoff cloud**，再关 lid
2. 开启推送，避免 Agent 等 input 卡住
3. Enterprise 先确认 **Remote Control 策略**
4. 审查 artifact 再 merge，手机上也别盲点

---

## 下一步

→ [23 - 团队协作与企业版](./23-团队协作与企业版.md)
